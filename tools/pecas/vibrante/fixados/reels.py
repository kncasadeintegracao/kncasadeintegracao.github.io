import sys,re,subprocess
exec(open('/home/claude/fix/fix.py').read().split("if __name__=='__main__':")[0])
H=1920;OFF=232;FPS=25
def monta(pref,TS):
    b=''
    for i in range(6):
        h=S[f'{pref}{i+1}'];k=h.index('</svg>')+6;bg,re_=h[:k],h[k:]
        bg=bg.replace('id="p"',f'id="p{i}"').replace('url(#p)',f'url(#p{i})').replace('height="1350"',f'height="{H}"')
        re_=re.sub(r'V1350H0Z','V1760H0Z',re_).replace('<svg class="a"','<svg class="a" style="overflow:visible"')
        re_=re.sub(r'<div class="foot".*?</div>','',re_,flags=re.S)
        re_=re.sub(r'<div style="margin-top:\d+px"><span class="pill">Arraste →</span></div>','',re_)
        fc=re.search(r'<div class="foot" style="color:(#\w+)',h)[1]
        b+=f'<div class="cena" id="c{i}">{bg}<div class="cx">{re_}</div>{foot(fc,"",222)}</div>'
    js='''<script>const TS=%s,E=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);window.F=t=>{for(let i=0;i<TS.length-1;i++){const e=document.getElementById('c'+i),a=TS[i],z=TS[i+1],on=t>=a&&t<z+.6;e.style.display=on?'block':'none';if(!on)continue;e.style.zIndex=i;const u=t-a,v=Math.min(1,u/(z-a));if(i){const k=E(u/.55);e.style.clipPath=i%%2?`circle(${k*125}%% at 50%% 35%%)`:`inset(0 0 0 ${(1-k)*100}%%)`}e.querySelectorAll('.cx img').forEach(m=>{m.style.transformOrigin="50%% 100%%";m.style.scale=1+(m.classList.contains("ph")?.045:.025)*v});e.querySelectorAll('.tag').forEach((m,j)=>m.style.rotate=(1.6*Math.sin(t*2+j))+'deg');const x=e.querySelector('.tx');if(i){const k=E((u-.3)/.6);x.style.opacity=k;x.style.translate=`0 ${(1-k)*50}px`}const p=e.querySelector('.pill');if(p)p.style.scale=1+.03*Math.sin(t*4)}}</script>'''%TS
    return pg(H,'<style>.cena{position:absolute;inset:0;overflow:hidden}.cx{position:absolute;left:0;top:%dpx;width:1080px;height:1350px}</style>'%OFF+b+js)
CF={'k':([0,3.2,10.2,17.6,25.8,31.6,38],'riacho'),'b':([0,3.2,10,17.2,23.6,29.4,36],'brilhos')}
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    for pref in sys.argv[2:]:
        TS,som=CF[pref];open(W+pref+'r.html','w').write(monta(pref,TS));g=br.new_page(viewport={'width':1080,'height':H});g.goto('file://'+W+pref+'r.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(500)
        s=Image.new('RGB',(2400,711))
        for i in range(6):
            g.evaluate(f'F({TS[i+1]-.4})');g.wait_for_timeout(80);g.screenshot(path=W+'t.jpg',type='jpeg',quality=90);s.paste(Image.open(W+'t.jpg').resize((400,711)),(i*400,0))
        s.save(W+pref+'r.jpg')
        if sys.argv[1]=='V':
            f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p',W+pref+'m.mp4'],stdin=subprocess.PIPE)
            for n in range(int(TS[-1]*FPS)):g.evaluate(f'F({n/FPS})');f.stdin.write(g.screenshot(type='jpeg',quality=92))
            f.stdin.close();f.wait()
            D=TS[-1];subprocess.run(['python3',R+'tools/pecas/ambiente.py',W+pref+'.wav',str(D),som],check=True)
            o=subprocess.run(['ffmpeg','-i',W+pref+'.wav','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr;G=-22-float(re.search(r'mean_volume: ([-\d.]+)',o)[1])
            subprocess.run(['ffmpeg','-v','error','-y','-i',W+pref+'m.mp4','-i',W+pref+'.wav','-map','0:v','-map','1:a','-af',f'volume={G}dB,alimiter=limit=0.9,afade=t=in:d=0.8,afade=t=out:st={D-1.5}:d=1.5','-c:v','copy','-c:a','aac','-b:a','160k','-t',str(D),'-map_metadata','-1','-movflags','+faststart',W+f'out/{pref}.mp4'],check=True);print(pref,'ok')
