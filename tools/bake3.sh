cd /home/claude/game; python3 tools/env5.py >work/bake5.log 2>&1; echo "5 rc=$?" >work/bake.log; bash tools/bakeall.sh 8 10 14 15; echo son >>work/bake.log
