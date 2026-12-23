import sys,os,json,subprocess
NOME,SKIN,TEMA,PARTE=sys.argv[1:5];sys.argv=[sys.argv[0],PARTE]
# Fala semanal da Kitty (genérico, desde 23/12/2026): python3 monta_fala.py nome skin.jpg 'Tema|linha 2' parte(0..3), na pasta com nome.json
K='/home/claude/kncasadeintegracao.github.io/tools/kitty';sys.path.insert(0,K);os.environ['KITTY_FONTES']=''+os.environ.get('KN_WORK','/tmp/kn_work')+'/fonts';sys.dont_write_bytecode=True
import kitty
from playwright.sync_api import sync_playwright
tm,leg,corte=json.load(open(NOME+'.json'));dur=tm[-1][1]+1.8
h=kitty.html(leg,tm,SKIN,'Ouça o que eu|estou pensando…',TEMA)
# assinatura fixa: no "Pateado: Kitty!" o balão vira a assinatura dela, com patinha
h=h.replace('</script>',''';const _r=window.render,_d=document.getElementById('t').firstElementChild,_o=_d.innerHTML,_T=TM[TM.length-1][0]-.05;window.render=t=>{_r(t);const f=t>=_T;if(f!=!!window._f){window._f=f;_d.innerHTML=f?'<span style="font-size:56px;color:#C0756A">Pateado:</span><br><span style="font-size:118px">Kitty <svg width="92" height="92" viewBox="-30 -32 60 62" style="vertical-align:-8px" fill="#C0756A"><ellipse cy="12" rx="17" ry="14"/><ellipse cx="-18" cy="-8" rx="7" ry="10"/><ellipse cx="-6" cy="-18" rx="7" ry="10"/><ellipse cx="8" cy="-18" rx="7" ry="10"/><ellipse cx="20" cy="-7" rx="7" ry="10"/></svg></span>':_o}}</script>''')
open(NOME+'.html','w').write(h)
W=int(sys.argv[1]);N=int(dur*30);a,b=N*W//4,N*(W+1)//4
with sync_playwright() as pw:
    g=pw.chromium.launch(args=['--allow-file-access-from-files']).new_page(viewport=dict(width=1080,height=1920));g.goto('file://'+os.path.abspath(NOME+'.html'));g.evaluate('document.fonts.ready');g.wait_for_timeout(500)
    pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{NOME}_p{W}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b):g.evaluate(f'render({i/30})');pr.stdin.write(g.screenshot(type='jpeg',quality=91))
    pr.stdin.close();assert pr.wait()==0
