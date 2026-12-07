import json
import hashlib
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BATCH = 'glossary_batch_laravel_vue_full_stack_developer'
inputs = ['glossary_bundles_draft.json', 'extracted_concepts.json']
draft, extracted = [json.loads((ROOT / name).read_text()) for name in inputs]
concepts = extracted['concepts']
by_id = {c['concept_id']: c for c in concepts}
bundles = {b['context']['concept_id']: b for b in draft['bundles']}
tiles = defaultdict(list)
for c in concepts:
    tiles[(c['path_id'], c['toc_location']['tile_id'])].append(c)
for cs in tiles.values():
    cs.sort(key=lambda c: c['toc_sequence_position'])

# Whole-batch semantic review: singleton tiles cannot cluster. These decisions
# account for every multi-concept tile; skips are not rows in the output schema.
skips = {
 '01.02.02': 'Branch selection and callback lexical scope are separate foundations.',
 '01.02.04': 'Array access and comparison predicates are different operations.',
 '01.02.06': 'Collection transformations, asynchronous sequencing and module linkage have distinct boundaries.',
 '01.03.06': 'Object collaboration and collection iteration are independently taught operations.',
 '02.01.08': 'Exception propagation, interface contracts and name resolution are separate mechanisms.',
 '02.02.01': 'Development tooling, lifecycle cleanup and reactivity do not form one operation.',
 '02.02.05': 'Persistence operations and route dispatch should retain their distinct backend boundaries.',
 '03.01.01': 'Derived state, reuse of stateful behavior and template binding are separate responsibilities.',
 '03.01.02': 'Attribute conversion, querying and baseline seeding have separate outcomes.',
 '03.01.03': 'Validation, response contracts and middleware boundaries should remain separate.',
 '03.02.01': 'Cache preparation and queue operation are distinct deployment responsibilities; cache bundle absent from draft.',
 '03.02.02': 'Write atomicity and route-model resolution are different boundaries.',
 '03.02.03': 'Development proxy and production build must not blur development versus deployment.',
 '03.03.01': 'Reactive watchers and explicit DOM events differ in what triggers their work.',
 '04.01.02': 'Async screen states, child events and input binding have independently important responsibilities.',
 '04.01.03': 'Host history fallback and resource parameter interpretation operate at different boundaries.',
 '04.02.01': 'Evolution, filtering/sorting and pagination are distinct contracts; first two bundles absent from draft.',
 '04.02.02': 'Eager loading and many-to-many modelling should not obscure loading versus relationship cardinality.',
 '04.02.03': 'Feature testing and controller injection are different tasks.',
 '04.03.01': 'Interaction testing and server field feedback are not variants of the same operation.',
 '05.01.01': 'CORS, permission gates and session fixation defense protect distinct security boundaries.',
 '05.01.02': 'Store actions and navigation guards must keep state mutation separate from client access decisions.',
 '05.02.01': 'Screen synchronization and server failure contracts have separate responsibilities.',
 '05.02.02': 'Backend feature tests, deployed smoke checks and frontend recovery are different checks and runtime tasks.',
}
selections = [
 ('01.02.05', ['web.css_rule_styling', 'web.semantic_application_forms'], 'Styling a semantic application form',
  'These are adjacent parts of authoring a supplied form: class-based styling and labelled native controls. HTML markup is available before the tile. Keep styling rules separate from form semantics, label association and submission behavior; neither replaces the other.'),
 ('01.03.03', ['php.application_conditionals', 'php.typed_functions'], 'Branching within a typed PHP helper',
  'Branch selection and a typed input/return contract belong together when explaining an application helper. PHP values, types and operators are available at tile start; neither concept requires the other as a prerequisite. Preserve the distinction between choosing an execution branch and enforcing the function contract, with separate sub-concepts in TOC order.'),
 ('03.03.02', ['vue.conditional_rendering', 'vue.keyed_list_rendering'], 'Conditional and keyed template rendering',
  'These adjacent concepts are two template-rendering operations: choosing visible branches and rendering records with stable identity. Their prerequisites are already available at tile start. Keep branch visibility, the v-if/v-show distinction and list identity explicit as separate sub-concepts; component props remain outside this cluster.'),
 ('03.03.05', ['eloquent.parameterized_queries', 'eloquent.query_scopes'], 'Safe reusable query constraints',
  'Both describe constructing query constraints: separating values from SQL structure and encapsulating reusable constraints in a local scope. Filtered queries, PHP methods and namespaces are available before the tile, so neither needs the other taught first. Scope reuse is not a substitute for safe value binding or trusted column selection. Relationship modelling stays separate.'),
 ('03.03.06', ['laravel.resource_controllers', 'laravel.validated_input'], 'Validated resource writes',
  'These adjacent concepts form a resource-write explanation: the controller action performs the operation and validated input supplies only accepted, present attributes for persistence. Routing, Eloquent CRUD, Form Request validation and PHP data handling are already available at tile start. Preserve action responsibilities versus input selection, including omitted versus null fields; public resource serialization remains separate.'),
 ('04.02.04', ['laravel.session_login', 'sanctum.csrf_initialization'], 'Cookie-based SPA login boundaries',
  'Session establishment and CSRF initialization are parts of the same cookie-based SPA login workflow, with all prerequisites available before this tile. Keep the instructional TOC order, but explicitly preserve the runtime order: initialize CSRF protection before posting login credentials. CSRF initialization is not authentication, and accepted credentials establish the session. Personal access tokens remain a separate concept rather than an interchangeable login step.'),
 ('04.03.06', ['sanctum.credentialed_fetch', 'sanctum.protected_api_routes'], 'Authenticated SPA request boundary',
  'These adjacent concepts describe the two ends of one authenticated API request: the SPA sends session credentials and applicable CSRF headers, while the route enforces auth:sanctum. Session login, CSRF initialization, fetch, routes and middleware are known at tile start. Keep client request construction distinct from server enforcement; sending credentials alone does not make an endpoint protected. Pinia state remains outside the cluster.'),
]

