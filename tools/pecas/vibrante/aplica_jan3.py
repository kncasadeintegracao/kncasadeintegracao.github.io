# Aplica a semana 18 a 24/1/2027 (rodar na raiz do repositório). Argumento: status (aguardando/aprovado)
import json,glob,shutil,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from legendas_jan3 import L,FIM
ST=sys.argv[1] if len(sys.argv)>1 else 'aguardando';J='/tmp/kn_work/jan3/';M='midia/2027-01-sao-paulo/';H='midia/kitty-habla/';os.makedirs(M,exist_ok=True);os.makedirs(H,exist_ok=True)
AST="*Kitty faz parte da KN Casa de Integração® e é cão de Atividade Assistida por Animais (AAA).\n\n"
KK="Onde você respira em São Paulo? 💛\n\nKATHY INTERPRETA\nO que a Kitty quis dizer… 🐾\n\nEm São Paulo, a pressa vira jeito de viver. E o corpo acompanha: o coração acelera, o ombro sobe, o sono encurta.\n\nO psicanalista Jacques Lacan dizia que a angústia não engana. Os outros afetos se disfarçam; ela, não. É um sinal de que algo nos toca de perto. Em vez de calar o sinal, vale escutar o que ele avisa.\n\nMontaigne, quase quatrocentos anos antes, tinha um conselho simples e dificílimo: “Quando danço, danço; quando durmo, durmo.” A Kitty nunca leu os “Ensaios”, mas pratica. Puxa a guia, cheira todos os postes e, quando cansa, deita na grama sem culpa nenhuma.\n\nPausa também é cuidado. E, quando a ansiedade não passa, aperta o peito ou tira o sono, é hora de conversar com alguém.\n\nO vídeo da Kitty está no post anterior. Ligue o som!\n\nCom carinho, Kathy\n\n"+AST+FIM.format(r='',f="Lacan, J. O Seminário, livro 10: a angústia (1962-1963) · Montaigne, M. de. Ensaios, livro III (1588).",t="#kathyinterpreta #kitty #ansiedade #psicanalise #kncasadeintegracao")
def N(a,n,jpg):return [f"{a}_c0{i}.{'jpg' if i in jpg else 'mp4'}" for i in range(1,n+1)]
IM={'2027-01-18-1230':N('sp_seg',6,(3,6)),'2027-01-19-1230':N('sp_ter',7,(4,7)),'2027-01-21-1930':N('sp_qui',7,(4,7)),'2027-01-22-1230':N('sp_sex',5,(1,4,5)),'2027-01-24-1930':N('sp_dom',4,(2,4))}
def post(k):
    p=[x for x in glob.glob(f'posts/{k}*/post.json') if 'story' not in x and 'site' not in x];assert len(p)==1,(k,p);return p[0],json.load(open(p[0]))
def grava(p,j):j['status']=ST;assert len(j['legenda'])<2200;json.dump(j,open(p,'w'),ensure_ascii=False,indent=2)
for k,(a,f,t) in L.items():
    p,j=post(k);j['legenda']=a+FIM.format(r='',f=f,t=t)
    if k in IM:j['imagens']=[M+x for x in IM[k]];[shutil.copy(J+x,M) for x in IM[k]]
    grava(p,j)
p,j=post('2027-01-21-1230-2');j['legenda']=KK;grava(p,j);p,j=post('2027-01-21-1230-1');grava(p,j)
for r in('sp_segr','sp_qua'):shutil.copy(J+r+'_som.mp4',M+r+'.mp4');shutil.copy(J+r+'_capa.jpg',M)
for s in('seg_story','segr_story','qua_story','qui_story','sex_story','sab_story1','sab_story2','dom_story'):shutil.copy(J+f'sp_{s}.mp4',M)
for i in range(1,9):shutil.copy(f'/tmp/kk/n21/c0{i}.jpg',f'{H}2027-01-21-kathy-interpreta-c0{i}.jpg')
for p in sum((glob.glob(f'posts/2027-01-{d}*/post.json') for d in range(18,25)),[]):
    if 'story' in p or 'site' in p:j=json.load(open(p));j['status']=ST;json.dump(j,open(p,'w'),ensure_ascii=False,indent=2)
for d in('20','27'):shutil.copy(f'/tmp/mg/s{d}.html',glob.glob(f'posts/2027-01-{d}-1929*/index_novo.html')[0])
print('ok',ST)
