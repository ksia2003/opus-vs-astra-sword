#!/bin/bash
# (gen8/patch.sh; tried on 12-29 with the game standing in a battle: the next turn ran the new code.) Sync refuses while a game runs, this does not.
# patch.sh a|b|ab FILE... : puts single program files into lanes whose game is running. The helper sees the new time stamp and starts again by itself before the next turn.
set -e
cd /home/player/sword/gen8
lanes=$1; shift
for k in $(echo $lanes | grep -o .); do
  tar -cf - "$@" | pc-run bash -c "set -e; mkdir -p /mnt/d/swsh/lane-$k/.patch; cd /mnt/d/swsh/lane-$k/.patch; tar --no-same-owner --no-same-permissions -m -xf -; for f in $*; do mv -f \$f ../\$f; done"
  for f in "$@"; do a=$(sha256sum < $f | cut -c1-16); b=$(pc-run sha256sum /mnt/d/swsh/lane-$k/$f </dev/null | cut -c1-16); echo "lane $k $f $([ "$a" = "$b" ] && echo ok || echo DIFFERENT)"; done
done
