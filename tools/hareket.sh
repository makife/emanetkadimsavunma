# hareket kareleri: bash tools/hareket.sh karakter silah
cd /home/claude/game; C=${1:-0}; W=${2:-0}; SV="const sv=(s,h,d)=>{const p=g.pos,y=g.face+s;view([p.x+Math.sin(y)*d,p.y+h,p.z+Math.cos(y)*d],[p.x,p.y+.95,p.z],42)}"
P=("m0" "document.getElementById('veil').style.display='none';D.S.c[$C]=1;D.S.w[$W]=1;D.S.sel.c=$C;D.S.sel.w=$W;D.S.sel.e=[-1,-1,-1,-1];for(let k=0;k<300&&document.body.classList.contains('veil');k++)await new Promise(r=>setTimeout(r,100));await D.play(0,0);for(let k=0;k<300&&document.body.dataset.s!='play';k++)await new Promise(r=>setTimeout(r,100));await new Promise(r=>setTimeout(r,800));g.free=0;g.spawnT=99;g.left=1;g.alive=1;window.G0=()=>{g.pos.set(-7,g.pos.y,7.4);g.vel.set(0,0,0);g.yaw=0;g.in.x=0;g.in.y=0;g.att=null;g.dcd=0;g.spawnT=99};G0();run(20);g.in.x=.32;run(40);$SV;sv(1.57,1.1,3.6)" "m1" "run(16);$SV;sv(1.57,1.1,3.6)")
for i in 2 3 4 5 6 7; do P+=("m$i" "if($i==2){G0();g.in.x=1;run(45)}run(5);$SV;sv(${3:-1.57},1.1,3.8)"); done
P+=("n0" "G0();g.in.x=1;run(40);$SV;sv(3.5,1.5,3.8)" "n1" "G0();g.in.x=1;run(40);$SV;sv(.5,1.2,3.8)" "n2" "G0();g.in.x=1;run(30);g.in.x=0;g.in.y=-1;run(6);$SV;sv(3.14,1.2,3.8)" "n3" "G0();g.in.x=1;run(40);g.in.x=0;run(7);$SV;sv(1.57,1.1,3.8)")
i=4; for f in 6 14 14 9; do P+=("n$i" "if($i==4){G0();g.in.x=1;run(20);g.in.jump=1}run($f);$SV;sv(1.57,1.1,3.8)"); i=$((i+1)); done
for i in 0 1 2 3 4 5 6 7; do P+=("o$i" "if($i==0){G0();g.in.x=1;run(16);g.in.jump=1;run(16);g.ch={...g.ch,m:{...g.ch.m,jumps:2}};g.in.jump=1;run(3)}else if($i<4)run(7);else if($i==4){for(let k=0;k<90&&g.air;k++)run(1);run(4)}else run(8);$SV;sv(1.57,1.1,3.8)"); done
timeout 500 node tools/shot_tel.mjs 330 400 0 "${P[@]}" 2>&1 | grep "ERR\|rror" | grep -v TUNNEL
python3 -c "
import cv2,numpy as np
cv2.imwrite('shots/hareket.png',np.vstack([np.hstack([cv2.imread(f'shots/{a}{i}.jpg') for i in range(8)]) for a in 'mno']))"
