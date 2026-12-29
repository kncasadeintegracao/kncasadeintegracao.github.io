# Troca as mídias das postagens já programadas pelas versões com fundo novo, mantendo textos, sons e horários.
# Uso (raiz do repositório): python3 tools/pecas/vibrante/troca_midia.py 2026-12-30 2027-01-24
import json,glob,sys,os,shutil,subprocess
a,b=sys.argv[1:3];W="/tmp/kn_work/";DIRS=[W+x+"/" for x in("w28b","jan1","jan2","jan3","jan4")]
feitos=[];falta=[]
def novo(m):
    n=os.path.basename(m).replace("fv_c0","ano_c0") if "ano-novo" in m else os.path.basename(m)
    for d in DIRS:
        if os.path.exists(d+n):return d+n
def limpa(m):
    os.makedirs(os.path.dirname(m),exist_ok=True)
    if not os.path.exists(m):open(m,"wb").write(subprocess.run(["git","show","HEAD:"+m],capture_output=True).stdout)
for p in sorted(glob.glob("posts/*/post.json")):
    dt=p[6:16]
    if not a<=dt<=b or "site" in p:continue
    j=json.load(open(p))
    if j["status"]=="publicado":print("já publicado, não mexo:",p);continue
    for m in (j.get("imagens") or [])+[x for x in(j.get("video"),j.get("midia"),j.get("capa")) if x]:
        if "kitty-habla" in m or "ano_reels" in m or m in feitos:continue
        n=novo(m)
        if not n:falta.append(m);continue
        limpa(m)
        if j["tipo"]=="reels" and m==j.get("video"):
            t="/tmp/lg/_old.mp4";open(t,"wb").write(subprocess.run(["git","show","HEAD:"+m],capture_output=True).stdout)
            subprocess.run(["ffmpeg","-y","-loglevel","error","-i",n,"-i",t,"-map","0:v","-map","1:a","-c","copy","-shortest","-movflags","+faststart",m],check=True)
        else:shutil.copy(n,m)
        feitos.append(m)
open("/tmp/lg/feitos.txt","w").write("\n".join(feitos));print(len(feitos),"trocados; sem versão nova:",falta)
