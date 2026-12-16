import json

import pytest

from pipeline_toolkit.catalog.graph import validate_graph
from test_catalog_planner import catalog


def test_graph_matches_catalog(tmp_path):
    path = tmp_path / 'graph.json'
    path.write_text(json.dumps({'version': 1, 'modules': {'audio': [], 'catalog': [], 'spring-api': ['catalog']}}))
    validate_graph(catalog(), str(path))


@pytest.mark.parametrize('graph', [
    {'version': True, 'modules': {}},
    {'version': 1, 'modules': []},
    {'version': 1, 'modules': {'audio': [], 'catalog': [], 'spring-api': []}},
    {'version': 1, 'modules': {'audio': ['catalog'], 'catalog': [], 'spring-api': ['catalog']}},
    {'version': 1, 'modules': {'catalog': []}},
    {'version': 1, 'modules': {'catalog': ['unknown']}},
    {'version': 1, 'modules': {'catalog': 'audio'}},
    {'version': 1, 'modules': {'catalog': [None]}},
    {'version': 1, 'modules': {'catalog': ['catalog', 'catalog']}},
])
def test_graph_rejects_invalid_or_drifted_input(tmp_path, graph):
    path = tmp_path / 'graph.json'
    path.write_text(json.dumps(graph))
    with pytest.raises(ValueError):
        validate_graph(catalog(), str(path))


def test_graph_rejects_malformed_json(tmp_path):
    path = tmp_path / 'graph.json'
    path.write_text('{')
    with pytest.raises(ValueError):
        validate_graph(catalog(), str(path))


@pytest.mark.parametrize('prefix,entries', [
    ('"version": 99, "version": 1', '"audio": [], "catalog": [], "spring-api": ["catalog"]'),
    ('"version": 1', '"audio": [], "catalog": [], "spring-api": [], "spring-api": ["catalog"]'),
])
def test_graph_rejects_duplicate_keys_even_if_last_value_matches(tmp_path, prefix, entries):
    path = tmp_path / 'graph.json'
    path.write_text('{' + prefix + ', "modules": {' + entries + '}}')
    with pytest.raises(ValueError):
        validate_graph(catalog(), str(path))
