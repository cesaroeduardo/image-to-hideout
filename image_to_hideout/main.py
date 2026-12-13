"""
Interface CLI principal do sistema de conversão de imagens para hideout.
"""

import argparse
import sys
import random
from pathlib import Path

from .image_processor import load_and_process_image, get_pixel_coordinates
from .coordinate_mapper import map_pixels_to_hideout_coordinates
from .element_selector import select_elements_for_pixels
from .hideout_generator import generate_hideout, load_hideout_template, get_waypoint_coordinates, get_template_decorative_elements
from .config import (
    DEFAULT_SPACING,
    DEFAULT_SCALE,
    DEFAULT_THRESHOLD,
    DEFAULT_ROTATION,
    DEFAULT_FLIP_HORIZONTAL,
    MAX_HIDEOUT_ITEMS,
    WAYPOINT_X,
    WAYPOINT_Y
)


def main():
    """Função principal da CLI."""
    parser = argparse.ArgumentParser(
        description="Converte imagens em arte ASCII para hideouts do Path of Exile 2"
    )
    
    parser.add_argument(
        "image",
        type=str,
        help="Caminho para a imagem de entrada"
    )
    
    parser.add_argument(
        "output",
        type=str,
        help="Caminho para o arquivo .hideout de saída"
    )
    
    parser.add_argument(
        "--template",
        type=str,
        default=None,
        help="Caminho para template base do hideout (preserva elementos funcionais)"
    )
    
    parser.add_argument(
        "--spacing",
        type=int,
        default=DEFAULT_SPACING,
        help=f"Espaçamento entre elementos (padrão: {DEFAULT_SPACING})"
    )
    
    parser.add_argument(
        "--center-x",
        type=int,
        default=None,
        help=f"Coordenada X central no hideout (padrão: {WAYPOINT_X})"
    )
    
    parser.add_argument(
        "--center-y",
        type=int,
        default=None,
        help=f"Coordenada Y central no hideout (padrão: {WAYPOINT_Y})"
    )
    
    parser.add_argument(
        "--scale",
        type=float,
        default=DEFAULT_SCALE,
        help=f"Fator de escala da imagem (padrão: {DEFAULT_SCALE})"
    )
    
    parser.add_argument(
        "--threshold",
        type=int,
        default=DEFAULT_THRESHOLD,
        help=f"Threshold de binarização 0-255 (padrão: {DEFAULT_THRESHOLD})"
    )
    
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Seed para geração aleatória (para resultados reproduzíveis)"
    )
    
    parser.add_argument(
        "--flip-h",
        action="store_true",
        help="Espelhar imagem horizontalmente"
    )
    
    parser.add_argument(
        "--no-flip-h",
        action="store_false",
        dest="flip_h",
        help="Desabilitar flip horizontal"
    )
    
    parser.add_argument(
        "--flip-v",
        action="store_true",
        help="Espelhar imagem verticalmente"
    )
    
    parser.add_argument(
        "--rotate",
        type=float,
        default=DEFAULT_ROTATION,
        help=f"Rotacionar imagem em graus (padrão: {DEFAULT_ROTATION})"
    )
    
    args = parser.parse_args()
    
    # Aplicar padrões se não especificados
    # flip_h: se --no-flip-h foi usado, será False; caso contrário, usar padrão (True)
    if not hasattr(args, 'flip_h'):
        args.flip_h = DEFAULT_FLIP_HORIZONTAL
    # Se flip_h foi definido via --no-flip-h, manter False; senão usar padrão
    elif not hasattr(args, 'flip_h') or args.flip_h is None:
        args.flip_h = DEFAULT_FLIP_HORIZONTAL
    
    # Validar arquivo de imagem
    image_path = Path(args.image)
    if not image_path.exists():
        print(f"Erro: Arquivo de imagem não encontrado: {args.image}", file=sys.stderr)
        sys.exit(1)
    
    # Definir seed se fornecido
    if args.seed is not None:
        random.seed(args.seed)
    
    print(f"Processando imagem: {args.image}")
    
    # 1. Processar imagem
    print("Carregando e processando imagem...")
    try:
        binary_array, image_width, image_height = load_and_process_image(
            str(image_path),
            scale=args.scale,
            threshold=args.threshold
        )
        print(f"  Dimensões: {image_width}x{image_height} pixels")
    except Exception as e:
        print(f"Erro ao processar imagem: {e}", file=sys.stderr)
        sys.exit(1)
    
    # 2. Extrair coordenadas de pixels pretos
    print("Extraindo coordenadas de pixels...")
    pixel_coordinates = get_pixel_coordinates(binary_array)
    print(f"  {len(pixel_coordinates)} pixels pretos encontrados")
    
    if len(pixel_coordinates) == 0:
        print("Aviso: Nenhum pixel preto encontrado na imagem!", file=sys.stderr)
        sys.exit(1)
    
    # 3. Detectar coordenadas do waypoint ORIGINAL se não especificadas
    waypoint_x = args.center_x
    waypoint_y = args.center_y
    
    if waypoint_x is None or waypoint_y is None:
        # Tentar carregar template para detectar waypoint ORIGINAL (antes de qualquer modificação)
        template_path = args.template
        if template_path is None and Path(args.output).exists():
            template_path = args.output
        
        if template_path and Path(template_path).exists():
            try:
                # Carregar template ORIGINAL (sem filtrar elementos)
                template_data = load_hideout_template(template_path)
                waypoint_coords = get_waypoint_coordinates(template_data)
                if waypoint_coords:
                    waypoint_x, waypoint_y = waypoint_coords
                    print(f"  Waypoint original detectado: x={waypoint_x}, y={waypoint_y}")
                else:
                    print(f"  Aviso: Waypoint não encontrado no template, usando valores padrão")
            except Exception as e:
                print(f"  Aviso: Erro ao detectar waypoint: {e}, usando valores padrão")
    
    # 4. Mapear para coordenadas do hideout
    print("Mapeando coordenadas para o hideout...")
    if args.rotate != 0:
        print(f"  Rotacionando imagem: {args.rotate} graus")
    hideout_coordinates = map_pixels_to_hideout_coordinates(
        pixel_coordinates,
        image_width,
        image_height,
        center_x=waypoint_x,
        center_y=waypoint_y,
        spacing=args.spacing,
        flip_horizontal=args.flip_h,
        flip_vertical=args.flip_v,
        rotate_degrees=args.rotate
    )
    
    # 5. Detectar elementos do template se disponível
    template_elements = None
    template_path_for_elements = args.template
    if template_path_for_elements is None and Path(args.output).exists():
        template_path_for_elements = args.output
    
    if template_path_for_elements and Path(template_path_for_elements).exists():
        template_elements = get_template_decorative_elements(template_path_for_elements)
        if template_elements:
            print(f"  Elementos do template detectados:")
            for i, elem in enumerate(template_elements):
                print(f"    {i+1}. {elem['name']} (hash: {elem['hash']}, fv: {elem['fv']})")
    
    # 6. Selecionar elementos baseado em densidade
    print("Selecionando elementos baseado em densidade...")
    elements = select_elements_for_pixels(binary_array, pixel_coordinates, template_elements=template_elements)
    
    # Contar elementos por tipo
    element_counts = {}
    for element in elements:
        name = element["name"]
        element_counts[name] = element_counts.get(name, 0) + 1
    
    print("  Elementos selecionados:")
    for name, count in element_counts.items():
        print(f"    {name}: {count}")
    
    # 6. Gerar arquivo hideout
    print(f"Gerando arquivo hideout: {args.output}")
    
    # Usar template se fornecido, senão usar output como template se existir
    template_path = args.template
    if template_path is None and Path(args.output).exists():
        template_path = args.output
        print(f"  Usando {args.output} como template base")
    
    try:
        functional_count, added_count = generate_hideout(
            template_path,
            elements,
            hideout_coordinates,
            args.output
        )
        
        total_items = functional_count + added_count
        
        print(f"  Arquivo gerado com sucesso!")
        print(f"  Elementos funcionais: {functional_count}")
        print(f"  Elementos decorativos adicionados: {added_count}")
        print(f"  Total de itens: {total_items}/{MAX_HIDEOUT_ITEMS}")
        
        if len(elements) > added_count:
            print(f"  Aviso: {len(elements) - added_count} elementos foram removidos para respeitar o limite de {MAX_HIDEOUT_ITEMS} itens")
        
        if total_items >= MAX_HIDEOUT_ITEMS:
            print(f"  Aviso: Limite de {MAX_HIDEOUT_ITEMS} itens atingido!")
    except Exception as e:
        print(f"Erro ao gerar hideout: {e}", file=sys.stderr)
        sys.exit(1)
    
    print("Concluído!")


if __name__ == "__main__":
    main()

