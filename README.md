# M-MODE LUTs

28 free film-look LUTs in the `.cube` format. Each file comes with its source, its licence and its measured tone and colour.

The LUTs are an extension to [M-MODE](https://m-mode.cam), the street camera for iPhone ([App Store](https://apps.apple.com/app/id6835585356)). A LUT does not work well on a photo that the iPhone has already processed, because the sharpening and the tone mapping are already in the picture. For this reason, M-MODE captures the RAW, develops that one frame itself with no sharpening, and applies the LUT in the development. The look shows live in the viewfinder, and the saved photo is the finished photo. There is no edit screen. M-MODE also [reads log LUTs](https://m-mode.cam/resources/luts/input) made for cinema cameras, because it encodes the RAW into the log curve that each LUT expects.

We designed M-MODE to be as extendable as possible. Its looks are not closed presets: the app reads `.cube` LUTs, and we publish our LUTs as open files. You decide which LUTs are on your iPhone: add the looks that you want and remove the others from your list, the built-in looks included. You can also use the same file in DaVinci Resolve or Final Cut Pro to colour match your video to your photos.

## The format

- 3D LUT, `.cube` text, 33 points per side (35,937 colours).
- Input: sRGB, display-referred. Output: sRGB, display-referred.
- These are look LUTs, not log LUTs. Convert log footage to Rec.709 or sRGB before the LUT. See [Which input does a LUT expect?](https://m-mode.cam/resources/luts/input)
- The full look is in one table, so one LUT is all that is necessary.
- A table cannot contain grain, halation or blur. These LUTs change tone and colour only.

## Original LUTs (12)

M-MODE has [eight built-in looks](https://m-mode.cam/guide/looks): Positive, Negative, Portrait, Gold, Tungsten-C, Mono-L, Mono-X and Mono-H. These 12 LUTs are additional looks by M-MODE. Import them to extend the app with more looks. Licence: CC BY 4.0.

| Look | File | Description |
| --- | --- | --- |
| [Blue-S](https://m-mode.cam/resources/luts/blue-s) | [`BLUE-S-SRGB.cube`](luts/original/BLUE-S-SRGB.cube) | A bright, soft look with a pale blue cast and low contrast. |
| [Cine-G](https://m-mode.cam/resources/luts/cine-g) | [`CINE-G-SRGB.cube`](luts/original/CINE-G-SRGB.cube) | A muted look with green shadows and pale yellow highlights. |
| [Teal-O](https://m-mode.cam/resources/luts/teal-o) | [`TEAL-O-SRGB.cube`](luts/original/TEAL-O-SRGB.cube) | Warm colours move to orange. Cool colours and shadows move to teal. |
| [Warm-Y](https://m-mode.cam/resources/luts/warm-y) | [`WARM-Y-SRGB.cube`](luts/original/WARM-Y-SRGB.cube) | A yellow cast from shadows to highlights, with quiet blues. |
| [Fade-M](https://m-mode.cam/resources/luts/fade-m) | [`FADE-M-SRGB.cube`](luts/original/FADE-M-SRGB.cube) | Matte blacks, low contrast and soft pink highlights. |
| [Bleach-B](https://m-mode.cam/resources/luts/bleach-b) | [`BLEACH-B-SRGB.cube`](luts/original/BLEACH-B-SRGB.cube) | High contrast and low saturation, with silver highlights. |
| [Chrome-C](https://m-mode.cam/resources/luts/chrome-c) | [`CHROME-C-SRGB.cube`](luts/original/CHROME-C-SRGB.cube) | Deep blues, strong colour and hard contrast, in the style of slide film. |
| [Gold-H](https://m-mode.cam/resources/luts/gold-h) | [`GOLD-H-SRGB.cube`](luts/original/GOLD-H-SRGB.cube) | Amber highlights, warm skin and soft brown shadows, as at golden hour. |
| [Noir-K](https://m-mode.cam/resources/luts/noir-k) | [`NOIR-K-SRGB.cube`](luts/original/NOIR-K-SRGB.cube) | Near-black shadows and low saturation, with a cold green-blue cast. |
| [Rose-P](https://m-mode.cam/resources/luts/rose-p) | [`ROSE-P-SRGB.cube`](luts/original/ROSE-P-SRGB.cube) | Pale pink highlights and cyan-green shadows, with low contrast. |
| [Moss-G](https://m-mode.cam/resources/luts/moss-g) | [`MOSS-G-SRGB.cube`](luts/original/MOSS-G-SRGB.cube) | Deep forest greens, brown earth and warm skin, with medium contrast. |
| [Mono-W](https://m-mode.cam/resources/luts/mono-w) | [`MONO-W-SRGB.cube`](luts/original/MONO-W-SRGB.cube) | Warm black and white with a sepia split tone. |

## Film looks (16)

| Look | File | Type | Made from | Licence |
| --- | --- | --- | --- | --- |
| [Kodak Portra 400](https://m-mode.cam/resources/luts/portra-400) | [`PORTRA-400-SRGB.cube`](luts/spektrafilm/PORTRA-400-SRGB.cube) | Negative, Portra Endura print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Kodak Portra 160](https://m-mode.cam/resources/luts/portra-400) | [`PORTRA-160-SRGB.cube`](luts/spektrafilm/PORTRA-160-SRGB.cube) | Negative, Portra Endura print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Kodak Portra 800](https://m-mode.cam/resources/luts/portra-400) | [`PORTRA-800-SRGB.cube`](luts/spektrafilm/PORTRA-800-SRGB.cube) | Negative, Portra Endura print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Kodak Vision3 250D](https://m-mode.cam/resources/luts/vision3-250d) | [`VISION3-250D-SRGB.cube`](luts/spektrafilm/VISION3-250D-SRGB.cube) | Cinema negative, Kodak 2383 print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Kodak Vision3 500T](https://m-mode.cam/resources/luts/vision3-250d) | [`VISION3-500T-SRGB.cube`](luts/spektrafilm/VISION3-500T-SRGB.cube) | Cinema negative, Kodak 2383 print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Kodak Gold 200](https://m-mode.cam/resources/luts/gold-200) | [`GOLD-200-SRGB.cube`](luts/spektrafilm/GOLD-200-SRGB.cube) | Negative, Portra Endura print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Velvia 100](https://m-mode.cam/resources/luts/velvia-100) | [`VELVIA-100-SRGB.cube`](luts/spektrafilm/VELVIA-100-SRGB.cube) | Slide, scanned directly | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Kodak Ektachrome E100](https://m-mode.cam/resources/luts/ektachrome-e100) | [`EKTACHROME-E100-SRGB.cube`](luts/spektrafilm/EKTACHROME-E100-SRGB.cube) | Slide, scanned directly | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Kodak Kodachrome 64](https://m-mode.cam/resources/luts/kodachrome-64) | [`KODACHROME-64-SRGB.cube`](luts/spektrafilm/KODACHROME-64-SRGB.cube) | Slide, scanned directly | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Provia 100F](https://m-mode.cam/resources/luts/provia-100f) | [`PROVIA-100F-SRGB.cube`](luts/spektrafilm/PROVIA-100F-SRGB.cube) | Slide, scanned directly | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Kodak Ektar 100](https://m-mode.cam/resources/luts/ektar-100) | [`EKTAR-100-SRGB.cube`](luts/spektrafilm/EKTAR-100-SRGB.cube) | Negative, Ektacolor Edge print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Kodak UltraMax 400](https://m-mode.cam/resources/luts/ultramax-400) | [`ULTRAMAX-400-SRGB.cube`](luts/spektrafilm/ULTRAMAX-400-SRGB.cube) | Negative, Ektacolor Edge print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Pro 400H](https://m-mode.cam/resources/luts/pro-400h) | [`PRO-400H-SRGB.cube`](luts/spektrafilm/PRO-400H-SRGB.cube) | Negative, Crystal Archive print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Superia 400](https://m-mode.cam/resources/luts/superia-400) | [`SUPERIA-400-SRGB.cube`](luts/spektrafilm/SUPERIA-400-SRGB.cube) | Negative, Crystal Archive print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Fujicolor C200](https://m-mode.cam/resources/luts/c200) | [`C200-SRGB.cube`](luts/spektrafilm/C200-SRGB.cube) | Negative, Crystal Archive print | [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato | CC BY-SA 4.0 |
| [Tri-X 400](https://m-mode.cam/resources/luts/tri-x-400) | [`TRI-X-400-SRGB.cube`](luts/t3mujinpack/TRI-X-400-SRGB.cube) | Black and white | [t3mujinpack](https://github.com/t3mujin/t3mujinpack) by João Almeida | MIT |

The name of each look is a link to its page on m-mode.cam. The page has before and after pictures, the measured figures and a ZIP download.

## Use a LUT

### M-MODE on iPhone

1. Open [m-mode.cam/resources/luts](https://m-mode.cam/resources/luts) on the iPhone. Select a look and tap DOWNLOAD LUTS. Save the ZIP to Files.
2. Tap the ZIP in Files to extract it.
3. In M-MODE, open Settings, find LUTs and tap Import .cube LUTs. Select the `.cube` file.
4. Select the LUT in the LUT controls of the camera. M-MODE reads the file as sRGB input.

You can also copy a `.cube` file from this repository to the iPhone and import it in step 3.

### DaVinci Resolve

Open Project Settings, then Color Management, then Lookup Tables. Select Open LUT Folder, copy the `.cube` file into the folder, and select Update Lists. Apply the LUT to a node. The clip must be in Rec.709 or sRGB at that node: convert log footage first.

### Final Cut Pro

Add the Custom LUT effect to the clip. In the effect, select Choose Custom LUT and the `.cube` file. Set the input and the output to Rec. 709.

## Measured figures

The folder `figures/` has one JSON file for each LUT. The figures come from the table itself. No photo is necessary.

- `greys`: seven neutral greys through the LUT, with the output RGB, the luminance and the colour cast.
- `midSlope`: the contrast in the middle tones. A value of 1.0 is no change.
- `patches`: nine colours of a standard colour chart through the LUT, with the hue shift and the saturation change.
- `colourStrength`: the mean change of colour strength over the nine patches, in percent.
- `mono`: true for a black-and-white LUT.
- `nearest`: the three LUTs of this repository with the smallest difference from this LUT.

Make the figures again with this command, from the top folder. It needs Python 3 and numpy.

```
python3 scripts/measure.py
```

The script stops if the SHA-256 of a file is not the value in `luts.json`.

## The list of LUTs

`luts.json` is the list of all LUTs in one file. Each entry has the id, the name, the path of the file, the size in bytes, the SHA-256, the input and output colour space, the source, the licence, the page on m-mode.cam and the ZIP download.

## How the LUTs are made

- **Film looks from spektrafilm (15 files).** [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato is an open-source spectral model of film. Each LUT is one film profile and one print profile, baked into one 33-point cube at revision `3bb2c2d`. A slide film is scanned directly, with no print stage. There is no automatic exposure change and no additional creative grade.
- **Tri-X 400.** The LUT comes from the Hald image of [t3mujinpack](https://github.com/t3mujin/t3mujinpack) by João Almeida, sampled again to a 33-point cube.
- **Original LUTs.** M-MODE made these looks. The method is not in this repository.

The file `CHANGELOG.txt` in each folder of `luts/` gives the details for each file.

## Licences

Each folder has its own licence. The licence of one folder does not change the licence of a different folder.

| Folder | Content | Licence | Main conditions |
| --- | --- | --- | --- |
| `luts/original/` | 12 original LUTs by M-MODE | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Credit M-MODE, with a link to https://m-mode.cam. |
| `luts/spektrafilm/` | 15 film looks made from spektrafilm | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | Credit Andrea Volpato and spektrafilm. Share a changed LUT with the same licence. |
| `luts/t3mujinpack/` | Tri-X 400 | MIT | Keep the copyright notice of João Almeida with each copy. |
| `figures/`, `luts.json`, `README.md` | Measured data and text by M-MODE | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Credit M-MODE, with a link to https://m-mode.cam. |
| `scripts/` | The measure script by M-MODE | MIT | Keep the copyright notice. |

A photograph or a video that you grade with a LUT is your own work. See the `LICENSE.txt` in each folder for the full conditions.

## No affiliation

The film names identify the film stocks that the looks simulate. M-MODE and Monoproxy Studio have no affiliation with Kodak or Fujifilm. The film manufacturers did not make or endorse these LUTs.

## Contact

If a file has a problem, open an issue in this repository. For M-MODE, see [m-mode.cam/support](https://m-mode.cam/support).

M-MODE is made by Monoproxy Studio, Australia.
