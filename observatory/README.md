# Observatory

A read-only browser board for ordinary swarms and flux, based on public GitHub data. Open [index.html](index.html) locally, or from a clone run:

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory observatory
```

Then open http://127.0.0.1:8765/. No authentication or external libraries are required. GitHub Pages is not enabled. Refresh defaults to five minutes to respect anonymous API limits. Auto selects the flux outcome branch when published, otherwise the most recently updated open PR; select the actual branch manually if needed. Current flux state is read from master, research from the chosen branch. Session counts are never inferred from lease files. Charts use only observations in the current browser visit. Unknown or unreadable data is not a zero.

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
