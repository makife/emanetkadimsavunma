cd /home/claude/game; q=${1:-2};w=${2:-1280};h=${3:-720}
PL="document.getElementById('start').onclick();g.wave=1;g.left=0;for(let i=0;i<5;i++)g.spawn();var E=g.pool;run(100);"
tools/g.sh $q $w $h a0 "run(30)" a1 "$PL E[0].p.set(-.6,1.6,6.2);E[1].p.set(1.3,1.7,5.6);E[2].p.set(-3,2,3.4);E[3].p.set(3.8,1.8,1);E[4].p.set(-4.6,2,6);g.pos.set(.4,1.4,8);run(2);g.attack();run(9)" a2 "run(5)" a3 "run(40);g.charge=1;g.pos.set(0,1.4,8);run(30);g.blast();run(12)"
cd shots; s=hstack; [ $w -lt $h ] && ffmpeg -loglevel error -y -i a0.jpg -i a1.jpg -i a2.jpg -i a3.jpg -filter_complex "hstack=4" -q:v 3 g.jpg || ffmpeg -loglevel error -y -i a0.jpg -i a1.jpg -i a2.jpg -i a3.jpg -filter_complex "[0][1]hstack[a];[2][3]hstack[b];[a][b]vstack" -q:v 3 g.jpg
