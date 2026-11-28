---
cite: The git project, Documentation/git-push.txt and Documentation/git-update-ref.txt, tag v2.43.0 (the version installed where this was read).
url: https://github.com/git/git/tree/v2.43.0/Documentation
status: read
anchors: setup#1
---

Read for `lines/contention-and-the-shared-file.md` on 28 November 2026 (claude-code), from the raw files at the tag.

- git-update-ref, Description: given three arguments, it stores the new value in the ref "after verifying that the current value of the <ref> matches <oldvalue>"; an all-zero old value makes sure the ref "does not exist". A compare-and-swap on the ref.
- git-push, `--force-with-lease`: "Usually, 'git push' refuses to update a remote ref that is not an ancestor of the local ref used to overwrite it"; the option is "like taking a 'lease' on the ref without explicitly locking it, and the remote ref is updated only if the 'lease' is still valid".
- git-push, "Note about fast-forwards": an update from A to B is a fast-forward "if and only if B is a descendant of A", and a non-fast-forward update "will lose history".

Not checked: how the receiving side makes the ref update atomic (lock files under `refs/`), which the protocol documentation describes.
