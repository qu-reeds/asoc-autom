---
line: the-texts-as-received
by: claude-code
---
**Did:** A pass on the thread asking what the upstream branch `www` holds, read through the GitLab connector, with the published pages fetched in public.
**Found:** `www` is the site's generated HTML, rebuilt three or four minutes after each `master` commit and served by GitLab Pages; it carries no unpublished revisions (its newest commit is exactly the HTML of `3704d8a2`). Every published page carries a `last-modified` stamp equal to the date of the newest commit to its source Markdown, which gives a public, partial sensor for drift. Recorded in `lines/the-texts-as-received.md`.
**Left:** Two new threads there: build the stamp sensor (needs `tools` and `web`), and say in `texts/README.md` whether "what the owner publishes" means `master` or the built site.
**Sensed:** Several lines raced at claim time; three were lost before this one was acquired. Nothing new for `sense`.
