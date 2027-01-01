cd /home/claude/game; mkdir -p work/ktx; B=/opt/basis/src/bin/basisu
K="kiv silk wool leather mail steel fur pars"
for n in ${@:-stone marble tile relief gold wood plaster carpet tent canvas dirt sand lawn leaf petal lead lamp books ice $K}; do
 o=$n; case " $K " in *" $n "*) o=h_$n;; esac
 R=""; case " $n " in " lamp "|" petal "|" vitrin "|" cuval "|" sand "|" ice "|" canvas "|" lead "|" wool "|" fur "|" books "|" leaf "|" kiv ") R="-resample 1024 1024";; esac
 $B -ktx2 -mipmap -q 235 $R work/doku/${n}_A.png -output_file work/ktx/${o}_a.ktx2 >/tmp/k.log 2>&1 || tail -3 /tmp/k.log
 $B -ktx2 -uastc -uastc_level 1 -uastc_rdo_l 3 -mipmap -linear $R work/doku/${n}_N.png -output_file work/ktx/${o}_n.ktx2 >/tmp/k.log 2>&1 || tail -3 /tmp/k.log
 ls -la work/ktx/${o}_?.ktx2 | awk '{printf "%s %.2f  ",$9,$5/1e6} END{print ""}'
done; echo BITTI
