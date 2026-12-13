"""
Módulo para geração do arquivo JSON final do hideout.
"""

import json
from typing import Dict, List, Tuple, Optional
from .config import FUNCTIONAL_ELEMENTS, DECORATIVE_ELEMENTS, MAX_HIDEOUT_ITEMS


def load_hideout_template(template_path: str) -> Dict:
    """
    Carrega um arquivo hideout existente como template.
    
    Args:
        template_path: Caminho para o arquivo .hideout
    
    Returns:
        Dicionário com os dados do hideout
    """
    try:
        with open(template_path, 'r', encoding='utf-8-sig') as f:
            content = f.read()
        return json.loads(content)
    except FileNotFoundError:
        raise FileNotFoundError(f"Template file not found: {template_path}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in template file: {e}")


def create_base_hideout(template_path: str = None) -> Dict:
    """
    Cria um hideout base preservando apenas elementos funcionais.
    
    Args:
        template_path: Caminho para template (None = criar do zero)
    
    Returns:
        Dicionário com estrutura base do hideout
    """
    if template_path:
        hideout_data = load_hideout_template(template_path)
    else:
        # Criar estrutura básica se não houver template
        hideout_data = {
            "version": 1,
            "language": "English",
            "hideout_name": "Canal Hideout",
            "hideout_hash": 60415,
            "doodads": {}
        }
    
    # Filtrar doodads: manter apenas funcionais
    if "doodads" in hideout_data:
        filtered_doodads = {}
        for name, data in hideout_data["doodads"].items():
            # Manter se for elemento funcional conhecido
            if name in FUNCTIONAL_ELEMENTS:
                filtered_doodads[name] = data
            # Remover elementos decorativos conhecidos
            elif any(decorative in name for decorative in DECORATIVE_ELEMENTS):
                continue
            # Manter outros elementos que não são decorativos conhecidos
            # (pode ser NPC ou outro elemento funcional não listado)
            elif name not in DECORATIVE_ELEMENTS:
                filtered_doodads[name] = data
        
        hideout_data["doodads"] = filtered_doodads
    else:
        hideout_data["doodads"] = {}
    
    return hideout_data


def count_functional_elements(hideout_data: Dict) -> int:
    """
    Conta quantos elementos funcionais existem no hideout.
    
    Args:
        hideout_data: Dados do hideout
    
    Returns:
        Número de elementos funcionais
    """
    if "doodads" not in hideout_data:
        return 0
    
    count = 0
    for name in hideout_data["doodads"].keys():
        if name in FUNCTIONAL_ELEMENTS or name not in DECORATIVE_ELEMENTS:
            # Verificar se não é decorativo conhecido
            is_decorative = any(decorative in name for decorative in DECORATIVE_ELEMENTS)
            if not is_decorative:
                count += 1
    
    return count


def add_decorative_elements(
    hideout_data: Dict,
    elements: List[Dict],
    coordinates: List[Tuple[int, int]],
    max_decorative_items: int = None
) -> Tuple[Dict, int]:
    """
    Adiciona elementos decorativos ao hideout.
    
    Args:
        hideout_data: Dados do hideout
        elements: Lista de dicionários com informações dos elementos
        coordinates: Lista de tuplas (x, y) com coordenadas
        max_decorative_items: Número máximo de elementos decorativos a adicionar (None = sem limite)
    
    Returns:
        Tupla (dicionário do hideout atualizado, número de elementos adicionados)
    """
    if "doodads" not in hideout_data:
        hideout_data["doodads"] = {}
    
    # Limitar número de elementos se necessário
    if max_decorative_items is not None and len(elements) > max_decorative_items:
        # Amostrar elementos uniformemente
        import random
        indices = sorted(random.sample(range(len(elements)), max_decorative_items))
        elements = [elements[i] for i in indices]
        coordinates = [coordinates[i] for i in indices]
    
    # Contadores para nomes únicos
    name_counters = {}
    added_count = 0
    
    # Adicionar cada elemento
    for element, (x, y) in zip(elements, coordinates):
        element_name = element["name"]
        
        # Criar nome único
        if element_name not in name_counters:
            name_counters[element_name] = 0
        
        name_counters[element_name] += 1
        unique_name = f"{element_name} {name_counters[element_name]}"
        
        # Adicionar ao hideout
        hideout_data["doodads"][unique_name] = {
            "hash": element["hash"],
            "x": x,
            "y": y,
            "r": element["r"],
            "fv": element["fv"]
        }
        added_count += 1
    
    return hideout_data, added_count


def save_hideout(hideout_data: Dict, output_path: str) -> None:
    """
    Salva o hideout em um arquivo JSON.
    
    Args:
        hideout_data: Dados do hideout
        output_path: Caminho para salvar o arquivo
    """
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(hideout_data, f, indent=2, ensure_ascii=False)


