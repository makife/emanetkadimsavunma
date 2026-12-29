cd /home/claude/game
for b in $*; do [ $b = 0 ] && B= || B=$b; for l in 1 ""; do HERO_LO=$l HERO_BODY=$B python3 tools/hero_anim.py >work/ha$b$l.log 2>&1; echo "anim $b$l $?" >>work/hero.log; done; [ $b = 0 ] && node tools/pack_hero.mjs >work/pack0.log 2>&1 || node tools/pack_hero.mjs $b >work/pack$b.log 2>&1; done; echo animbitti >>work/hero.log
