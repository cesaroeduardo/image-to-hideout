"""
Configurações do sistema de conversão de imagens para hideout.
"""

# Elementos decorativos disponíveis
ELEMENTS = {
    "dense": {
        "name": "Faridun Cloth",
        "hash": 3972091508,
        "fv_range": [5]  # Variantes disponíveis
    },
    "sparse": {
        "name": "Fringe Moss",
        "hash": 1459723677,
        "fv_range": [2]
    }
}

# Configurações de espaçamento e posicionamento
DEFAULT_SPACING = 3  # Espaçamento entre elementos em unidades do hideout
WAYPOINT_X = 759
WAYPOINT_Y = 648

# Configurações de densidade
DENSITY_WINDOW_SIZE = 3  # Tamanho da janela para análise de densidade (3x3)
DENSITY_THRESHOLD = 5  # Número mínimo de pixels na janela para ser considerado "denso"

# Configurações de processamento de imagem
DEFAULT_SCALE = 1.0  # Fator de escala (1.0 = tamanho original)
DEFAULT_THRESHOLD = 128  # Threshold para binarização (0-255)

# Configurações de transformação padrão
DEFAULT_ROTATION = -135  # Rotação padrão em graus
DEFAULT_FLIP_HORIZONTAL = True  # Flip horizontal padrão

# Limite do jogo
MAX_HIDEOUT_ITEMS = 750  # Limite máximo de itens no hideout do Path of Exile

# Elementos funcionais que devem ser preservados (não removidos)
FUNCTIONAL_ELEMENTS = [
    "Stash",
    "Guild Stash",
    "Waypoint",
    "Ziggurat Map Device",
    "Map Device",
    "Relic Locker",
    "Reforging Bench",
    "Salvage Bench",
    "Well",
    "Recombinator",
    "Wardrobe Decoration",
    "Ange",
    "Alva",
    "Zelina",
    "Zolin",
    "Doryani",
    "Rog",
    "Tujen",
    "Dannig",
    "Gwen"
]

# Elementos decorativos conhecidos (serão removidos antes de adicionar novos)
DECORATIVE_ELEMENTS = [
    "Cave Petrified Figure",
    "Vaal Chair",
    "Forest Fern",
    "Faridun Cloth",
    "Fringe Moss"
]

