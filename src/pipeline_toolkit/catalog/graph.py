"""Consumer-extracted, tool-independent module graph validation."""
import json
from pathlib import Path

from .planner import ModuleCatalog


def _unique_object(pairs: list) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate module graph JSON key")
        result[key] = value
    return result


def validate_graph(catalog: ModuleCatalog, path: str) -> None:
    try:
        graph = json.loads(Path(path).read_text(), object_pairs_hook=_unique_object)
    except (OSError, ValueError) as error:
        raise ValueError("cannot read module graph JSON") from error
    if not isinstance(graph, dict) or type(graph.get("version")) is not int or graph["version"] != 1:
        raise ValueError("module graph version must be 1")
    modules = graph.get("modules")
    if not isinstance(modules, dict):
        raise ValueError("module graph modules must map ids to dependency arrays")
    for key, dependencies in modules.items():
        if not key.strip() or not isinstance(dependencies, list) or any(not isinstance(x, str) or not x.strip() for x in dependencies):
            raise ValueError("invalid module graph entry")
        if len(set(dependencies)) != len(dependencies) or any(x not in modules for x in dependencies):
            raise ValueError("duplicate or unknown module graph dependency")
    expected = {module.id: set(module.depends_on) for module in catalog.modules}
    if expected != {key: set(value) for key, value in modules.items()}:
        raise ValueError("module catalog differs from extracted graph")