clusters = []
covered_multi = set(skips)
used = set()
for suffix, ids, title, reasoning in selections:
    assert suffix not in covered_multi
    covered_multi.add(suffix)
    cs = [by_id[cid] for cid in ids]
    path = cs[0]['path_id']
    tile = 'laravel_vue.tile.' + suffix
    tile_cs = tiles[(path, tile)]
    start = tile_cs[0]
    available = set(start['allowed_knowledge_ids'])
    indices = [tile_cs.index(c) for c in cs]
    assert indices == list(range(indices[0], indices[0] + len(indices)))
    assert [c['toc_sequence_position'] for c in cs] == sorted(c['toc_sequence_position'] for c in cs)
    for c in cs:
        cid = c['concept_id']
        assert cid not in used and cid in bundles
        used.add(cid)
        assert c['path_id'] == path and c['toc_location']['tile_id'] == tile
        # Check transitive extraction knowledge and the reconciled bundle's
        # prerequisites, not just the direct edges of the selected pair.
        assert set(c['direct_prerequisite_ids']) <= available
        pending = list(c['direct_prerequisite_ids'])
        seen = set()
        while pending:
            prerequisite = pending.pop()
            if prerequisite in seen:
                continue
            seen.add(prerequisite)
            assert prerequisite in available, (cid, prerequisite)
            if prerequisite in by_id:
                pending.extend(by_id[prerequisite]['direct_prerequisite_ids'])
        context = bundles[cid]['context']
        assert set(context['prerequisites']) <= available, cid
        assert context['path_id'] == path and context['toc_location']['tile_id'] == tile
    clusters.append(dict(cluster_id='cluster_' + path + '_' + suffix.replace('.', '_'),
                         path_id=path, tile_id=tile, title=title,
                         concept_ids=ids, reasoning=reasoning))

actual_multi = {t.removeprefix('laravel_vue.tile.') for (_, t), cs in tiles.items() if len(cs) > 1}
assert actual_multi == covered_multi, (actual_multi - covered_multi, covered_multi - actual_multi)
assert len(by_id) == len(concepts)
assert len({c['cluster_id'] for c in clusters}) == len(clusters)
# Self-check: no cross-tile groups, gaps, duplicates, missing draft bundles,
# unavailable prerequisites, merged curriculum, UI prescriptions or fabricated
# facts/URLs. Seven semantic choices retain explicitly stated boundaries.
meta = extracted['metadata']
artifact = {
 'metadata': {
  'artifact_type': 'clusters', 'artifact_version': '1.0.0', 'schema_version': '1.0.0',
  'batch_id': BATCH, 'run_id': meta['run_id'], 'prompt_version': '12_cluster_pass@v1',
  'model': 'none', 'generated_at': datetime.now(timezone.utc).isoformat(),
  'source_snapshot_id': meta['source_snapshot_id'],
  'parent_artifact_hashes': {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in inputs},
 },
 'batch_id': BATCH,
 'clusters': clusters,
}
(ROOT / 'clusters.json').write_text(json.dumps(artifact, indent=2, ensure_ascii=False) + '\n')
print(f'Checked {len(concepts)} concepts, {len(tiles)} tiles, {len(actual_multi)} multi-concept tiles; wrote {len(clusters)} clusters covering {len(used)} concepts.')
print('Missing draft bundles (not clustered):', ', '.join(sorted(set(by_id) - set(bundles))))
