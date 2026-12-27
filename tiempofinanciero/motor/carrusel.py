import sys,json,os
A=os.path.abspath('assets')
CSS=f"""@font-face{{font-family:AN;src:url(file://{A}/SpaceGrotesk-Bold.ttf)}}
@font-face{{font-family:NUM;src:url(file://{A}/Doto-Black.ttf)}}
@font-face{{font-family:MS;src:url(file://{A}/SpaceGrotesk-Medium.ttf)}}
body{{margin:0;width:1080px;height:1350px;background:#000;color:#fff;font-family:AN;overflow:hidden;position:relative;
background-image:radial-gradient(#222 2px,transparent 2px);background-size:28px 28px}}
.k{{position:absolute;left:80px;top:110px;font:30px MS;letter-spacing:6px;color:#aaa;text-transform:uppercase}}
.k b{{color:#E5222B}}
.n{{position:absolute;left:70px;right:60px;top:330px;font-family:NUM;font-size:200px;line-height:1;color:#E5222B;word-break:break-word}}
.t{{position:absolute;left:80px;right:80px;top:720px;font-size:72px;line-height:1.08;letter-spacing:-1px}}
.t i{{font-style:normal;color:#E5222B}}
.s{{position:absolute;left:80px;bottom:110px;font:26px MS;color:#888;letter-spacing:2px}}
.p{{position:absolute;right:80px;bottom:110px;font:28px MS;color:#E5222B;letter-spacing:4px}}
.bar{{position:absolute;bottom:260px;width:200px;background:#555}}.bar.hi{{background:#E5222B}}
.bl{{position:absolute;bottom:200px;width:200px;text-align:center;font:34px MS}}
.bv{{position:absolute;width:200px;text-align:center;font:44px AN}}
.marca{{position:absolute;left:0;right:0;top:560px;text-align:center;font-family:NUM;font-size:150px;line-height:1}}
.marca2{{position:absolute;left:0;right:0;top:880px;text-align:center;font:30px MS;color:#aaa}}"""
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
htmls=[]
for i,s in enumerate(spec):
    if s.get('marca'):
      body=f"<div class='t' style='top:200px;font-size:80px'>{s['t']}</div><div class='marca'>TIEMPO<br>FINANCIERO<span style='color:#E5222B'>.</span></div><div class='marca2'>@tiempofinancierok · Contenido educativo. No es recomendación de inversión.</div>"
    else:
      body=f"<div class='k'>[ <b>{s.get('k','Argentina en números')}</b> ]</div>"
      if s.get('n'): body+=f"<div class='n' style='{s.get('ns','')}'>{s['n']}</div>"
      if s.get('bars'):
        mx=max(v for _,v,_ in s['bars'])
        for j,(l,v,h) in enumerate(s['bars']):
          x=110+j*310; hh=max(6,int(420*v/mx))
          body+=f"<div class='bar{' hi' if h else ''}' style='left:{x}px;height:{hh}px'></div><div class='bl' style='left:{x}px'>{l}</div><div class='bv' style='left:{x}px;bottom:{270+hh}px'>{s['lab'][j]}</div>"
      body+=f"<div class='t' style='{s.get('ts','')}'>{s['t']}</div>"
      if s.get('src'): body+=f"<div class='s'>{s['src']}</div>"
    body+=f"<div class='p'>{i+1}/{len(spec)}</div>"
    f=os.path.abspath(f"{out}/{i+1:02d}.html"); open(f,'w').write(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"); htmls.append(f)
open(f"{out}/r.js",'w').write("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});for(const f of %s){await p.goto('file://'+f);await p.waitForTimeout(400);await p.screenshot({path:f.replace('.html','.png')});}await b.close();})()""" % json.dumps(htmls))
import subprocess; subprocess.run(['node',f"{out}/r.js"],check=True)
print('ok',len(spec))
