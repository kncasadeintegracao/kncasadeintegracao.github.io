# Cria os posts das semanas de 11, 18 e 25/1/2027 com status "aguardando" (pré-aprovação da Dra. Katheryne).
import json,os,shutil,sys;sys.path.insert(0,'/tmp/kn_work/wjan');from textos import W
R='/home/claude/kncasadeintegracao.github.io'
def run(w,pre,M,dias):
    L=W[w]['L'];K=W[w]['KITTY'];O=f'/tmp/kn_work/w{w}';os.makedirs(f'{R}/{M}',exist_ok=True)
    def md(id):
        for e in ('mp4','jpg'):
            if os.path.exists(f'{O}/{id}.{e}'):shutil.copy(f'{O}/{id}.{e}',f'{R}/{M}/{id}.{e}');return f'{M}/{id}.{e}'
        raise SystemExit('falta '+id)
    def post(pasta,quando,**d):
        os.makedirs(f'{R}/posts/{pasta}',exist_ok=True);d=dict(agendar_para=f'{quando}:00-03:00',**d);d['status']='aguardando'
        json.dump(d,open(f'{R}/posts/{pasta}/post.json','w'),ensure_ascii=False,indent=2)
    def car(pasta,quando,k,ids,mk):post(pasta,quando,tipo='carrossel',imagens=[md(i) for i in ids],legenda=L[k][0],site_marcador=mk,primeiro_comentario=L[k][1])
    def reel(pasta,quando,k,id,mk):post(pasta,quando,tipo='reels',video=md(id),capa=md(id+'_capa'),legenda=L[k][0],site_marcador=mk,primeiro_comentario=L[k][1])
    def sto(pasta,quando,id):post(pasta,quando,tipo='story',midia=md(id))
    c=lambda p,n:[f'{p}_c0{i}' for i in range(1,n+1)]
    n={k:len([f for f in os.listdir(O) if f.startswith(f'{pre}_{k}_c0') and f.endswith('.jpg')]) for k in ['seg','ter','qui','sex','dom','sp']}
    seg,ter,qua,qui,sex,sab,dom=dias;mk=pre
    if w=='25':car(f'{seg}-1230-carrossel-parabens-sao-paulo',f'{seg}T12:30','sp',c(f'{pre}_sp',n['sp']),f'{mk}-sp');sto(f'{seg}-1235-story',f'{seg}T12:30',f'{pre}_sp_story')
    else:car(f'{seg}-1230-carrossel-abertura',f'{seg}T12:30','seg',c(f'{pre}_seg',n['seg']),f'{mk}-seg');sto(f'{seg}-1235-story',f'{seg}T12:30',f'{pre}_seg_story')
    reel(f'{seg}-1930-reels-abertura',f'{seg}T19:30','segr',f'{pre}_segr',f'{mk}-segr');sto(f'{seg}-1935-story',f'{seg}T19:30',f'{pre}_segr_story')
    car(f'{ter}-1230-carrossel',f'{ter}T12:30','ter',c(f'{pre}_ter',n['ter']),f'{mk}-ter')
    post(f'{qua}-1929-site-semana',f'{qua}T19:29',tipo='site',acao='trocar_index',arquivo='index_novo.html')
    reel(f'{qua}-1930-reels',f'{qua}T19:30','qua',f'{pre}_qua',f'{mk}-qua');sto(f'{qua}-1935-story',f'{qua}T19:30',f'{pre}_qua_story')
    KM='midia/kitty-habla/'+K['arq']
    post(f'{qui}-1229-site-kitty-kathy',f'{qui}T12:29',tipo='site',acao='revelar',marcador=K['marca'])
    post(f'{qui}-1230-1-reels-kitty',f'{qui}T12:30',tipo='reels',video=KM+'.mp4',capa=KM+'-capa.jpg',legenda=L['kitty'][0],site_marcador=K['ig'],primeiro_comentario=L['kitty'][1])
    post(f'{qui}-1230-2-carrossel-kathy-interpreta',f'{qui}T12:30',tipo='carrossel',imagens=[f'{KM}-kathy-interpreta-c0{i}.jpg'.replace(K['arq']+'-kathy',K['arq'][:10]+'-kathy') for i in range(1,9)],legenda=L['kathy'][0],primeiro_comentario=L['kathy'][1])
    post(f'{qui}-1230-3-story-kitty-parte1',f'{qui}T12:30',tipo='story',midia=KM+'-story1.mp4')
    post(f'{qui}-1230-4-story-kitty-parte2',f'{qui}T12:30',tipo='story',midia=KM+'-story2.mp4')
    car(f'{qui}-1930-carrossel',f'{qui}T19:30','qui',c(f'{pre}_qui',n['qui']),f'{mk}-qui');sto(f'{qui}-1935-story',f'{qui}T19:30',f'{pre}_qui_story')
    post(f'{sex}-1229-site-texto',f'{sex}T12:29',tipo='site',acao='revelar',marcador=W[w]['TX']['marca'])
    car(f'{sex}-1230-carrossel',f'{sex}T12:30','sex',c(f'{pre}_sex',n['sex']),f'{mk}-sex');sto(f'{sex}-1235-story',f'{sex}T12:30',f'{pre}_sex_story')
    sto(f'{sab}-1030-story-pergunta',f'{sab}T10:30',f'{pre}_sab_story1');sto(f'{sab}-1700-story-agendar',f'{sab}T17:00',f'{pre}_sab_story2')
    car(f'{dom}-1930-carrossel-guardar',f'{dom}T19:30','dom',c(f'{pre}_dom',n['dom']),f'{mk}-dom');sto(f'{dom}-1935-story',f'{dom}T19:30',f'{pre}_dom_story')
    for f in [f'{R}/{x}' for x in [KM+'.mp4',KM+'-capa.jpg',KM+'-story1.mp4',KM+'-story2.mp4',KM+'-site.mp4',KM+'-site.jpg']]+[f'{R}/midia/kitty-habla/{K["arq"][:10]}-kathy-interpreta-c0{i}.jpg' for i in range(1,9)]:assert os.path.exists(f),f
    print(w,'ok')
D=lambda a:[f'2027-01-{d:02d}' for d in range(a,a+7)]
if __name__=='__main__':
    for w in sys.argv[1:]:
        run(w,{'11':'fr','18':'sp','25':'va'}[w],{'11':'midia/2027-01-ferias','18':'midia/2027-01-sao-paulo','25':'midia/2027-01-volta-as-aulas'}[w],D(int(w)))
