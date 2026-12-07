import json
from pathlib import Path

root = Path('batches/glossary_batch_laravel_vue_full_stack_developer')
p = root / 'glossary_pass_a.part.all.json'
data = json.loads(p.read_text())
before = json.loads(p.read_text())
entries = {e['concept_id']: e for e in data['entries']}
depths = {e['concept_id']: e['depth_tier'] for e in json.loads((root / 'depth_classification.json').read_text())['classifications']}

def block(cid, bid):
    return next(b for b in entries[cid]['teaching_blocks'] if b['id'] == bid)

# Consolidate only the recurring Core tb5 walkthroughs identified by the advisory.
checks = '''api.crud_endpoint_contracts|For a change to photo 12, check that the contract selects PUT/PATCH at the identified-resource URL and states the expected success and non-success statuses.
javascript.application_data|For each assignment, check whether it targets the const binding itself or an object property: the binding cannot be reassigned, but the property can change.
php.application_values_and_types|Check each supplied assignment with var_dump($value) to inspect its value and type rather than treating all the record's values as one type.
sanctum.authentication_model_choice|Check whether the supplied client is the first-party SPA under the shared top-level domain or a third-party client before choosing cookie-based sessions or bearer tokens.
web.html_markup_authoring|Check the supplied nested markup by pairing each ordinary opening tag with its closing tag, rather than treating a void element as another paired element.
javascript.application_conditionals|Check the selected branch against the required outcome for inputs matching the first condition, only a later condition, and no condition.
javascript.application_functions|Check which names in the nested callback belong to the enclosing scope and which are the callback's own parameters or locals.
laravel.artisan_development|Check command availability and argument form with list and help before requesting the supplied controller artifact; generation alone does not establish routes or endpoint responses.
php.application_arrays|For a nested lookup, check the outer and inner keys separately against the supplied chained bracket access.
php.application_operators|Check the supplied numeric condition at the boundary and on either side, keeping value comparison distinct from strict type-and-value comparison.
web.css_rule_styling|If the caption styling is missing, check the case-sensitive class/selector match and the link to styles.css, then save and refresh.
javascript.application_arrays|Check both the derived array and the source records: a new map result does not prove that its callback avoided source-object writes.
javascript.async_request_flow|Check the fulfilled and rejected paths separately, following each awaited dependency before the next dependent operation.
javascript.es_modules|Check the module path, exported name and named-versus-default import form before changing the helper implementation.
laravel.production_configuration|Check the selected database connection and its host, port, database and credentials against the supplied production configuration.
php.application_conditionals|When two conditions could both be true, check their order against the required outcome: only the first matching branch is selected.
php.typed_functions|Check the parameter and return contracts separately, recording whether null is permitted and whether the calling file enables strict scalar typing.
laravel.production_logging|Check the selected logging channel and severity threshold against the production requirement, and inspect message content for sensitive information independently of public debug settings.
php.application_classes|When a method reads $this->property, check the state of the instance receiving the call, not the most recently constructed object.
php.foreach_iteration|Check that the accumulator is initialized before the loop rather than reset on each visit, so the supplied values 2 and 3 produce the intended total 5.
vue.single_file_components|If a template binding is unavailable, check whether its declaration is a top-level binding in the supplied script setup section.
web.fetch_json_wrapper|Check that the wrapper returns the awaited parsed response data, not the outgoing serialized body or the Response object itself.
laravel.request_lifecycle|For a failed request, check the last lifecycle stage supported by the supplied evidence rather than assuming the handler was reached.
laravel.schema_migrations|Before rollback, check the latest migration batch rather than assuming that one file's down method describes the command's entire effect.
php.application_exceptions|Check the finally body for a return that could override the earlier try or catch result; running finally does not guarantee that result is preserved.
php.interface_contracts|Check each implementing class's required public methods and compatible signatures before treating it as a substitute for the interface-typed dependency.
vue.lifecycle_cleanup|Check that onUnmounted removes the same listener registered in onMounted, with both hooks registered during synchronous setup.
vue.reactive_state|Check each assignment's target: a ref's .value, a reactive proxy property, a disconnected destructured primitive, or replacement of the reactive object.
vue_router.route_navigation|Check that the destination maps to the intended component through RouterView and that app.use(router) occurs before mount.
web.fetch_response_failures|For a supplied 422, check HTTP-response handling separately from fetch rejection; a received non-success Response is not the same event as a rejected operation.
eloquent.application_crud|Check submitted attributes against $fillable before create or fill, so an unexpected protected field is not made assignable.
laravel.api_routes|Compare the contract's method, public URI and controller action with route:list, including the default /api prefix for routes/api.php.
vite.public_environment|Check the supplied public API address as a client-exposed build value rather than as a place for private credentials.
vue.stateful_composables|Check the state returned by two calls separately rather than assuming that a use-prefixed function gives both consumers one shared state instance.
vue.template_bindings|Check interpolated text, an ordinary dynamic attribute, a null or undefined attribute value, and a boolean disabled attribute as distinct output cases.
eloquent.attribute_casts|Check boolean access for stored 0 and 1 separately from null, which is not cast.
eloquent.filtered_queries|Check membership against every supplied constraint before applying the ordering, rather than retaining record 2 merely because its amount is 90.
laravel.database_seeders|Check that the intended seeder is reached through DatabaseSeeder's call list or the selected command, not merely that its file exists.
laravel.form_request_validation|Check the title rule with a missing title, a nonstring title and a string beyond the supplied character limit.
laravel.json_response_contracts|Compare the constructed response's body and status with the supplied contract as separate requirements.
laravel.middleware_boundaries|Check whether middleware passes the request to the protected handler or returns an earlier response before attributing an outcome to handler work.
laravel.model_factories|Check whether the supplied fixture needs make or create, keeping an in-memory model distinct from a persisted record.
laravel.production_caches|Before choosing a cache command, check which cached material changed and remember that optimize:clear also affects keys in the default cache driver.
laravel.related_write_transactions|Check whether both writes complete inside the transaction callback or a failure leaves it; do not treat one attempted write as proof of a committed pair.
laravel.route_model_binding|Check the parameter names character for character: the {user} segment pairs with the User-typed $user argument.
vite.api_development_connectivity|Compare the forwarded method and URL with route:list rather than treating successful frontend delivery as proof that the API route matches.
vue.bounded_watchers|Check the watch registration and one later source change separately, keeping callback execution distinct from merely registering a watcher.
vue.component_event_handlers|Check that the supplied user action invokes the handler and updates the intended ref, rather than confusing the event with the resulting state.
vue.component_props|Check a later parent update against the child's prop and its local initial copy separately: the initial copy does not track later parent changes.
vue.conditional_rendering|For an initially false flag, check that v-if has not created its branch while v-show keeps its element hidden by display.
vue.keyed_list_rendering|After Harbour and Market reorder, check that Harbour's temporary input remains associated with its stable primitive id, not its former row position.
vue.safe_html_rendering|Check whether supplied content is escaped interpolation, raw v-html content, or a component template before treating it as safe text.
api.field_validation_errors|Check that errors.title is a list of field messages, distinct from the overall validation message.
eloquent.one_to_many_relationships|Check each comment's post_id against the intended post rather than assuming all comments belong to the same parent.
eloquent.parameterized_queries|Check that submitted values occupy bound-value positions, not trusted query structure.
eloquent.query_scopes|Check that the caller composes the active scope's constraint with its additional where before get, rather than treating the scope name as the query result.
laravel.api_resource_serialization|Check the allowed title's path from model to resource array to outer JSON, keeping selected public fields distinct from the response wrapper.
laravel.resource_controllers|Check each registered API action against its intended operation; registering an action does not itself perform store's persistence work.
laravel.validated_input|Check an omitted subtitle separately from an explicitly null subtitle before deciding which validated update fields to apply.
laravel_vue.request_diagnosis|Check the captured method and URL, received status or rejection, and matching log context together before assigning the failure to a boundary.
sanctum.stateful_spa_configuration|Check the origin's host and port, shared-domain requirement and statefulApi middleware setting against the supplied SPA deployment.
vue.async_screen_states|Check pending, fulfilled-empty, fulfilled-populated and failed outcomes separately rather than inferring request state solely from list length.
vue.component_emits|Check that the supplied event crosses the direct child-parent boundary and carries the expected payload rather than assuming it bubbles through component ancestors.
vue.form_input_binding|Compare the serialized form fields with the current v-model state, excluding unrelated component state from that comparison.
vue_router.resource_parameters|For ids 12 and 18, check the value supplied to the watch callback's loading operation rather than relying on a new component instance.
api.backward_compatible_evolution|Compare the response before and after the additive change, checking that earlier public fields and the configured wrapper remain present.
api.filter_sort_contracts|Check the public sort option through Rule::in and its trusted mapping, separately from the submitted filter value bound into where.
eloquent.eager_loading|Check query counts for the books-and-authors access pattern rather than inferring eager loading from the rendered output.
eloquent.many_to_many_relationships|Compare pivot membership before and after attach, detach or sync, keeping association changes distinct from deleting models.
laravel.api_feature_tests|Pair each supplied assertion with its contract requirement rather than treating one passing status assertion as proof of the entire JSON contract.
laravel.session_login|Check accepted and rejected credentials separately through Auth::attempt before treating a request as an authenticated session.
sanctum.personal_access_tokens|Before revocation, check the selected token id and deletion scope: selected-token deletion leaves other tokens, while deleting the whole tokens relationship revokes all.
vue.component_interaction_tests|Check the public interaction test's awaited input and submission before asserting its emitted payload or visible text.
vue.server_validation_feedback|Check the returned field name against its reactive errors entry and nearby messages, with stale errors cleared before the next request.
vue.state_ownership|Check a value's consumers before assigning ownership: the shared confirmed title and an edit form's unconfirmed draft have different scopes.
api.relationship_representation|Compare identifier-only, included loaded collection and omitted unloaded collection output against the supplied relationship contract.
laravel.database_test_isolation|Check each test's isolated fixture setup and stored-result assertions rather than allowing another test's records to supply the case.
laravel.session_logout|Check the server logout, session invalidation and CSRF-token regeneration separately from the visible SPA label change.
pinia.store_state|Check that both consumers read the store property reactively, using storeToRefs for destructured state or getters rather than direct destructuring.
sanctum.credentialed_fetch|Check both session credential inclusion and the CSRF header on the mutation request; Fetch does not automatically copy XSRF-TOKEN into X-XSRF-TOKEN.
sanctum.protected_api_routes|Compare anonymous JSON access with stateful authenticated access to the protected route, keeping authentication distinct from model-specific permission.
vue.mocked_api_state_tests|Check loading before flushPromises and the configured success or failure afterward, resetting mocks between cases.
laravel.credentialed_cors|Compare approved and disallowed origins with the required preflight method and headers, checking that credentialed permission uses the specific approved origin rather than a wildcard.
laravel.permission_gates|Check the named ability for permitted and denied users at its server enforcement boundary rather than inferring permission from a hidden frontend control.
laravel.session_fixation_defense|Check that the session identifier changes after accepted authentication, rather than treating a successful screen transition as evidence of regeneration.
pinia.store_actions|Check that the action assigns shared store state from the awaited confirmed result, not merely from proposed request input.
vue_router.auth_navigation_guards|Check that a signed-out protected destination redirects to login with to.fullPath preserved and that login is excluded from redirecting to itself.
laravel.resource_policies|Check policy discovery or explicit registration separately from the owner/non-owner permission result and its Gate::authorize enforcement.
sanctum.production_cookie_domains|Check the deployed request's stateful-domain classification, session-cookie scope, credentialed CORS and client credentials together; cookie scope alone does not prove the request carries the cookie.
vue.mutation_screen_synchronization|Check successful and failed saves separately: only confirmed success replaces reactive record or list state, while failure records feedback.
laravel.auth_feature_tests|Check that owner, non-owner and anonymous fixtures exercise distinct success, 403 and 401 cases rather than reusing an authenticated setup for all three.
laravel_vue.deployment_smoke_check|Check each smoke step's request, HTTP outcome and required public fields, including direct nested-route or reload evidence rather than relying on unrelated passing observations.
vue.session_failure_recovery|Check the received status before recovery: later 401 or 419 may require login recovery, while 403 selects forbidden feedback rather than repeated login.'''
checks = dict(line.split('|', 1) for line in checks.splitlines())
expected = {cid for cid, e in entries.items() if depths[cid] == 'core' and any(b['id'] == 'tb5' and b['purpose'] == 'walkthrough' for b in e['teaching_blocks'])}
assert set(checks) == expected, (set(checks) - expected, expected - set(checks))
for cid, content in checks.items():
    block(cid, 'tb5')['content'] = content

