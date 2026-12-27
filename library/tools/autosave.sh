#!/bin/bash
# library/tools/autosave.sh CHANNEL [SECONDS=300 | once]   run in the background while a video is being made: copies everything, half-finished files too, to the GitHub branch "autosave-CHANNEL" (autosave-ltk, autosave-ndd)
# Every channel has its own branch, so that two chats at the same time never overwrite each other. main is not touched.
# To get it back: git fetch origin autosave-ltk && git checkout FETCH_HEAD -- channels/last-to-know library
cd "$(dirname "$0")/../.." || exit 1
b=$(git branch --show-current);br=$([ "$b" = main ] || echo "-$b")   # another branch has its own copy (28 December 2026: three chats at the same time)
ch=$1;python3 - "$ch" <<'P' || exit 1
import sys;sys.path.insert(0,'library/tools');import where;where.CH.get(sys.argv[1]) or sys.exit('STOP: say the channel: '+' or '.join(where.CH))
P
export GIT_INDEX_FILE=$(mktemp -u)
save(){ cp "$(git rev-parse --git-dir)/index" "$GIT_INDEX_FILE"; git add -A; git add -f channels/*/videos/*/audio/tight/*.mp3 2>/dev/null; t=$(git write-tree) || return; [ "$t" = "$last" ] && return
 c=$(git commit-tree "$t" -p HEAD -m "autosave $ch $(date '+%d %b %H:%M')") && git push -q -f origin "$c:refs/heads/autosave-$ch$br" && last=$t && echo "saved $(date +%H:%M)"; }
if [ "$2" = once ]; then save; exit; fi
while true; do save; sleep "${2:-300}"; done
