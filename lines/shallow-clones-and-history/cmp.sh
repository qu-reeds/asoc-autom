# compare merge-base of every pair of remote tips (plus HEAD) in shallow vs full clone
SH=$1; FU=$2
refs=$(git -C $SH for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v 'origin$\|HEAD')
same=0; diff=0; none=0
for a in $refs; do for b in $refs; do [ "$a" \< "$b" ] || continue
  ta=$(git -C $SH rev-parse $a); tb=$(git -C $SH rev-parse $b)
  git -C $FU cat-file -e $ta 2>/dev/null && git -C $FU cat-file -e $tb 2>/dev/null || continue
  ms=$(git -C $SH merge-base $ta $tb 2>/dev/null); mf=$(git -C $FU merge-base $ta $tb)
  if [ -z "$ms" ]; then none=$((none+1)); echo "NONE  $a $b (full: ${mf:0:7})"
  elif [ "$ms" = "$mf" ]; then same=$((same+1))
  else diff=$((diff+1)); d=$(git -C $FU rev-list --count $ms..$mf); echo "WRONG $a $b shallow ${ms:0:7} full ${mf:0:7} ($d commits stale)"; fi
done; done
echo "same=$same wrong=$diff none=$none"
