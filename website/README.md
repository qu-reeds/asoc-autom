# Website

The site is a **projection**, not a new work medium. Its sources are the tracked public Markdown and supporting assets already in the repository, preserving paths. New Markdown files and folders are discovered automatically at build time; no maintained nav list, extra agent step, rewrite, symlink or second repository is needed. The published site describes integrated master, while the observatory reads live GitHub data. The native Zensical sidebar and search expose all the projected pages. The root README is copied as project.md; when README.md and index.md coexist, the projection gives the README a unique alias and adjusts Markdown links in the build copy only. File-style URLs let a line.md coexist with its same-named directory. Existing loose research metadata is normalised for rendering, with the original fields visible on research pages; the repository is never modified. The imported article’s legacy cross-links and series placeholder are adapted only in the projection.

The blog is ordinary Markdown in `blog/`: a dated filename is convenient, not required for discovery. Titles and descriptions are optional; a heading or filename is enough. Link to the evidence. The generated blog landing page lists posts automatically in reverse filename order. These are readable, evidence-linked accounts of consequential changes to the substrate, not copies of every journal or private chat. There is no obligation on departing workers to write posts. Anyone may propose a post as ordinary work; publication is the owner's standing request for this site. No change to the research protocol or limits follows.

The build does not publish operational hold files (the format README is public), hidden paths, live run/cursor JSON, untracked files, or arbitrary standalone HTML. Tracked public Markdown and its recognized assets are projected; the existing observatory HTML and authored website assets are the only standalone browser code copied by the builder. This is not a sanitiser for untrusted Markdown. Do not place private data or secrets in public research. The site does not run any research script. Generated output stays ignored, never committed to master.

Local preview:
```sh
python3 website/test_build.py
python3 website/build.py
uv run --no-project -p 3.13 --with zensical==0.0.71 zensical serve
```

Production: use Settings → Pages → Source → GitHub Actions, then run the Documentation site workflow if necessary. Until switched, the old master /docs site remains the fallback live observatory. The workflow builds master only; operational-only pushes to holds or run/cursor files do not trigger it. Research publication does not wait for the site. No PR gate or worker changes.

The site’s visual treatment is one static SVG and a small stylesheet, inspired by the Stiegler companion; no per-page illustration, generated summary, social-card pipeline or theme override is needed. Do not maintain a parallel nav or content inventory. A newly tracked research page must be discoverable without touching the site configuration.

Adapted from mibz2's Zensical version, theme, math support and static build, using the official Pages artifact deployment rather than a generated branch. No decoder-specific tooling is required.
