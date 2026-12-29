# göz modu kayma kareleri: bash tools/goz.sh silah1 silah2 ...
cd /home/claude/game; P=(); k=0; for w in "$@"; do for f in 0 1 2 3; do P+=("q$k$f" "if($k+$f==0){document.getElementById('veil').style.display='none';for(let k=0;k<32;k++)D.S.w[k]=1;for(let k=0;k<300&&document.body.classList.contains('veil');k++)await new Promise(r=>setTimeout(r,100));await D.play(0,0);for(let k=0;k<300&&document.body.dataset.s!='play';k++)await new Promise(r=>setTimeout(r,100));await new Promise(r=>setTimeout(r,800))}if($f==0){D.S.sel.w=$w;await D.wear();g.spawnT=99;g.left=1;g.alive=1;g.view=1;g.free=0;g.pos.set(-7,g.pos.y,7.4);g.vel.set(0,0,0);g.yaw=-1.3;g.pitch=.1;g.in.x=0;g.in.y=1;g.dash=null;g.dcd=0;run(40)}else if($f==1){g.in.dash=1;run(6)}else run(7);D.draw();D.draw()"); done; k=$((k+1)); done
timeout 500 node tools/shot_tel.mjs ${SZ:-640 320} 1 "${P[@]}" 2>&1 | grep "ERR\|rror" | grep -v TUNNEL
python3 -c "
import cv2,numpy as np
cv2.imwrite('shots/goz.png',np.vstack([np.hstack([cv2.imread(f'shots/q{a}{i}.jpg') for i in range(4)]) for a in range($k)]))"
