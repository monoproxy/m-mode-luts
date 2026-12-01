"""Measure each LUT of this repository and write figures/<id>.json.

Usage, from the top folder of the repository:
    python3 scripts/measure.py

The script reads luts.json and the .cube files that it names. It first makes sure that the SHA-256 of each
file is the value in luts.json. No photo is necessary: all figures come from the tables.

What it measures:
  greys           seven neutral greys through the LUT: output RGB (0-255), luminance, red minus blue, green cast
  midSlope        the slope of the luminance between 40% and 60% grey (1.0 = no change of contrast)
  patches         nine colours of a 24-patch colour chart through the LUT: hue shift, saturation, luminance
  colourStrength  the change of (largest channel minus smallest channel), summed over the nine patches, in percent
  mono            true if the LUT gives a black-and-white picture
  nearest         the three LUTs with the smallest mean difference of the tables, in 8-bit steps

The LUT is applied with trilinear interpolation between the samples, as a 3D texture does it.
Luminance uses the Rec.709 weights on the encoded sRGB values. Needs numpy.
"""
import colorsys, hashlib, json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / 'figures'
NEAREST = 3


def load_cube(path):
    size, rows = None, []
    for raw in path.read_text(encoding='utf-8').splitlines():
        tokens = raw.split('#')[0].split()
        if not tokens:
            continue
        key = tokens[0].upper()
        if key == 'LUT_3D_SIZE':
            size = int(tokens[1])
        elif key in ('TITLE', 'DOMAIN_MIN', 'DOMAIN_MAX'):
            continue
        else:
            rows.append([float(t) for t in tokens[:3]])
    assert size and len(rows) == size ** 3, (path, size, len(rows))
    # .cube order: red changes fastest. Index the table as [blue][green][red].
    return np.asarray(rows, dtype=np.float64).reshape(size, size, size, 3)


def apply(cube, rgb):
    """rgb: float array (..., 3) in 0-1. Trilinear interpolation."""
    n = cube.shape[0]
    p = np.clip(rgb, 0, 1) * (n - 1)
    i0 = np.minimum(np.floor(p).astype(int), n - 2)
    f = p - i0
    r0, g0, b0 = i0[..., 0], i0[..., 1], i0[..., 2]
    fr, fg, fb = f[..., 0:1], f[..., 1:2], f[..., 2:3]
    out = 0
    for db in (0, 1):
        for dg in (0, 1):
            for dr in (0, 1):
                w = (fr if dr else 1 - fr) * (fg if dg else 1 - fg) * (fb if db else 1 - fb)
                out = out + w * cube[b0 + db, g0 + dg, r0 + dr]
    return np.clip(out, 0, 1)


def luma(rgb):
    return float(0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2])


def to8(rgb):
    return [int(round(float(v) * 255)) for v in rgb]


# Nine patches of a 24-patch colour chart as 8-bit sRGB values (the common published approximation):
# the two skin patches, sky, foliage, and the saturated colours.
PATCHES = [
    ('Dark skin', (115, 82, 68)), ('Light skin', (194, 150, 130)), ('Blue sky', (98, 122, 157)),
    ('Foliage', (87, 108, 67)), ('Orange', (214, 126, 44)), ('Red', (175, 54, 60)),
    ('Yellow', (231, 199, 31)), ('Green', (70, 148, 73)), ('Blue', (56, 61, 150)),
]
GREYS = [0, 10, 25, 50, 75, 90, 100]


def measure(cube):
    greys = []
    for pct in GREYS:
        out = apply(cube, np.array([[pct / 100] * 3]))[0]
        o8 = to8(out)
        greys.append({'input': pct, 'rgb': o8, 'luma': round(luma(out) * 100, 1), 'redMinusBlue': o8[0] - o8[2],
                      # Green against the mean of red and blue: positive is a green cast, negative a magenta cast.
                      'greenCast': round(o8[1] - (o8[0] + o8[2]) / 2)})
    lo, hi = apply(cube, np.array([[0.4] * 3, [0.6] * 3]))
    patches, chroma_in, chroma_out = [], 0.0, 0.0
    for name, rgb8 in PATCHES:
        src = np.array(rgb8) / 255
        out = apply(cube, src[None])[0]
        h0, s0, _ = colorsys.rgb_to_hsv(*src)
        h1, s1, _ = colorsys.rgb_to_hsv(*out)
        hue = ((h1 - h0) * 360 + 180) % 360 - 180
        chroma_in += float(src.max() - src.min())
        chroma_out += float(out.max() - out.min())
        patches.append({'name': name, 'input': list(rgb8), 'output': to8(out),
                        'hueShift': round(hue), 'saturation': round((s1 / s0 - 1) * 100) if s0 else 0,
                        'luma': round(luma(out) * 100, 1), 'lumaChange': round((luma(out) - luma(src)) * 100, 1)})
    strength = round((chroma_out / chroma_in - 1) * 100)
    # Mono: each patch comes out with one tint, so the spread of its channels is the spread of the grey of the same luma.
    spread = max(max(p['output']) - min(p['output']) for p in patches)
    grey_spread = max(max(g['rgb']) - min(g['rgb']) for g in greys)
    return {'greys': greys, 'midSlope': round((luma(hi) - luma(lo)) / 0.2, 2), 'patches': patches,
            'colourStrength': strength, 'mono': spread <= grey_spread + 6}


def main():
    luts = json.loads((ROOT / 'luts.json').read_text(encoding='utf-8'))
    cubes, measures = {}, {}
    for e in luts:
        path = ROOT / e['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == e['sha256'], f"{e['id']}: the SHA-256 in luts.json differs from the file"
        cubes[e['id']] = load_cube(path)
        measures[e['id']] = measure(cubes[e['id']])
    names = {e['id']: e['name'] for e in luts}
    FIGURES.mkdir(exist_ok=True)
    for old in FIGURES.glob('*.json'):
        old.unlink()
    for e in luts:
        i = e['id']
        near = sorted((round(float((np.abs(cubes[i] - cubes[o]) * 255).mean()), 1), o) for o in cubes if o != i)[:NEAREST]
        result = {'id': i, 'name': e['name'], 'file': e['file'], 'sha256': e['sha256'], 'size': int(cubes[i].shape[0]),
                  **measures[i], 'nearest': [{'id': o, 'name': names[o], 'meanDifference': d} for d, o in near]}
        (FIGURES / f'{i}.json').write_text(json.dumps(result, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'{len(luts)} LUTs measured: figures/*.json')


main()
