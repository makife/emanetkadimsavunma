cd /home/claude/game; bash tools/bakeall.sh 12 16 14 8 10 15; sed -i '$d' work/bake.log; python3 tools/env5.py >work/bake5.log 2>&1; echo "5 rc=$?" >>work/bake.log; echo son >>work/bake.log
