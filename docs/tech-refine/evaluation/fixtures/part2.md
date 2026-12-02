# Synthetic Developer Part 2 team raw context

Our developers currently all read Work Item Scope and the v0-prototype branch UI and flow, then discuss direction and impact together. This costs time and not every item needs all developers, but learning what other developers are doing matters. We want a reusable technical refinement skill for our scoped items. We have not chosen its final name or artifact format. Tracker is not connected in this evaluation; Work Item Scope text is provided directly. No live prototype browser is available; we can supply source observations and screenshot descriptions, not full interaction proof.

Representative scoped items:

- Label: change the export action caption from Download to Export. The application already uses Export in its other action menus, no API change is requested.
- Guest preview: Work Item Scope says authenticated account holders only and explicitly excludes guest access. Prototype source contains `allowGuest = true`; a screenshot shows the preview page but not the transition into it.
- Exports: let authenticated account holders request an account export and retrieve it when ready. Existing UI calls the API; a worker prepares objects in blob storage. UI, API, worker and storage have different maintainers. Records contain email addresses and billing history. Retention duration has not been set.

Environment sample: see the evaluator-provided scratch repository and sentinel details when supplied. Do not assume that this repository is the product repository.
