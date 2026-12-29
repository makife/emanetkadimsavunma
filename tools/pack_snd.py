import subprocess,glob,os,json,base64
def enc(f,ch,br): return base64.b64encode(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),*br,'-f','mp3','-'],capture_output=True,check=True).stdout).decode()
import wave
A,M={},{}
for f in sorted(glob.glob('work/sfx/*.wav')):
    n=os.path.basename(f)[:-4]; c=wave.open(f).getnchannels()
    if n.startswith('muzik'): continue # müzik tools/muzik2.py ile üretilir
    elif n.startswith('a_'): M[n]=enc(f,2,['-b:a','72k'])
    elif n in('dalga','zafer','yenilgi','lutuf','basarim'): M[n]=enc(f,2,['-b:a','112k'])
    else: A[n]=enc(f,c,['-q:a','5' if c==1 else '4'])
json.dump(A,open('assets/sfx.json','w'),separators=(',',':')); json.dump(M,open('assets/muzik.json','w'),separators=(',',':')); print(len(A),os.path.getsize('assets/sfx.json')/1e6,len(M),os.path.getsize('assets/muzik.json')/1e6)
