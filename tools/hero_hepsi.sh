cd /home/claude/game; for b in "$@"; do [ "$b" = ana ] && b=""; bash /tmp/paket.sh "$b"; node tools/pack_hero.mjs $b 2>&1 | grep "→" | cut -c1-70; done; echo TAMAM
