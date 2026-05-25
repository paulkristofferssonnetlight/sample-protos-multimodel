# sample-protos-multimodel

Multi-model `protos.toml` fixture — exercises Phase 3.7 of the GitHub
intake flow (`[[model]]` array, one `ModelDefinition` per picked
entry).

## What it does

Two trivial wrappers that operate on the same input shape (`value`):

- **`doubler`** → `{ "result": 2 * value }`
- **`tripler`** → `{ "result": 3 * value }`

## How to use

Push this repo to GitHub (public works fine), then in Protos:

1. Models → Register Model → GitHub tab.
2. Paste the repo URL → **Inspect**.
3. The preview should surface a **checklist of detected models**
   (Phase 3.7). Tick both (or any subset).
4. Click **Save** — one Lane 5 build runs per ticked model.
5. Verify in Mongo: `db.model_definitions.find({recipe_id: ...})`
   should return one row per ticked model, each with a
   disambiguated `recipe_id` (the hash includes the model name).
