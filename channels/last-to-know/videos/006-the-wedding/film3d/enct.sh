# tall shots into small clips: bash enct.sh SECONDS (only the pictures in need.json are drawn)
W="$HOME/mnt/Channel Studio 3D/wedding"; T0=$(date +%s); mkdir -p "$W/clip_tall"; cd "$W/tall" || exit
python3 -c "
import json,sys
for k,(a,b) in json.load(open(sys.argv[1])).items(): print('%02d'%int(k),a,b-a)" "$W/code/need.json" | while read -r i s n; do
 c=$(ls | grep -c "^s${i}_"); o="$W/clip_tall/s$i.mp4"
 [ "$c" -ge "$n" ] && [ ! -e "$o" ] || continue
 [ $(( $(date +%s) - T0 )) -gt "$1" ] && break
 ffmpeg -y -loglevel error -framerate 24 -start_number $s -i "s${i}_%03d.png" -c:v libx264 -preset veryfast -crf 9 -pix_fmt yuv420p -g 24 /tmp/t.mp4 < /dev/null && cp /tmp/t.mp4 "$o" && echo "$i $c $(stat -c %s "$o")"
done
