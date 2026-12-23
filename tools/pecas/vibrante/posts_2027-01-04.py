# Cria os posts da semana de 4/1/2027 com status "aguardando" (o robô só publica "aprovado").
import json,os,shutil,sys;sys.path.insert(0,'/tmp/kn_work/w04t');from textos import L
R='/home/claude/kncasadeintegracao.github.io';O='/tmp/kn_work/w04';M='midia/2027-01-cuidado';os.makedirs(f'{R}/{M}',exist_ok=True)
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
car('2027-01-04-1230-carrossel-cuidar-de-si','2027-01-04T12:30','seg',c('ja_seg',6),'ja-seg');sto('2027-01-04-1235-story','2027-01-04T12:30','ja_seg_story')
reel('2027-01-04-1930-reels-cuidar-de-mim','2027-01-04T19:30','segr','ja_segr','ja-segr');sto('2027-01-04-1935-story','2027-01-04T19:30','ja_segr_story')
car('2027-01-05-1230-carrossel-primeira-consulta','2027-01-05T12:30','ter',c('ja_ter',7),'ja-ter')
post('2027-01-06-1929-site-semana','2027-01-06T19:29',tipo='site',acao='trocar_index',arquivo='index_novo.html')
reel('2027-01-06-1930-reels-avaliacao','2027-01-06T19:30','qua','ja_qua','ja-qua');sto('2027-01-06-1935-story','2027-01-06T19:30','ja_qua_story')
post('2027-01-07-1229-site-kitty-kathy','2027-01-07T12:29',tipo='site',acao='revelar',marcador='kitty-cuidado')
K='midia/kitty-habla/2027-01-07-'
post('2027-01-07-1230-1-reels-kitty-cuidado','2027-01-07T12:30',tipo='reels',video=K+'cuidado.mp4',capa=K+'cuidado-capa.jpg',legenda=L['kitty'][0],site_marcador='kh-cuidado',primeiro_comentario=L['kitty'][1])
post('2027-01-07-1230-2-carrossel-kathy-interpreta','2027-01-07T12:30',tipo='carrossel',imagens=[f'{K}kathy-interpreta-c0{i}.jpg' for i in range(1,9)],legenda=L['kathy'][0],primeiro_comentario=L['kathy'][1])
post('2027-01-07-1230-3-story-kitty-parte1','2027-01-07T12:30',tipo='story',midia=K+'cuidado-story1.mp4')
post('2027-01-07-1230-4-story-kitty-parte2','2027-01-07T12:30',tipo='story',midia=K+'cuidado-story2.mp4')
car('2027-01-07-1930-carrossel-pedir-ajuda','2027-01-07T19:30','qui',c('ja_qui',7),'ja-qui');sto('2027-01-07-1935-story','2027-01-07T19:30','ja_qui_story')
post('2027-01-08-1229-site-texto','2027-01-08T12:29',tipo='site',acao='revelar',marcador='texto-mensagem')
car('2027-01-08-1230-carrossel-pequenos-cuidados','2027-01-08T12:30','sex',c('ja_sex',6),'ja-sex');sto('2027-01-08-1235-story','2027-01-08T12:30','ja_sex_story')
sto('2027-01-09-1030-story-pergunta','2027-01-09T10:30','ja_sab_story1');sto('2027-01-09-1700-story-agendar','2027-01-09T17:00','ja_sab_story2')
car('2027-01-10-1930-carrossel-guardar','2027-01-10T19:30','dom',c('ja_dom',5),'ja-dom');sto('2027-01-10-1935-story','2027-01-10T19:30','ja_dom_story')
print('ok')