def get_waypoint_coordinates(hideout_data: Dict) -> Optional[Tuple[int, int]]:
    """
    Extrai as coordenadas do waypoint do hideout.
    
    Args:
        hideout_data: Dados do hideout
    
    Returns:
        Tupla (x, y) com coordenadas do waypoint, ou None se não encontrado
    """
    if "doodads" not in hideout_data:
        return None
    
    # Procurar por waypoint (pode ter nomes diferentes)
    waypoint_names = ["Waypoint", "傳送點", "waypoint"]
    
    for name, data in hideout_data["doodads"].items():
        if name in waypoint_names:
            return (data["x"], data["y"])
    
    return None


def get_template_decorative_elements(template_path: str) -> Optional[List[Dict]]:
    """
    Extrai os últimos 2 elementos decorativos do template para usar como materiais.
    
    Args:
        template_path: Caminho para o template
    
    Returns:
        Lista com 2 dicionários contendo informações dos elementos, ou None se não encontrados
    """
    if not template_path:
        return None
    
    try:
        template_data = load_hideout_template(template_path)
    except:
        return None
    
    if "doodads" not in template_data:
        return None
    
    # Filtrar apenas elementos decorativos (não funcionais)
    decorative_items = []
    for name, data in template_data["doodads"].items():
        # Ignorar elementos funcionais conhecidos
        if name not in FUNCTIONAL_ELEMENTS:
            # Verificar se não é um elemento funcional não listado (NPCs, etc)
            is_functional = False
            for func_name in FUNCTIONAL_ELEMENTS:
                if func_name.lower() in name.lower():
                    is_functional = True
                    break
            
            if not is_functional:
                decorative_items.append({
                    "name": name,
                    "hash": data["hash"],
                    "fv": data.get("fv", 0)
                })
    
    # Retornar os últimos 2 elementos decorativos
    if len(decorative_items) >= 2:
        return decorative_items[-2:]
    elif len(decorative_items) == 1:
        # Se só tem 1, duplicar para ter 2
        return [decorative_items[0], decorative_items[0]]
    
    return None


def get_template_decorative_elements(template_path: str) -> Optional[List[Dict]]:
    """
    Extrai os 2 últimos materiais decorativos do template para usar como elementos.
    
    Args:
        template_path: Caminho para o template
    
    Returns:
        Lista com 2 dicionários contendo informações dos materiais, ou None se não encontrados
    """
    if not template_path:
        return None
    
    try:
        hideout_data = load_hideout_template(template_path)
    except:
        return None
    
    if "doodads" not in hideout_data:
        return None
    
    # Filtrar apenas elementos decorativos (não funcionais)
    decorative_items = []
    for name, data in hideout_data["doodads"].items():
        # Ignorar elementos funcionais conhecidos
        if name in FUNCTIONAL_ELEMENTS:
            continue
        # Verificar se não é um elemento funcional não listado (NPCs, etc)
        is_functional = False
        for func_name in FUNCTIONAL_ELEMENTS:
            if func_name.lower() in name.lower():
                is_functional = True
                break
        
        if not is_functional:
            decorative_items.append({
                "name": name,
                "hash": data["hash"],
                "fv": data.get("fv", 0)
            })
    
    # Pegar os 2 últimos
    if len(decorative_items) >= 2:
        return decorative_items[-2:]
    elif len(decorative_items) == 1:
        # Se só tem 1, usar ele para ambos (denso e esparso)
        return [decorative_items[0], decorative_items[0]]
    
    return None


def generate_hideout(
    template_path: str,
    elements: List[Dict],
    coordinates: List[Tuple[int, int]],
    output_path: str
) -> Tuple[int, int]:
    """
    Gera um arquivo hideout completo a partir de um template e elementos decorativos.
    
    Args:
        template_path: Caminho para o template base
        elements: Lista de elementos decorativos
        coordinates: Lista de coordenadas
        output_path: Caminho para salvar o arquivo final
    
    Returns:
        Tupla (número de elementos funcionais, número de elementos decorativos adicionados)
    """
    # Criar base preservando elementos funcionais
    hideout_data = create_base_hideout(template_path)
    
    # Contar elementos funcionais
    functional_count = count_functional_elements(hideout_data)
    
    # Calcular quantos elementos decorativos podem ser adicionados
    max_decorative = MAX_HIDEOUT_ITEMS - functional_count
    
    # Adicionar elementos decorativos (limitando se necessário)
    hideout_data, added_count = add_decorative_elements(
        hideout_data, 
        elements, 
        coordinates,
        max_decorative_items=max_decorative if max_decorative > 0 else None
    )
    
    # Salvar arquivo
    save_hideout(hideout_data, output_path)
    
    return functional_count, added_count

