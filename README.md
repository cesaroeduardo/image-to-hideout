# image-to-hideout

Turns an image into a drawing made of decorations in your **Path of Exile 2** hideout. The tool reads the image, picks the dark pixels and places one decoration on each of them, producing a `.hideout` file you can import in game.

<table>
  <tr>
    <th align="center">Input image</th>
    <th align="center">Result in game</th>
  </tr>
  <tr>
    <td align="center"><img src="examples/toucan-source.png" alt="Input image: pixel art toucan with the text le toucan has arrived" width="440"></td>
    <td align="center"><img src="examples/toucan-in-game.jpg" alt="Result in game: a toucan drawing made of decorations in a Path of Exile 2 hideout" width="440"></td>
  </tr>
</table>

*Result in game. Import [`examples/toucan-in-game.hideout`](examples/toucan-in-game.hideout) to try it yourself.*

## Requirements

- Python 3.10 or newer
- Pillow and numpy (installed from `requirements.txt`)

## Install

```bash
git clone https://github.com/cesaroeduardo/image-to-hideout.git
cd image-to-hideout
pip install -r requirements.txt
```

## Export a template from the game

1. Go to your hideout and open edit mode.
2. If you want to choose the decorations used for the drawing, place one or two decorations in the hideout and leave them last (they will be used as "pixels").
3. Click **Export** in the toolbar at the bottom of the screen and save the `.hideout` file.

Using a template is recommended: it keeps your stash, waypoint, NPCs and other stations in place.

## Usage

```bash
python -m image_to_hideout.main <image> <output.hideout> --template <template.hideout>
```

Example with the repository files:

```bash
python -m image_to_hideout.main examples/heart.pgm heart.hideout --template examples/grama.hideout
```

| Option | What it does | Default |
| --- | --- | --- |
| `image` | Input image (PNG, JPG, etc.) | required |
| `output` | Output `.hideout` file | required |
| `--template` | Base hideout exported from the game, keeps functional elements | none (if the output file already exists, it is used as the template) |
| `--spacing` | Spacing between decorations, in hideout units | 3 |
| `--scale` | Image scale before conversion | 1.0 |
| `--threshold` | Black and white threshold, 0 to 255 | 128 |
| `--center-x`, `--center-y` | Center of the drawing in the hideout | waypoint position from the template (or 759, 648) |
| `--rotate` | Rotate the image, in degrees | -135 |
| `--flip-h` | Mirror the image horizontally | on |
| `--no-flip-h` | Disable horizontal mirroring | |
| `--flip-v` | Mirror the image vertically | off |
| `--seed` | Random seed, to reproduce the same result | none |

The default -135 degree rotation and horizontal flip align the image with the game's isometric view. If the drawing looks tilted or mirrored, adjust `--rotate` and `--no-flip-h`.

## How decorations are picked

- Each dark pixel in the image becomes one decoration.
- The tool measures the density of dark pixels in a 3x3 window around each pixel.
- With `--template`, it uses the decorations already in the template: the second to last is used for dense areas and the last one for sparse areas. If the template has only one decoration, it is used for both.
- Without a template, it uses "Faridun Cloth" for dense areas and "Fringe Moss" for sparse areas.
- Each decoration gets a random rotation (use `--seed` to reproduce it).
- Old decorations from the template are removed, and functional elements (stash, waypoint, stations, NPCs) are kept.

## 750 item limit

A hideout holds at most 750 items, including functional elements. If the drawing goes over that, the tool removes pixels evenly until it fits and prints a warning. To reduce the count, shrink the image with `--scale` (for example `--scale 0.5`) or use a smaller image.

## Import in game

> [!CAUTION]
> Back up your current hideout before importing: click **Export** and save the file. Importing replaces your current layout, and the backup is the only way to get it back.

1. Go to your hideout and open edit mode.
2. Click **Import** in the toolbar at the bottom center of the screen (highlighted in red in the image below).
3. Choose the generated `.hideout` file.

![The Import button highlighted in red in the hideout edit toolbar](examples/import-button.jpg)

## Limitations

The tool decides what to draw with a simple black and white threshold: every pixel darker than the threshold (128 by default) becomes a decoration. It does not understand shapes, colors or depth.

Because of that, it works best with **flat, monochrome images**:

- Pixel art and ASCII art
- Simple logos, silhouettes and emblems
- Black drawings on a white background
- Hard edges and few details

These usually turn into noisy blobs:

- Photos and 3D renders
- Gradients, shading, textures and soft shadows
- Low-contrast or colorful images

The 750 item limit also matters: each dark pixel becomes one decoration, so small, simple images work best. Large or detailed images get thinned out to fit, and details are lost.

### Good vs bad input images

Each example shows the input image on top and, below it, the black and white version the tool sees after the threshold.

**Good inputs** (green check): flat, monochrome images. The threshold keeps the drawing clean.

<table>
  <tr>
    <td align="center"><img src="examples/good/toucan-pixel-art.png" alt="Toucan, pixel art" width="130"><br><img src="examples/good/toucan-pixel-art-threshold.png" alt="Toucan, pixel art, as the tool sees it after the threshold" width="130"><br><sub>Toucan, pixel art</sub></td>
    <td align="center"><img src="examples/good/heart-pixel-art.png" alt="Heart, pixel art" width="130"><br><img src="examples/good/heart-pixel-art-threshold.png" alt="Heart, pixel art, as the tool sees it after the threshold" width="130"><br><sub>Heart, pixel art</sub></td>
    <td align="center"><img src="examples/good/pixel-cat.png" alt="Cat, pixel art" width="130"><br><img src="examples/good/pixel-cat-threshold.png" alt="Cat, pixel art, as the tool sees it after the threshold" width="130"><br><sub>Cat, pixel art</sub></td>
    <td align="center"><img src="examples/good/crown.png" alt="Crown logo" width="130"><br><img src="examples/good/crown-threshold.png" alt="Crown logo, as the tool sees it after the threshold" width="130"><br><sub>Crown logo</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="examples/good/sword.png" alt="Sword logo" width="130"><br><img src="examples/good/sword-threshold.png" alt="Sword logo, as the tool sees it after the threshold" width="130"><br><sub>Sword logo</sub></td>
    <td align="center"><img src="examples/good/skull.png" alt="Skull logo" width="130"><br><img src="examples/good/skull-threshold.png" alt="Skull logo, as the tool sees it after the threshold" width="130"><br><sub>Skull logo</sub></td>
    <td align="center"><img src="examples/good/star.png" alt="Star emblem" width="130"><br><img src="examples/good/star-threshold.png" alt="Star emblem, as the tool sees it after the threshold" width="130"><br><sub>Star emblem</sub></td>
  </tr>
</table>

**Bad inputs** (red X): 3D renders, photo-like images and real photos. Shading, gradients and shadows fall below the threshold and become solid blobs.

<table>
  <tr>
    <td align="center"><img src="examples/bad/sphere-3d.png" alt="3D sphere with shadow" width="130"><br><img src="examples/bad/sphere-3d-threshold.png" alt="3D sphere with shadow, as the tool sees it after the threshold" width="130"><br><sub>3D sphere with shadow</sub></td>
    <td align="center"><img src="examples/bad/torus-3d.png" alt="3D torus" width="130"><br><img src="examples/bad/torus-3d-threshold.png" alt="3D torus, as the tool sees it after the threshold" width="130"><br><sub>3D torus</sub></td>
    <td align="center"><img src="examples/bad/cube-3d.png" alt="3D cube with lighting" width="130"><br><img src="examples/bad/cube-3d-threshold.png" alt="3D cube with lighting, as the tool sees it after the threshold" width="130"><br><sub>3D cube with lighting</sub></td>
    <td align="center"><img src="examples/bad/landscape-photo.png" alt="Photo-like landscape" width="130"><br><img src="examples/bad/landscape-photo-threshold.png" alt="Photo-like landscape, as the tool sees it after the threshold" width="130"><br><sub>Photo-like landscape</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="examples/bad/portrait-photo.png" alt="Real photo: portrait" width="130"><br><img src="examples/bad/portrait-photo-threshold.png" alt="Real photo: portrait, as the tool sees it after the threshold" width="130"><br><sub>Real photo: portrait</sub></td>
    <td align="center"><img src="examples/bad/cat-photo.png" alt="Real photo: cat" width="130"><br><img src="examples/bad/cat-photo-threshold.png" alt="Real photo: cat, as the tool sees it after the threshold" width="130"><br><sub>Real photo: cat</sub></td>
    <td align="center"><img src="examples/bad/street-photo.png" alt="Real photo: city street" width="130"><br><img src="examples/bad/street-photo-threshold.png" alt="Real photo: city street, as the tool sees it after the threshold" width="130"><br><sub>Real photo: city street</sub></td>
    <td align="center"><img src="examples/bad/city-skyline-photo.png" alt="Real photo: city skyline" width="130"><br><img src="examples/bad/city-skyline-photo-threshold.png" alt="Real photo: city skyline, as the tool sees it after the threshold" width="130"><br><sub>Real photo: city skyline</sub></td>
  </tr>