# Required f6: self-contained distinction, without introducing store setup details.
b = block('vue.computed_derivations', 'tb3')
b['content'] += ' Pinia getters are computed values for store state: a getter represents a value derived from the store\'s inputs, not the mutable source state itself. In the total example, the records and their amounts are source state; the calculated total is the derived value a getter represents.'
b['fact_ids'].append('f6')

# Concrete realizations of existing examples and rules, not new helper behavior.
block('php.typed_functions', 'tb4')['content'] = '''Here is a small helper whose parameter and result are both integers. The declaration and calls below are in the same calling file:

```php
<?php
declare(strict_types=1);
function quantity(int $input): int {
    return $input;
}
quantity(12);
// Try each invalid call separately:
// quantity("12");
// quantity(null);
```

quantity(12) accepts the integer and returns 12; return passes it to the caller and ends the function. With strict scalar typing enabled in this calling file, quantity("12") does not satisfy the int parameter contract even though the string looks numeric. quantity(null) also does not satisfy that contract: int is not nullable, whereas ?int would permit null. Without strict scalar typing in the calling file, scalar values can be coerced by default; the calling file's setting therefore belongs in the review, not just the function declaration. The stated strict-mode exception is int accepted for a float declaration, not a string accepted for this int parameter.'''
block('javascript.application_arrays', 'tb4')['content'] = '''Use this two-record input and callbacks that only read its records:

```javascript
const records = [{ title: "Harbour" }, { title: "Market" }];
function titleOf(record) { return record.title; }
function isHarbour(record) { return record.title === "Harbour"; }
const titles = records.map(titleOf);
const selected = records.filter(isHarbour);
```

records[0] is the Harbour record and records.length is 2. titles is ["Harbour", "Market"]: map collects each titleOf result in a new array. selected is [{ title: "Harbour" }]: filter retains the element for which isHarbour returns true. records remains [{ title: "Harbour" }, { title: "Market" }], because these callbacks do not write into either record. The source array need not be replaced to produce either result. A different map callback that assigns record.title would mutate the received object despite map building a new result array; check the source objects as well as the result array.'''
entries['web.css_rule_styling']['video_need'] = {
    'level': 'LOW',
    'reason': 'Class-selector syntax and external stylesheet attachment are adequately explained in text. Seeing the caption styling after save and refresh offers only a small before/after confirmation of the class and stylesheet connection.',
    'preferred_visual_modes': ['annotated_ui'],
}

