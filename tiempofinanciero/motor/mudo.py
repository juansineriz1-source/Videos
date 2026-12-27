import re,json,wave,glob,sys
n=sys.argv[1]
rows=[l.split('|')[2].strip() for l in open(glob.glob(f'/home/user/videos/tiempofinanciero/guiones/tf-{n}-*.md')[0]) if re.match(r'\|\s*\d+\s*\|',l)]
t=0.3;W=[]
for r in rows:
  ws=r.split(); dur=max(2.6,0.32*len(ws)); step=dur/len(ws)
  for w in ws: W.append(dict(text=w,start_time=round(t,3),end_time=round(t+step*0.9,3))); t+=step
  t+=0.4
D=t+0.3
json.dump(dict(duration=D,original_words=W),open(f'voz-tf{n}.json','w'),ensure_ascii=False)
f=wave.open(f'voz-tf{n}.wav','wb');f.setnchannels(1);f.setsampwidth(2);f.setframerate(22050);f.writeframes(b'\0\0'*int(22050*D));f.close()
print(n,round(D,1))
