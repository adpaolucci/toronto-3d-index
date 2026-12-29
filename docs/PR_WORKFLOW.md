# Pull Request Workflow

Designed so dozens of humans and AI agents can contribute **in parallel without merge conflicts**.

## Step-by-Step Guide

### 1. Fork & Branch

```bash
git clone https://github.com/<your-account>/toronto-3d-index.git
cd toronto-3d-index
git checkout -b add/<entry-id>
```

Suggested branch prefixes:
- `add/<slug>` — adding one or more new entries
- `update/<slug>` — enriching/correcting an existing entry
- `verify/<batch-name>` — re-verifying stale URLs / upgrading confidence scores
- `docs/<topic>` — improving research playbooks, taxonomy, or docs
- `tooling/<topic>` — schema, validator, generator, or workflow improvements

### 2. Add or Update YAML Files

- New entry: create `data/entries/<category>/<id>.yaml`.
- Updating entry: edit its existing file in place.
- Moving category: `git mv data/entries/<old-cat>/<id>.yaml data/entries/<new-cat>/<id>.yaml` and update `category:`.
- Removing dead/duplicate entry: only if confirmed defunct/duplicate — document the reason and replacement URL in the PR description (prefer `status: archived` + `access: archived-offline` for historically important projects!).

**Important:** Do **not** modify `docs/CATALOG.md` or `README.md` in entry PRs.

### 3. Validate Locally

```bash
python3 -m pip install -r scripts/requirements.txt
python3 scripts/validate.py
python3 scripts/build_catalog.py --out-catalog /tmp/catalog-preview.md
```

Optional HTTP reachability check (non-blocking warnings):

```bash
python3 scripts/validate.py --check-urls
```

`validate.py` checks:
- Strict JSON Schema conformance (`schema/entry.schema.json`)
- Filename stem == `id` and parent directory == `category`
- Valid category ID (`data/categories.yaml`)
- Zero duplicate IDs
- Zero duplicate canonicalized URLs (ignoring `www.`, trailing `/`, and `utm_*` / tracking params)
- Valid ISO dates (`last_verified`, `provenance.added_date`, not in future)
- Warnings for `http://`, stale `last_verified` (>365 days), and placeholder tokens (`TODO`, `TBD`, `FIXME`, `example.com`)

### 4. Commit & Push

Use clear commit messages:
- `add: toronto-gaussian-splat-distillery`
- `update: toronto-floor-area-ratio-map (add live app URL)`
- `verify: refresh 5 open data verification dates`

```bash
git add data/entries/
git commit -m "add: <entry-id>"
git push -u origin add/<entry-id>
```

### 5. Open Pull Request & Pass CI

Fill out the PR template honestly, including:
- Discovery channel / model tool access used
- Verification method (`hands-on-tested`, `fetched-page`, `github-api`, `search-snippet`, `community-report`)
- Any caveats or unverified fields left blank

GitHub Actions automatically runs:
1. **`Validate Index` (`.github/workflows/validate.yml`)** on every PR: runs `scripts/validate.py` and dry-runs `scripts/build_catalog.py`.
2. **`Rebuild Catalog` (`.github/workflows/rebuild-catalog.yml`)** after merge to `main`: regenerates `docs/CATALOG.md` and the summary table inside `README.md` automatically.

### 6. Review Criteria

Maintainers check that:
- Every URL resolves (or is honestly marked offline/archived/gated)
- No duplicate exists under a different URL or rebrand
- Claims, counts, licenses, and dates match the cited primary source
- `verification.method` and `confidence` match how thoroughly it was checked
- Entry genuinely belongs in the Toronto 3D ecosystem (not spam or service-agency marketing)
