import sys,os,json,subprocess
sys.path.insert(0,'/home/claude/kncasadeintegracao.github.io/tools/kitty');os.environ['KITTY_FONTES']='/tmp/claude-0/kn_work/fonts';sys.dont_write_bytecode=True
import kitty
from playwright.sync_api import sync_playwright
tm,leg=json.load(open('sonhos3.json'));dur=tm[-1][1]+.9;open('sonhos3.html','w').write(kitty.html(leg,tm,kitty.AQUI+'/skins/kitty_sonhos_2027.jpg','Ouça o que eu|estou pensando…','Sonhos|para 2027'))
W=int(sys.argv[1]);K=int(sys.argv[2]);N=int(dur*30);a,b=N*W//K,N*(W+1)//K
with sync_playwright() as pw:
    g=pw.chromium.launch(args=['--allow-file-access-from-files']).new_page(viewport=dict(width=1080,height=1920));g.goto('file://'+os.path.abspath('sonhos3.html'));g.evaluate('document.fonts.ready');g.wait_for_timeout(500)
    pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f's3{W}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b):g.evaluate(f'render({i/30})');pr.stdin.write(g.screenshot(type='jpeg',quality=91))
    pr.stdin.close();assert pr.wait()==0
