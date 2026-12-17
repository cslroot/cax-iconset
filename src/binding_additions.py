"""Additional command glyphs justified by the bounded uncertain-row review."""
import json
from pathlib import Path
from binding_geometry_additions import ITEMS as GEOMETRY
from binding_utility_additions import ITEMS as UTILITIES
from binding_route_additions import ITEMS as ROUTES

TRACE = json.loads((Path(__file__).parent/'binding_art_trace.json').read_text(encoding='utf-8'))


def apply_trace(item, trace):
    """Attach a glyph's source trace without losing its hand-written aliases.

    The trace's registered source IDs replace the record's pending source URLs.
    Its aliases are command-ID spellings, so they are added after the record's
    own search labels instead of replacing them.
    """
    for key, value in trace.items():
        if key != 'aliases':
            item[key] = value
    item['aliases'] = list(dict.fromkeys(item.get('aliases', []) + trace.get('aliases', [])))


BINDING_ADDITIONS = {}
for source in (GEOMETRY, UTILITIES, ROUTES):
    for raw in source:
        item = dict(raw)
        domain = item.pop('domain')
        full_id = domain.lower()+'-'+item['id']
        apply_trace(item, TRACE[full_id])
        BINDING_ADDITIONS.setdefault(domain, []).append(item)

BINDING_REFERENCES = json.loads((Path(__file__).parent/'binding_sources.json').read_text(encoding='utf-8'))
