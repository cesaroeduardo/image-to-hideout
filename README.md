# image-to-hideout

**English** | [Português abaixo](#português)

## English

Turns an image into a drawing made of decorations in your **Path of Exile 2** hideout. The tool reads the image, picks the dark pixels and places one decoration on each of them, producing a `.hideout` file you can import in game.

### Requirements

- Python 3.10 or newer
- Pillow and numpy (installed from `requirements.txt`)

### Install

```bash
git clone https://github.com/cesaroeduardo/image-to-hideout.git
cd image-to-hideout
pip install -r requirements.txt
```

### Export a template from the game

1. Go to your hideout and open edit mode.
2. If you want to choose the decorations used for the drawing, place one or two decorations in the hideout and leave them last (they will be used as "pixels").
3. Click **Export** in the toolbar at the bottom of the screen and save the `.hideout` file.

Using a template is recommended: it keeps your stash, waypoint, NPCs and other stations in place.

### Usage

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

### How decorations are picked

- Each dark pixel in the image becomes one decoration.
- The tool measures the density of dark pixels in a 3x3 window around each pixel.
- With `--template`, it uses the decorations already in the template: the second to last is used for dense areas and the last one for sparse areas. If the template has only one decoration, it is used for both.
- Without a template, it uses "Faridun Cloth" for dense areas and "Fringe Moss" for sparse areas.
- Each decoration gets a random rotation (use `--seed` to reproduce it).
- Old decorations from the template are removed, and functional elements (stash, waypoint, stations, NPCs) are kept.

### 750 item limit

A hideout holds at most 750 items, including functional elements. If the drawing goes over that, the tool removes pixels evenly until it fits and prints a warning. To reduce the count, shrink the image with `--scale` (for example `--scale 0.5`) or use a smaller image.

### Import in game

1. Go to your hideout and open edit mode.
2. Click **Import** in the toolbar at the bottom of the screen.
3. Choose the generated `.hideout` file.

Tip: export your hideout before importing, so you can go back to the previous layout.

### Tips

- Use high-contrast images, ideally a black drawing on a white background.
- Tune `--threshold` if light parts disappear (raise it) or if the background turns into pixels (lower it).
- Use `--scale` to control the size and the number of decorations.
- Pixel art and simple logos usually give the best results.

### File format

A `.hideout` file is JSON with `version`, `language`, `hideout_name`, `hideout_hash` and `doodads`. Each doodad has `hash` (object type), `x`, `y`, `r` (rotation from 0 to 65535) and `fv` (variant).

### Examples

- `examples/heart.pgm`: test image (pixel art heart).
- `examples/grama.hideout`: hideout template (Canal Hideout) with one decoration.
- `examples/toucan.hideout`: example output, a toucan drawing.

### License

MIT. See [LICENSE](LICENSE).

Made by Eduardo de Cesaro (@reidophotoshops)

---

## Português

Transforma uma imagem em um desenho feito com decorações no seu hideout do **Path of Exile 2**. O programa lê a imagem, separa os pixels escuros e coloca uma decoração em cada um deles, gerando um arquivo `.hideout` que pode ser importado no jogo.

### Requisitos

- Python 3.10 ou superior
- Pillow e numpy (instalados pelo `requirements.txt`)

### Instalação

```bash
git clone https://github.com/cesaroeduardo/image-to-hideout.git
cd image-to-hideout
pip install -r requirements.txt
```

### Exportar um modelo do jogo

1. Entre no seu hideout e abra o modo de edição.
2. Se quiser escolher as decorações do desenho, coloque no hideout uma ou duas decorações e deixe-as por último (elas serão usadas como "pixels").
3. Clique em **Export** na barra de ferramentas na parte de baixo da tela e salve o arquivo `.hideout`.

Usar um modelo é recomendado: ele mantém o stash, o waypoint, os NPCs e as outras estações no lugar.

### Uso

```bash
python -m image_to_hideout.main <imagem> <saida.hideout> --template <modelo.hideout>
```

Exemplo com os arquivos do repositório:

```bash
python -m image_to_hideout.main examples/heart.pgm heart.hideout --template examples/grama.hideout
```

| Opção | O que faz | Padrão |
| --- | --- | --- |
| `image` | Imagem de entrada (PNG, JPG etc.) | obrigatório |
| `output` | Arquivo `.hideout` de saída | obrigatório |
| `--template` | Hideout base exportado do jogo, preserva os elementos funcionais | nenhum (se o arquivo de saída já existir, ele é usado como modelo) |
| `--spacing` | Espaçamento entre as decorações, em unidades do hideout | 3 |
| `--scale` | Escala da imagem antes de converter | 1.0 |
| `--threshold` | Limite de preto e branco, de 0 a 255 | 128 |
| `--center-x`, `--center-y` | Centro do desenho no hideout | posição do waypoint do modelo (ou 759, 648) |
| `--rotate` | Rotação da imagem em graus | -135 |
| `--flip-h` | Espelha a imagem na horizontal | ativado |
| `--no-flip-h` | Desativa o espelhamento horizontal | |
| `--flip-v` | Espelha a imagem na vertical | desativado |
| `--seed` | Semente aleatória, para repetir o mesmo resultado | nenhuma |

A rotação de -135 graus e o espelhamento horizontal padrão deixam a imagem alinhada com a visão isométrica do jogo. Se o desenho aparecer torto ou invertido, ajuste `--rotate` e `--no-flip-h`.

### Como as decorações são escolhidas

- Cada pixel escuro da imagem vira uma decoração.
- O programa mede a densidade de pixels escuros numa janela 3x3 ao redor de cada pixel.
- Com `--template`, ele usa as decorações que estão no modelo: a penúltima vira os pixels de áreas densas e a última vira os de áreas esparsas. Se o modelo tiver só uma decoração, ela é usada nas duas.
- Sem modelo, usa "Faridun Cloth" nas áreas densas e "Fringe Moss" nas áreas esparsas.
- A rotação de cada decoração é aleatória (use `--seed` para repetir).
- As decorações antigas do modelo são removidas e os elementos funcionais (stash, waypoint, estações, NPCs) são mantidos.

### Limite de 750 itens

O hideout aceita no máximo 750 itens, contando os elementos funcionais. Se o desenho passar disso, o programa remove pixels de forma uniforme até caber e avisa no terminal. Para reduzir, diminua a imagem com `--scale` (por exemplo `--scale 0.5`) ou use uma imagem menor.

### Importar no jogo

1. Entre no hideout e abra o modo de edição.
2. Clique em **Import** na barra de ferramentas na parte de baixo da tela.
3. Escolha o arquivo `.hideout` gerado.

Dica: exporte o seu hideout antes de importar, assim você consegue voltar ao layout anterior.

### Dicas

- Use imagens com bastante contraste, de preferência desenho preto em fundo branco.
- Ajuste `--threshold` se partes claras demais sumirem (aumente) ou se o fundo virar pixel (diminua).
- Use `--scale` para controlar o tamanho e a quantidade de decorações.
- Pixel art e logos simples costumam dar os melhores resultados.

### Formato do arquivo

O `.hideout` é um JSON com `version`, `language`, `hideout_name`, `hideout_hash` e `doodads`. Cada doodad tem `hash` (tipo do objeto), `x`, `y`, `r` (rotação de 0 a 65535) e `fv` (variante).

### Exemplos

- `examples/heart.pgm`: imagem de teste (pixel art de um coração).
- `examples/grama.hideout`: modelo de hideout (Canal Hideout) com uma decoração.
- `examples/toucan.hideout`: exemplo de resultado, o desenho de um tucano.

### Licença

MIT. Veja [LICENSE](LICENSE).

Feito por Eduardo de Cesaro (@reidophotoshops)
