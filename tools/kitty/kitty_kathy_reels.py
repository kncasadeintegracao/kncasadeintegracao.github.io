"""Reels único "a Kitty habla, a Kathy interpreta" (regra da Dra. Katheryne, 19/12/2026): telas rosas da Kathy entram no meio do vídeo da Kitty, com piano suave.
Uso: KITTY_FONTES=pasta python3 kitty_kathy_reels.py conteudo.json pasta_saida
JSON: video (da Kitty, 1080x1920), capa (opcional), telas [{em:segundo do corte, dura, texto, tam}] (uma tela só, no meio; o vídeo da Kitty continua depois e termina na assinatura dela), stories [[primeiro trecho, último]...] (cada um até 60 s)"""
import sys,os,json,subprocess as S
from playwright.sync_api import sync_playwright
from PIL import Image
K=os.path.dirname(os.path.abspath(__file__));D=json.load(open(sys.argv[1]));O=os.path.abspath(sys.argv[2]);os.makedirs(O,exist_ok=True);REPO=os.path.abspath(K+'/../..')
src=open(K+'/kathy_interpreta.py').read();ns={'__file__':K+'/kathy_interpreta.py'};sys.argv=['x',K+'/interpreta_sonhos_2027.json',O];exec(src[:src.index('kathy = lambda')],ns)
CSS=ns['CSS'].replace('height:1350px','height:1920px')+'.m{top:200px;bottom:300px;left:84px;right:84px;gap:46px}.s{top:56px}.f{bottom:44px}'
pts=[(100,300,3),(985,360,3.4),(120,1500,2.8),(960,1440,3.2),(540,230,2.2),(70,900,2.2),(1010,980,2.4)]
star='<svg width="1080" height="1920" style="position:absolute;inset:0">'+''.join(f'<path class="st" data-k="{n}" data-p="{x} {y} {s}" d="M0 -10Q1.5 -1.5 10 0Q1.5 1.5 0 10Q-1.5 1.5 -10 0Q-1.5 -1.5 0 -10Z" fill="#E9B949"/>' for n,(x,y,s) in enumerate(pts))+'</svg>'
JS='''window.r=(t,d)=>{const e=(a,b)=>{let v=Math.min(1,Math.max(0,(t-a)/b));return 1-Math.pow(1-v,3)};document.querySelectorAll('.st').forEach(q=>{const[x,y,s]=q.dataset.p.split(' ').map(Number),k=+q.dataset.k;q.setAttribute('transform',`translate(${x} ${y}) scale(${s*(.8+.3*Math.sin(t*2+k))})`);q.setAttribute('opacity',.55+.35*Math.sin(t*2+k))});document.querySelectorAll('.m>*').forEach((q,i)=>{const v=e(.05+i*.18,.55);q.style.opacity=v;q.style.transform=`translateY(${(1-v)*46}px)`})}'''
def tela(t):
    b=f'<img class="c" src="file://{K}/kathy.jpg" style="width:380px;height:380px"><div style="background:rgba(255,253,248,.92);border:8px solid #C0756A;border-radius:56px;padding:40px 46px 46px;width:100%"><div style="font:700 36px/1 BL;color:#C0756A;letter-spacing:.04em;margin-bottom:18px">{t.get("rotulo","KATHY INTERPRETA")}</div><div class="t" style="font-size:{t.get("tam",66)}px">{t["texto"]}</div></div>'
    if t.get('fonte'):b+=f'<div style="font:600 52px CG;color:#7A382E">Com carinho, Kathy</div><div style="background:#1F5558;color:#fff;border-radius:99px;padding:20px 50px;font-weight:600;font-size:32px">Para agendar, link na bio</div><div style="font-size:20px;line-height:1.5;margin:0 -30px">{t["fonte"]}<br>© 2026 KN Casa de Integração®. Todos os direitos reservados.</div>'
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body><div class="s"><img src="file://{K}/../pecas/logo_green.png"><i></i><div><b>Katheryne Solange Muniz Nazer – RT</b><span>Psicóloga · Neuropsicóloga · CRP 06/117.713</span></div></div>{star}<div class="m">{b}</div><div class="f">@kncasadeintegracao · www.kncasadeintegracao.com</div><script>{JS}</script>'
ff=lambda *a:S.run(['ffmpeg','-y','-loglevel','error',*map(str,a)],check=True)
V=os.path.join(REPO,D['video']);dur=float(S.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V]))
X=['-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r','30','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-ar','44100','-ac','2','-b:a','160k','-map_metadata','-1','-movflags','+faststart']
total=sum(t['dura'] for t in D['telas']);S.run([sys.executable,K+'/../pecas/music.py',O+'/_mu.wav',str(total+2)],check=True)
partes=[];ini=0;mu=0
with sync_playwright() as pw:
    g=pw.chromium.launch(args=['--allow-file-access-from-files']).new_page(viewport=dict(width=1080,height=1920))
    for n,t in enumerate(D['telas']):
        fim=t['em'] if t['em'] is not None else dur
        a=f'{O}/_p{2*n}.mp4';ff('-ss',ini,'-t',round(fim-ini,3),'-i',V,*X,a);partes.append(a);ini=fim
        h=f'{O}/_t{n}.html';open(h,'w').write(tela(t));g.goto('file://'+h);g.evaluate('document.fonts.ready');g.wait_for_timeout(400);d=t['dura'];b=f'{O}/_p{2*n+1}.mp4'
        p=S.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-ss',str(mu),'-t',str(d),'-i',O+'/_mu.wav','-af',f'afade=t=in:d=0.4,afade=t=out:st={d-.7}:d=0.7,loudnorm=I=-21:TP=-3','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',*X,'-t',str(d),b],stdin=S.PIPE);mu+=d
        for i in range(int(d*30)):g.evaluate(f'r({i/30},{d})');p.stdin.write(g.screenshot(type='jpeg',quality=92))
        p.stdin.close();assert p.wait()==0;partes.append(b);g.screenshot(path=f'{O}/tela_{n+1}.png')