# No rows, other blocks or other fields may change.
for old, new in zip(before['entries'], data['entries']):
    cid = old['concept_id']
    assert old['concept_id'] == new['concept_id'] and old['path_id'] == new['path_id']
    assert old['teaching_notes'] == new['teaching_notes']
    assert len(old['teaching_blocks']) == len(new['teaching_blocks'])
    if cid != 'web.css_rule_styling':
        assert old['video_need'] == new['video_need']
    for ob, nb in zip(old['teaching_blocks'], new['teaching_blocks']):
        permitted = (cid in checks and ob['id'] == 'tb5') or (cid in ['php.typed_functions', 'javascript.application_arrays'] and ob['id'] == 'tb4') or (cid == 'vue.computed_derivations' and ob['id'] == 'tb3')
        if not permitted:
            assert ob == nb, (cid, ob['id'])
# Required facts must still all be represented in tags.
briefs = json.loads((root / 'coverage_briefs.part.all.json').read_text())['briefs']
for brief in briefs:
    cid = brief['concept_id']
    taught = {fid for b in entries[cid]['teaching_blocks'] for fid in b['fact_ids']}
    assert {f['id'] for f in brief['evidence']['required_facts']} <= taught, cid
p.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
print('Entries:', len(data['entries']))
print('Teaching blocks:', sum(len(e['teaching_blocks']) for e in data['entries']))
print('Consolidated Core tb5 walkthroughs:', len(checks))
print('Changed entries:', sum(o != n for o, n in zip(before['entries'], data['entries'])))
