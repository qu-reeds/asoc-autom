#!/bin/sh
# Replay every merge on master with and without merge=union on lines/ and sources/.
# Run inside a full-history (not shallow) clone. It refuses if .git/info/attributes exists;
# otherwise it writes that file for each replay and removes it.
# Prints each merge whose two parents would conflict on a line or source under git's default
# text merge, and whether the recorded tree equals the union result.
M=${1:-origin/master}
A=$(git rev-parse --git-path info/attributes)
[ -e "$A" ] && { echo "refusing: $A exists" >&2; exit 2; }
[ "$(git rev-parse --is-shallow-repository)" = false ] || { echo "refusing: shallow clone" >&2; exit 2; }
for m in $(git rev-list --merges "$M"); do
  printf 'lines/*.md merge=text\nsources/*.md merge=text\n' > "$A"
  c=$(git merge-tree --write-tree --name-only "$m^1" "$m^2" 2>/dev/null | sed -n '2,/^$/p' | grep -E '^(lines|sources)/.*\.md$' | tr '\n' ' ')
  rm -f "$A"
  [ -n "$c" ] || continue
  u=$(git merge-tree --write-tree "$m^1" "$m^2" 2>/dev/null | head -1)
  [ "$u" = "$(git rev-parse "$m^{tree}")" ] && r=union || r=other
  echo "$(git log -1 --format=%h "$m") recorded=$r :: $c"
done