if D['telas'][-1]['em'] is not None:a=O+'/_fim.mp4';ff('-ss',ini,'-i',V,*X,a);partes.append(a)
def junta(ps,out):
    i=[];[i.extend(['-i',p]) for p in ps];ff(*i,'-filter_complex',''.join(f'[{k}:v][{k}:a]' for k in range(len(ps)))+f'concat=n={len(ps)}:v=1:a=1[v][a]','-map','[v]','-map','[a]',*X,out)
junta(partes,O+'/reels.mp4')
for n,(a,b) in enumerate(D.get('stories',[]),1):junta(partes[a:b+1],f'{O}/story{n}.mp4')
if D.get('capa'):
    h=O+'/_c.html';open(h,'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body style="background:none"><img src="file://{REPO}/{D["capa"]}" style="position:absolute;inset:0;width:1080px;height:1920px"><div style="position:absolute;left:14px;top:1290px;width:270px;text-align:center;transform:rotate(-3deg)"><img class="c" src="file://{K}/kathy.jpg" style="width:204px;height:204px;display:block;margin:0 auto -34px"><div style="position:relative;display:inline-block;background:#C0756A;border:6px solid #FFFDF8;border-radius:24px;color:#fff;font:700 36px/1.05 BL;padding:10px 22px 12px;box-shadow:0 8px 20px rgba(122,56,46,.3)">A Kathy<br>interpreta</div></div>')
    with sync_playwright() as pw:
        g=pw.chromium.launch(args=['--allow-file-access-from-files']).new_page(viewport=dict(width=1080,height=1920));g.goto('file://'+h);g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.screenshot(path=O+'/_c.png');im=Image.open(O+'/_c.png').convert('RGB');Image.frombytes('RGB',im.size,im.tobytes()).save(O+'/capa.jpg',quality=93)
for f in os.listdir(O):
    if f.startswith('_'):os.remove(O+'/'+f)
