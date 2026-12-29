cd /home/claude/game
for l in 1 ""; do for b in f b m; do t=$(date +%s); HERO_LO=$l HERO_BODY=$b python3 tools/hero.py >work/h$b$l.log 2>&1 && HERO_LO=$l HERO_BODY=$b python3 tools/hero_anim.py >work/ha$b$l.log 2>&1; echo "$b$l rc=$? $(( $(date +%s)-t ))s" >>work/hero.log; done; done
HERO_LO=1 python3 tools/hero.py >work/h1.log 2>&1 && HERO_LO=1 python3 tools/hero_anim.py >work/ha1.log 2>&1; echo "lo rc=$?" >>work/hero.log; node tools/pack_hero.mjs f b m >work/pack.log 2>&1; echo bitti >>work/hero.log
