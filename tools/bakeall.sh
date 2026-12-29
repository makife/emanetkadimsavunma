cd /home/claude/game
for i in "$@"; do t=$(date +%s); f=tools/envs.py; [ $i -gt 16 ] && f=tools/envs2.py; [ $i -gt 26 ] && f=tools/envs3.py; python3 $f $i >work/bake$i.log 2>&1; echo "$i rc=$? $(( $(date +%s)-t ))s" >>work/bake.log; done; echo bitti >>work/bake.log