</table>


**Photo credits** (real photos, all CC0, cropped to a square and resized):

- Portrait: [Monochrome woman face glitter (Unsplash)](https://commons.wikimedia.org/wiki/File:Monochrome_woman_face_glitter_(Unsplash).jpg) by Matheus Ferrero, [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- Cat: [Tabby cat with blue eyes](https://commons.wikimedia.org/wiki/File:Tabby_cat_with_blue_eyes-3336579.jpg) by AdinaVoicu, [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- City street: [Snowy Sainte-Famille Street in Quebec City](https://commons.wikimedia.org/wiki/File:Snowy_Sainte-Famille_Street_in_Quebec_City.jpg) by Wilfredo Rodríguez (Wilfredor), [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- City skyline: [Kondiaronk Belvedere, Montreal city, Canada](https://commons.wikimedia.org/wiki/File:Kondiaronk_Belvedere,_Montreal_city,_Canada.jpg) by Wilfredo Rodríguez (Wilfredor), [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

## For AI agents

If you are an AI assistant helping a user run this tool, follow these steps:

1. **Check the input image first.** Look at it before converting.
2. **Warn the user if it is not flat and monochrome.** Photos, 3D renders, gradients, shading, shadows, textures and colorful or low-contrast images will give poor results. Explain why: the tool only sees dark vs light pixels.
3. **Preprocess the image before converting** when it is not suitable:
   - Convert it to grayscale.
   - Increase the contrast.
   - Remove the background, or make it white. If the subject is light on a dark background, invert the image.
   - Posterize or threshold it to pure black and white.
   - Simplify or pixelate it to a small size, for example 64 to 128 px wide.
   - Clean up stray pixels.
4. **Preview the black and white result** and show it to the user. This preview is what the tool will see. Adjust the threshold or the preprocessing until the preview looks like the drawing the user wants.
5. **Generate the `.hideout` from the preprocessed image**, not from the original. If the preview has more than about 700 dark pixels, shrink the image first to stay under the 750 item limit.

Preprocessing example with Pillow:

```python
from PIL import Image, ImageOps, ImageFilter

img = Image.open("input.png").convert("L")          # grayscale
img = ImageOps.autocontrast(img)                     # increase contrast
img.thumbnail((128, 128), Image.Resampling.LANCZOS)  # simplify to a small size
img = img.filter(ImageFilter.MedianFilter(3))        # clean stray pixels
bw = img.point(lambda p: 0 if p < 128 else 255)      # pure black and white
bw.save("input-bw.png")                              # preview this before converting
```

Then convert the preview:

```bash
python -m image_to_hideout.main input-bw.png output.hideout --template template.hideout
```

## Tips

- Use high-contrast images, ideally a black drawing on a white background.
- Tune `--threshold` if light parts disappear (raise it) or if the background turns into pixels (lower it).
- Use `--scale` to control the size and the number of decorations.
- Pixel art and simple logos usually give the best results.

## File format

A `.hideout` file is JSON with `version`, `language`, `hideout_name`, `hideout_hash` and `doodads`. Each doodad has `hash` (object type), `x`, `y`, `r` (rotation from 0 to 65535) and `fv` (variant).

## Examples

- `examples/heart.pgm`: test image (pixel art heart).
- `examples/grama.hideout`: hideout template (Canal Hideout) with one decoration.
- `examples/toucan.hideout`: example output, a toucan drawing.
- `examples/toucan-in-game.hideout`: a toucan drawing as exported from the game.
- `examples/toucan-source.png`: the original pixel art toucan used to make the in-game example.
- `examples/toucan-in-game.jpg`: in-game screenshot of that toucan drawing.
- `examples/good/`: flat, monochrome input images that work well, each with its thresholded version (`*-threshold.png`).
- `examples/bad/`: 3D, photo-like and real photo input images that give poor results, each with its thresholded version (`*-threshold.png`).

## License

MIT. See [LICENSE](LICENSE).

Made by Eduardo de Cesaro ([@reidophotoshops](https://x.com/reidophotoshops))

If this tool was useful, you can support me on [Buy Me a Coffee](https://buymeacoffee.com/reidophotoshops).

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-support-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/reidophotoshops)
