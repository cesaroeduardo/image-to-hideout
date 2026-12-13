"""
Módulo para processamento de imagens: carregamento, redimensionamento e binarização.
"""

from PIL import Image
import numpy as np
from typing import Tuple, List


def load_and_process_image(
    image_path: str,
    scale: float = 1.0,
    threshold: int = 128
) -> Tuple[np.ndarray, int, int]:
    """
    Carrega uma imagem, redimensiona, converte para escala de cinza e binariza.
    
    Args:
        image_path: Caminho para a imagem
        scale: Fator de escala (1.0 = tamanho original)
        threshold: Threshold para binarização (0-255)
    
    Returns:
        Tupla contendo:
        - Matriz binária de pixels (0 = branco/fundo, 1 = preto/pixel)
        - Largura da imagem processada
        - Altura da imagem processada
    """
    # Carregar imagem
    img = Image.open(image_path)
    
    # Converter para RGB se necessário
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    # Redimensionar se necessário
    if scale != 1.0:
        new_width = int(img.width * scale)
        new_height = int(img.height * scale)
        img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
    
    # Converter para escala de cinza
    img_gray = img.convert('L')
    
    # Converter para array numpy
    img_array = np.array(img_gray)
    
    # Binarizar: pixels abaixo do threshold viram 1 (preto), acima viram 0 (branco)
    # Invertemos para que pixels escuros (pretos) sejam 1
    binary_array = (img_array < threshold).astype(int)
    
    return binary_array, img.width, img.height


def get_pixel_coordinates(binary_array: np.ndarray) -> list:
    """
    Extrai coordenadas de todos os pixels pretos (valor 1) da matriz binária.
    
    Args:
        binary_array: Matriz binária de pixels
    
    Returns:
        Lista de tuplas (x, y) para cada pixel preto
    """
    # Encontrar índices onde o valor é 1 (pixel preto)
    y_coords, x_coords = np.where(binary_array == 1)
    
    # Retornar como lista de tuplas (x, y)
    return list(zip(x_coords, y_coords))


def get_pixel_bounds(pixel_coordinates: list) -> Tuple[int, int, int, int]:
    """
    Calcula os limites (bounding box) dos pixels pretos.
    
    Args:
        pixel_coordinates: Lista de tuplas (x, y) de pixels
    
    Returns:
        Tupla (min_x, min_y, max_x, max_y)
    """
    if not pixel_coordinates:
        return (0, 0, 0, 0)
    
    x_coords = [x for x, y in pixel_coordinates]
    y_coords = [y for x, y in pixel_coordinates]
    
    return (min(x_coords), min(y_coords), max(x_coords), max(y_coords))

