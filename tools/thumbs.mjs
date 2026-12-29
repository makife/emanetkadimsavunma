import {CHARS} from '../src/gear.js'; import fs from 'fs'; fs.writeFileSync('work/chars.json',JSON.stringify(CHARS.map(c=>({b:c.b||'',parts:c.parts,tint:c.tint}))));
