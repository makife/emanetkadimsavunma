cd /home/claude/game
for l in 1 ""; do for b in n c g; do HERO_LO=$l HERO_BODY=$b python3 tools/hero.py >work/h$b$l.log 2>&1 && HERO_LO=$l HERO_BODY=$b python3 tools/hero_anim.py >work/ha$b$l.log 2>&1; echo "$b$l rc=$?" >>work/hero.log; done; done
node tools/pack_hero.mjs n c g >work/pack.log 2>&1; echo bitti >>work/hero.log
