#!/bin/bash
# library/tools/autosave.sh [SECONDS=300]   run in the background while a video is being made: copies everything, half-finished files too, to the GitHub branch "autosave"
# main is not touched. To get it back: git fetch origin autosave && git checkout FETCH_HEAD -- videos library
cd "$(dirname "$0")/../.." || exit 1
export GIT_INDEX_FILE=$(mktemp -u)
save(){ cp "$(git rev-parse --git-dir)/index" "$GIT_INDEX_FILE"; git add -A; git add -f videos/*/audio/tight/*.mp3 2>/dev/null; t=$(git write-tree) || return; [ "$t" = "$last" ] && return
 c=$(git commit-tree "$t" -p HEAD -m "autosave $(date '+%d %b %H:%M')") && git push -q -f origin "$c:refs/heads/autosave" && last=$t && echo "saved $(date +%H:%M)"; }
if [ "$1" = once ]; then save; exit; fi
while true; do save; sleep "${1:-300}"; done
