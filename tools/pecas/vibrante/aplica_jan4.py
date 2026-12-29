# Aplica a semana 25 a 31/1/2027 (rodar na raiz do repositório). Argumento: status (aguardando/aprovado)
import json,glob,shutil,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from legendas_jan4 import L,KK,FIM
ST=sys.argv[1] if len(sys.argv)>1 else 'aguardando';J='/tmp/kn_work/jan4/';M='midia/2027-01-volta-as-aulas/';H='midia/kitty-habla/';os.makedirs(M,exist_ok=True);os.makedirs(H,exist_ok=True)
def N(a,n,jpg):return [f"{a}_c0{i}.{'jpg' if i in jpg else 'mp4'}" for i in range(1,n+1)]
IM={'2027-01-25-1230':N('va_sp',5,(1,5)),'2027-01-26-1230':N('va_ter',7,(1,4,7)),'2027-01-28-1930':N('va_qui',7,(1,4,7)),'2027-01-29-1230':N('va_sex',6,(5,6)),'2027-01-31-1930':N('va_dom',5,(1,2,5))}
def post(k):
    p=[x for x in glob.glob(f'posts/{k}*/post.json') if 'story' not in x and 'site' not in x];assert len(p)==1,(k,p);return p[0],json.load(open(p[0]))
def grava(p,j):j['status']=ST;assert len(j['legenda'])<2200;json.dump(j,open(p,'w'),ensure_ascii=False,indent=2)
for k,(a,f,t) in L.items():
    p,j=post(k);j['legenda']=a+FIM.format(r='',f=f,t=t)
    if k in IM:j['imagens']=[M+x for x in IM[k]];[shutil.copy(J+x,M) for x in IM[k]]
    grava(p,j)
p,j=post('2027-01-28-1230-2');j['legenda']=KK;grava(p,j);p,j=post('2027-01-28-1230-1');grava(p,j)
for r in('va_segr','va_qua'):shutil.copy(J+r+'_som.mp4',M+r+'.mp4');shutil.copy(J+r+'_capa.jpg',M)
for s in('sp_story','segr_story','qua_story','qui_story','sex_story','sab_story1','sab_story2','dom_story'):shutil.copy(J+f'va_{s}.mp4',M)
for i in range(1,9):shutil.copy(f'/tmp/kk/n28/c0{i}.jpg',f'{H}2027-01-28-kathy-interpreta-c0{i}.jpg')
for p in sum((glob.glob(f'posts/2027-01-{d}*/post.json') for d in range(25,32)),[]):
    if 'story' in p or 'site' in p:j=json.load(open(p));j['status']=ST;json.dump(j,open(p,'w'),ensure_ascii=False,indent=2)
for d in('27',):shutil.copy(f'/tmp/mg/s{d}.html',glob.glob(f'posts/2027-01-{d}-1929*/index_novo.html')[0])
print('ok',ST)
