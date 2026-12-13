"""
Módulo para mapeamento de coordenadas de pixels para coordenadas do hideout.
"""

import math
from typing import List, Tuple
from .config import DEFAULT_SPACING, WAYPOINT_X, WAYPOINT_Y


def map_pixels_to_hideout_coordinates(
    pixel_coordinates: List[Tuple[int, int]],
    image_width: int,
    image_height: int,
    center_x: int = None,
    center_y: int = None,
    spacing: int = DEFAULT_SPACING,
    use_pixel_center: bool = True,
    flip_horizontal: bool = False,
    flip_vertical: bool = False,
    rotate_degrees: int = 0
) -> List[Tuple[int, int]]:
    """
    Mapeia coordenadas de pixels da imagem para coordenadas do hideout.
    
    Args:
        pixel_coordinates: Lista de tuplas (x, y) de pixels pretos
        image_width: Largura da imagem em pixels
        image_height: Altura da imagem em pixels
        center_x: Coordenada X central no hideout (None = usar waypoint)
        center_y: Coordenada Y central no hideout (None = usar waypoint)
        spacing: Espaçamento entre elementos em unidades do hideout
        use_pixel_center: Se True, usa o centro dos pixels pretos; se False, usa o centro da imagem
    
    Returns:
        Lista de tuplas (hideout_x, hideout_y) mapeadas
    """
    # Usar waypoint como centro se não especificado
    if center_x is None:
        center_x = WAYPOINT_X
    if center_y is None:
        center_y = WAYPOINT_Y
    
    # Converter graus para radianos
    angle_rad = math.radians(rotate_degrees)
    cos_a = math.cos(angle_rad)
    sin_a = math.sin(angle_rad)
    
    # Calcular centro da imagem para rotação
    center_img_x = image_width / 2.0
    center_img_y = image_height / 2.0
    
    if use_pixel_center and pixel_coordinates:
        # Calcular centro dos pixels pretos após rotação
        from .image_processor import get_pixel_bounds
        
        # Aplicar rotação nas coordenadas para calcular bounds
        rotated_coords = []
        for px, py in pixel_coordinates:
            # Transladar para origem (centro da imagem)
            dx = px - center_img_x
            dy = py - center_img_y
            
            # Aplicar rotação
            new_dx = dx * cos_a - dy * sin_a
            new_dy = dx * sin_a + dy * cos_a
            
            # Transladar de volta
            new_x = new_dx + center_img_x
            new_y = new_dy + center_img_y
            rotated_coords.append((new_x, new_y))
        
        min_x, min_y, max_x, max_y = get_pixel_bounds(rotated_coords)
        pixel_center_x = (min_x + max_x) / 2
        pixel_center_y = (min_y + max_y) / 2
        
        # Calcular offset para centralizar o centro dos pixels no waypoint original
        # O waypoint original está em center_x, center_y
        offset_x = center_x - pixel_center_x * spacing
        offset_y = center_y - pixel_center_y * spacing
    else:
        # Para rotação arbitrária, calcular bounding box aproximado
        # Considerar os 4 cantos da imagem rotacionados
        corners = [
            (0, 0),
            (image_width, 0),
            (image_width, image_height),
            (0, image_height)
        ]
        
        rotated_corners = []
        for cx, cy in corners:
            dx = cx - center_img_x
            dy = cy - center_img_y
            new_dx = dx * cos_a - dy * sin_a
            new_dy = dx * sin_a + dy * cos_a
            rotated_corners.append((new_dx + center_img_x, new_dy + center_img_y))
        
        min_x = min(x for x, y in rotated_corners)
        max_x = max(x for x, y in rotated_corners)
        min_y = min(y for x, y in rotated_corners)
        max_y = max(y for x, y in rotated_corners)
        
        effective_width = max_x - min_x
        effective_height = max_y - min_y
        
        # Calcular offset para centralizar
        offset_x = center_x - (min_x + effective_width / 2) * spacing
        offset_y = center_y - (min_y + effective_height / 2) * spacing
    
    # Mapear cada pixel com opções de transformação
    hideout_coordinates = []
    
    for pixel_x, pixel_y in pixel_coordinates:
        # Aplicar rotação (qualquer ângulo)
        if rotate_degrees != 0:
            # Transladar para origem (centro da imagem)
            dx = pixel_x - center_img_x
            dy = pixel_y - center_img_y
            
            # Aplicar rotação
            new_dx = dx * cos_a - dy * sin_a
            new_dy = dx * sin_a + dy * cos_a
            
            # Transladar de volta
            pixel_x = new_dx + center_img_x
            pixel_y = new_dy + center_img_y
        
        # Aplicar espelhamento se necessário (após rotação)
        if flip_horizontal or flip_vertical:
            # Calcular bounds da imagem rotacionada para espelhamento correto
            if rotate_degrees != 0:
                corners = [
                    (0, 0),
                    (image_width, 0),
                    (image_width, image_height),
                    (0, image_height)
                ]
                rotated_corners = []
                for cx, cy in corners:
                    dx = cx - center_img_x
                    dy = cy - center_img_y
                    new_dx = dx * cos_a - dy * sin_a
                    new_dy = dx * sin_a + dy * cos_a
                    rotated_corners.append((new_dx + center_img_x, new_dy + center_img_y))
                
                min_x = min(x for x, y in rotated_corners)
                max_x = max(x for x, y in rotated_corners)
                min_y = min(y for x, y in rotated_corners)
                max_y = max(y for x, y in rotated_corners)
                
                effective_width = max_x - min_x
                effective_height = max_y - min_y
                effective_center_x = (min_x + max_x) / 2
                effective_center_y = (min_y + max_y) / 2
            else:
                effective_width = image_width
                effective_height = image_height
                effective_center_x = center_img_x
                effective_center_y = center_img_y
            
            if flip_horizontal:
                pixel_x = effective_center_x + (effective_center_x - pixel_x)
            if flip_vertical:
                pixel_y = effective_center_y + (effective_center_y - pixel_y)
        
        hideout_x = int(offset_x + pixel_x * spacing)
        hideout_y = int(offset_y + pixel_y * spacing)
        hideout_coordinates.append((hideout_x, hideout_y))
    
    return hideout_coordinates


def calculate_image_bounds(
    image_width: int,
    image_height: int,
    center_x: int = None,
    center_y: int = None,
    spacing: int = DEFAULT_SPACING
) -> Tuple[int, int, int, int]:
    """
    Calcula os limites (bounding box) da imagem no hideout.
    
    Args:
        image_width: Largura da imagem em pixels
        image_height: Altura da imagem em pixels
        center_x: Coordenada X central no hideout
        center_y: Coordenada Y central no hideout
        spacing: Espaçamento entre elementos
    
    Returns:
        Tupla (min_x, min_y, max_x, max_y)
    """
    if center_x is None:
        center_x = WAYPOINT_X
    if center_y is None:
        center_y = WAYPOINT_Y
    
    offset_x = center_x - (image_width / 2) * spacing
    offset_y = center_y - (image_height / 2) * spacing
    
    min_x = int(offset_x)
    min_y = int(offset_y)
    max_x = int(offset_x + image_width * spacing)
    max_y = int(offset_y + image_height * spacing)
    
    return (min_x, min_y, max_x, max_y)

