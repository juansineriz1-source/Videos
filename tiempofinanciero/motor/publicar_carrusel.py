# python3 publicar_carrusel.py <carpeta en el repo, ej tiempofinanciero/carruseles/tf-159> <caption> AAAA-MM-DDTHH:MM (hora BA)
import sys,json,os,urllib.request,datetime,glob
carp,capf,when=sys.argv[1:4]
base="https://raw.githubusercontent.com/juansineriz1-source/Videos/claude/project-thread-9g8xol/"+carp+"/"
imgs=sorted(os.path.basename(p) for p in glob.glob("/home/user/videos/"+carp+"/*.png"))
i={"schedulingType":"automatic","channelId":"6af89cff62b70b94b0300c8e","text":open(capf).read().strip(),
   "assets":[{"image":{"url":base+f}} for f in imgs],
   "metadata":{"instagram":{"type":"post","shouldShareToFeed":True}},
   "mode":"customScheduled","dueAt":(datetime.datetime.fromisoformat(when)+datetime.timedelta(hours=3)).strftime("%Y-%m-%dT%H:%M:00.000Z")}
q='mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt } } ... on MutationError { message } } }'
req=urllib.request.Request("https://api.buffer.com",data=json.dumps({"query":q,"variables":{"i":i}}).encode(),headers={"Authorization":"Bearer "+os.environ["BUFFER_API_KEY"],"Content-Type":"application/json"})
try: print(urllib.request.urlopen(req).read().decode())
except Exception as e: print(e, getattr(e,'read',lambda:b'')().decode()[:500])
