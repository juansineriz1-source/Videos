# python3 voz_piper.py tfNN guion.md  -> voz-tfNN.wav/json con Piper local (es_AR daniela), tiempos por palabra estimados
import sys,re,json,wave,subprocess,os,numpy as np
from piper import PiperVoice
n,g=sys.argv[1:3]
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','piper','es_AR-daniela-high.onnx')
rows=[l.split('|')[2].strip() for l in open(g) if re.match(r'\|\s*\d+\s*\|',l)]
v=PiperVoice.load(M); sr=v.config.sample_rate
def synth(t):
    a=[]
    for ch in v.synthesize(t): a.append(ch.audio_int16_array)
    return np.concatenate(a)
gap=np.zeros(int(sr*0.25),dtype=np.int16); out=[]; ws=[]; t0=0.0
SAY={'PASO':'Paso','Merval':'Merval','Bloomberg':'Blúmberg','Sigaut':'Sigó','Viola':'Viola','Alfonsín':'Alfonsín','Gemini':'Yémini','Helium':'Jélium','Alphabet':'Álfabet','Google':'Gúgol','Google.':'Gúgol.','Opus':'Ópus','Artificial':'Artifishal','Analysis':'Análisis','FMI':'efe eme i','BCRA':'be ce erre a','J.P.':'Yei Pi','Morgan':'Mórgan','Reuters':'Róiters','FedWatch':'Fed uoch','CME':'ce eme e','Fed':'Fed','PCE':'pe ce e','PIB':'pe i be','S&P':'Ese and Pi','Anthropic.':'Ánzropic.','Nasdaq-100':'Násdak cien','INDEC':'Índec','PBI':'pe be i','REM':'Rem','Nike':'Náiki','fiscal':'fiscal','Strategy':'Strátegui','Filadelfia':'Filadélfia','Bessent':'Bésent','Scott':'Escot','Apple':'Ápol','Micron':'Máicron','Manassas':'Manásas','LPDDR5X':'ele pe de de erre cinco equis','5G':'cinco ge','Coinbase':'Coinbéis','Cloudflare':'Cláudfler','Networks':'Nétuorks','Berkshire':'Bérkshaier','Hathaway':'Jázaguei','Warren':'Uórren','Buffett':'Bófet','Giving':'Guíving','Pledge':'Pledch','Abel':'Éibel','Coca-Cola':'Coca-Cola','Omaha':'Ómaja','Gates':'Gueits','Melinda':'Melinda','Anthropic,':'Ánzropic,','Anthropic':'Ánzropic','Claude,':'Clod,','Claude':'Clod','Wall':'Uol','Street':'Estrit','Dow':'Dau','Jones':'Yóuns','Nvidia':'Envídia','Nasdaq':'Násdak','S&P':'Ese and Pi'}
for r in rows:
    sr_txt=' '.join(SAY.get(w.strip('.,:;'),None) and w.replace(w.strip('.,:;'),SAY[w.strip('.,:;')]) or w for w in r.split())
    a=synth(sr_txt); x=np.abs(a.astype(np.int32)); thr=500
    idx=np.where(x>thr)[0]; s,e=(idx[0],idx[-1]) if len(idx) else (0,len(a))
    a=a[max(0,s-int(sr*0.03)):min(len(a),e+int(sr*0.05))]
    dur=len(a)/sr; words=r.split(); L=sum(len(w)+1 for w in words); c=0
    for w in words:
        st=t0+dur*c/L; c+=len(w)+1; en=t0+dur*c/L
        ws.append(dict(text=w.strip('.,:;¿?¡!'),start_time=round(st,3),end_time=round(en-0.02,3)))
    out+= [a,gap]; t0+=dur+len(gap)/sr
audio=np.concatenate(out)
with wave.open(f'voz-{n}.wav','wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes(audio.tobytes())
json.dump({'duration':len(audio)/sr,'original_words':ws},open(f'voz-{n}.json','w'),ensure_ascii=False)
print(n,round(len(audio)/sr,1),len(ws),'palabras')
