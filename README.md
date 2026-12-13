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

## License

MIT. See [LICENSE](LICENSE).

Made by Eduardo de Cesaro ([@reidophotoshops](https://x.com/reidophotoshops))

If this tool was useful, you can support me on [Buy Me a Coffee](https://buymeacoffee.com/reidophotoshops).

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-support-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/reidophotoshops)
