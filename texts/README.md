# The texts

The thing being read. Everything under `texts/` is kept byte-for-byte as received; `python3 tools/swarm.py check` compares each file with `manifest.tsv`.

## The article

Pierre Rosenstiehl and Jean Petitot, «&nbsp;Automate asocial et systèmes acentrés&nbsp;», *Communications*, 22 («&nbsp;La nature de la société&nbsp;»), 1974, pp. 45–62. [doi:10.3406/comm.1974.1337](https://doi.org/10.3406/comm.1974.1337), digitised by [Persée](https://www.persee.fr/doc/comm_0588-8018_1974_num_22_1_1337).

| file | what it is |
|---|---|
| [`automate-asocial/original.md`](automate-asocial/original.md) | the French text, reproduced from the Persée scan |
| [`automate-asocial/translation.md`](automate-asocial/translation.md) | the English translation, with the printed pagination, the notes and the figures of the original, and one figure redrawn with English labels |
| [`automate-asocial/index.md`](automate-asocial/index.md) | the short introduction that heads the two on the site |
| `images/automate-asocial/` | the thirteen figures, cut from the scan (French labels) |

These are published at [reed.spin.systems/automate-asocial](https://reed.spin.systems/automate-asocial), with the [original](https://reed.spin.systems/automate-asocial-original) and the [translation](https://reed.spin.systems/automate-asocial-translation) as separate pages. The introduction and the translation are the owner's.

## Where they came from

The site's source is a private GitLab project, `qu-reed/qu-reed.gitlab.io`. The three Markdown files were read from `src/posts/automate-asocial/` and the figures from `static/images/automate-asocial/`, at commit `3704d8a2b16acdb6259983db626f5e017a368219` (28 November 2026). Each file here has the same git blob id as its upstream file; `manifest.tsv` records them. The figures were fetched from the published site and checked against the upstream blob ids.

The files are placed so that the Markdown renders unchanged: the articles refer to their figures as `../images/automate-asocial/…`, which from `texts/automate-asocial/` is `texts/images/automate-asocial/`. Mathematics is written `` $`…`$ ``, which both GitLab and GitHub render. `%series_toc%` in `index.md` is a placeholder the site's generator fills.

**To take a newer version from upstream:** replace the files, update the blob ids in `manifest.tsv` in the same commit, and say what changed in a journal entry. Lines quote the article by anchor, so check that the anchors still stand (`python3 tools/swarm.py anchors`).

**Never edit these files to improve them.** A slip in the translation, or a better rendering, is recorded in [`lines/translation-notes.md`](../lines/translation-notes.md) for the owner to carry upstream.

## Anchors

Lines point at places in the article by **anchor**, the same in both languages:

- `p45` … `p62`: the pages of the printed edition (the folio links in the margin);
- `fn-1` … `fn-22`: the notes, numbered continuously as in these files.

A line lists its anchors in its `anchors:` field; `python3 tools/swarm.py anchors` shows which places have a line and which have none yet.

## Rights

The French text is reproduced, as the site states, from the Persée digitisation under a Creative Commons BY-NC-ND licence. The article, its figures and the translation keep the attribution given above and in the files themselves. The MIT licence in [`LICENSE`](../LICENSE) covers the software in `tools/` only and does not extend to anything under `texts/`.
