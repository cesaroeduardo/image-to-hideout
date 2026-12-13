"""
Módulo para seleção de elementos decorativos baseada em densidade de pixels.
"""

import random
import numpy as np
from typing import List, Tuple, Dict
import image_to_hideout.config as config
from .config import (
    DENSITY_WINDOW_SIZE,
    DENSITY_THRESHOLD
)


def calculate_pixel_density(
    binary_array: np.ndarray,
    x: int,
    y: int,
    window_size: int = DENSITY_WINDOW_SIZE
) -> int:
    """
    Calcula a densidade de pixels pretos em uma janela ao redor de um pixel.
    
    Args:
        binary_array: Matriz binária de pixels
        x: Coordenada X do pixel
        y: Coordenada Y do pixel
        window_size: Tamanho da janela (janela será window_size x window_size)
    
    Returns:
        Número de pixels pretos na janela
    """
    height, width = binary_array.shape
    half_window = window_size // 2
    
    # Calcular limites da janela
    x_min = max(0, x - half_window)
    x_max = min(width, x + half_window + 1)
    y_min = max(0, y - half_window)
    y_max = min(height, y + half_window + 1)
    
    # Extrair janela e contar pixels pretos
    window = binary_array[y_min:y_max, x_min:x_max]
    density = np.sum(window == 1)
    
    return density


def select_element_for_pixel(
    binary_array: np.ndarray,
    x: int,
    y: int,
    density: int = None
) -> Dict[str, any]:
    """
    Seleciona o elemento apropriado para um pixel baseado em sua densidade local.
    
    Args:
        binary_array: Matriz binária de pixels
        x: Coordenada X do pixel
        y: Coordenada Y do pixel
        density: Densidade pré-calculada (None = calcular)
    
    Returns:
        Dicionário com informações do elemento selecionado:
        {
            "name": nome do elemento,
            "hash": hash do elemento,
            "fv": flavor/variant selecionado,
            "r": rotação aleatória
        }
    """
    # Calcular densidade se não fornecida
    if density is None:
        density = calculate_pixel_density(binary_array, x, y)
    
    # Selecionar elemento baseado em densidade
    if density >= DENSITY_THRESHOLD:
        element_type = "dense"
    else:
        element_type = "sparse"
    
    element_config = config.ELEMENTS[element_type]
    
    # Selecionar fv aleatório da lista disponível
    fv = random.choice(element_config["fv_range"])
    
    # Gerar rotação aleatória (0-65535)
    rotation = random.randint(0, 65535)
    
    return {
        "name": element_config["name"],
        "hash": element_config["hash"],
        "fv": fv,
        "r": rotation
    }


def select_elements_for_pixels(
    binary_array: np.ndarray,
    pixel_coordinates: List[Tuple[int, int]],
    template_elements: List[Dict] = None
) -> List[Dict[str, any]]:
    """
    Seleciona elementos para todos os pixels fornecidos.
    
    Args:
        binary_array: Matriz binária de pixels
        pixel_coordinates: Lista de tuplas (x, y) de pixels
        template_elements: Lista opcional de elementos do template (últimos 2 serão usados)
    
    Returns:
        Lista de dicionários com informações dos elementos selecionados
    """
    # Usar elementos do template se disponíveis
    import image_to_hideout.config as config
    original_elements = None
    
    if template_elements and len(template_elements) >= 2:
        # Usar os 2 últimos elementos do template
        dense_element = template_elements[-2]  # Penúltimo para denso
        sparse_element = template_elements[-1]  # Último para esparso
        
        # Atualizar ELEMENTS temporariamente
        original_elements = config.ELEMENTS.copy()
        config.ELEMENTS = {
            "dense": {
                "name": dense_element["name"],
                "hash": dense_element["hash"],
                "fv_range": [dense_element.get("fv", 0)]
            },
            "sparse": {
                "name": sparse_element["name"],
                "hash": sparse_element["hash"],
                "fv_range": [sparse_element.get("fv", 0)]
            }
        }
    
    elements = []
    
    # Calcular densidades para todos os pixels de uma vez (otimização)
    density_map = {}
    for x, y in pixel_coordinates:
        density_map[(x, y)] = calculate_pixel_density(binary_array, x, y)
    
    # Selecionar elementos
    for x, y in pixel_coordinates:
        density = density_map[(x, y)]
        element = select_element_for_pixel(binary_array, x, y, density)
        elements.append(element)
    
    # Restaurar elementos originais se foram alterados
    if original_elements is not None:
        config.ELEMENTS = original_elements
    
    return elements

