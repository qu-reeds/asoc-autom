# Observatory

The observatory is a static GitHub Pages site: [open the board](https://qu-reeds.github.io/asoc-autom/). Its canonical source is [docs/index.html](../docs/index.html). It uses plain HTML, CSS, SVG and a small amount of vanilla JavaScript to read public GitHub data and refresh the display. No build step, backend, local server, credentials, or external libraries are needed.

One-time repository setup (if Pages is not yet enabled): Settings → Pages → Build and deployment → Deploy from a branch → master → /docs → Save. GitHub then publishes the site from that directory. Future changes to the page on master deploy automatically. The live data comes directly from GitHub, not from the Pages build, so updating a run record does not require a successful site rebuild to see the new state.

Refresh defaults to five minutes to respect anonymous API limits. Auto selects the flux outcome branch when published, otherwise the most recently updated open PR; select the actual branch manually if needed. Current flux state is read from master, research from the chosen branch. Session counts are never inferred from lease files. Charts use only observations in the current browser visit. Unknown or unreadable data is not a zero.

## Ordinary swarm telemetry

A launcher may publish one small per-batch record after launch and after custody sweeps, on its own outcome branch through an ordinarily permitted route. Use `observatory/runs/YYYYMMDDTHHMMSSZ-<random-tag>.json`, UTC, opaque suffix. Example (not observed data):

```json
{
  "mode": "swarm",
  "run": "example",
  "state": "draining",
  "started_at": "2026-11-28T18:30:00Z",
  "updated_at": "2026-11-28T18:35:00Z",
  "outcome_branch": "claude/example",
  "requested": 49,
  "attempts": 49,
  "started": 48,
  "archived": 12,
  "unarchived": 37,
  "blocked": 1,
  "reason": "custody sweep"
}
```

Unarchived includes created-but-not-started; blocked is a subset, not an extra count. Use null when unknown. States: launching, draining, stopped. Keep final records; do not rewrite other batches. Counts must be from actual harness observations. No private session IDs, URLs, transcripts, credentials or guessed costs. If publication is refused, report the limitation via permitted means, never delay safe custody or circumvent permissions. No extra session, trigger, polling or research is authorised.

Flux uses the existing master `flux/run.json`, not another record. For display, prefer `outcome_branch`, `updated_at`, `deadline`, `bounds.max_launches`, `started`, `archived`, `unarchived`, `blocked`, `attempts`, `reason` where known. Do not interrupt an active experiment to change telemetry. These conventions do not amend admission authority or the stop path. The board is an observer only.
