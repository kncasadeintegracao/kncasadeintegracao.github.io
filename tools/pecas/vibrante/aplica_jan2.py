# Aplica a semana 11 a 17/1/2027 (rodar na raiz do repositório). Argumento: status (aguardando/aprovado)
import json,glob,shutil,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from legendas_jan2 import L,FIM
ST=sys.argv[1] if len(sys.argv)>1 else 'aguardando';J='/tmp/kn_work/jan2/';M='midia/2027-01-ferias/';H='midia/kitty-habla/';os.makedirs(M,exist_ok=True);os.makedirs(H,exist_ok=True)
AST="*Kitty faz parte da KN Casa de Integração® e é cão de Atividade Assistida por Animais (AAA).\n\n"
KK="Do que você brincava quando era criança? 💛\n\nKATHY INTERPRETA\nO que a Kitty quis dizer… 🐾\n\nNas férias, a tela vira babá: a casa fica em silêncio e todo mundo descansa um pouco. Não há crime nisso. O problema é quando ela ocupa o lugar de todo o resto.\n\nA psicanalista Françoise Dolto dizia que, na criança, tudo é linguagem: o corpo, o choro, o silêncio, a brincadeira. Muitas vezes, ela mostra com o corpo aquilo que ainda não consegue pôr em palavras. Quem senta no chão para brincar também escuta.\n\nE faz bem ao adulto. Em “O menino no espelho”, Fernando Sabino conta que, se ainda perguntassem o que ele queria ser quando crescesse, a resposta seria: menino.\n\nA Kitty diz que só brinca com os brinquedos dela… e pega o chinelo de todo mundo. No fundo, o que ela quer é alguém do outro lado da bolinha.\n\nO vídeo da Kitty está no post anterior. Ligue o som!\n\nCom carinho, Kathy\n\n"+AST+FIM.format(r='',f="Dolto, F. Tudo é linguagem (1987) · Sabino, F. O menino no espelho (1982).",t="#kathyinterpreta #kitty #brincar #psicanalise #kncasadeintegracao")
def N(a,n,jpg):return [f"{a}_c0{i}.{'jpg' if i in jpg else 'mp4'}" for i in range(1,n+1)]
IM={'2027-01-11-1230':N('fr_seg',5,(1,3,5)),'2027-01-12-1230':N('fr_ter',7,(1,3,7)),'2027-01-14-1930':N('fr_qui',7,(1,7)),'2027-01-15-1230':N('fr_sex',5,(4,5)),'2027-01-17-1930':N('fr_dom',5,(1,2,5))}
def post(k):
    p=[x for x in glob.glob(f'posts/{k}*/post.json') if 'story' not in x and 'site' not in x];assert len(p)==1,(k,p);return p[0],json.load(open(p[0]))
def grava(p,j):j['status']=ST;assert len(j['legenda'])<2200;json.dump(j,open(p,'w'),ensure_ascii=False,indent=2)
for k,(a,f,t) in L.items():
    p,j=post(k);j['legenda']=a+FIM.format(r='',f=f,t=t)
    if k in IM:j['imagens']=[M+x for x in IM[k]];[shutil.copy(J+x,M) for x in IM[k]]
    grava(p,j)
p,j=post('2027-01-14-1230-2');j['legenda']=KK;grava(p,j);p,j=post('2027-01-14-1230-1');grava(p,j)
for r in('fr_segr','fr_qua'):shutil.copy(J+r+'_som.mp4',M+r+'.mp4');shutil.copy(J+r+'_capa.jpg',M)
for s in('seg_story','segr_story','qua_story','qui_story','sex_story','sab_story1','sab_story2','dom_story'):shutil.copy(J+f'fr_{s}.mp4',M)
for i in range(1,9):shutil.copy(f'/tmp/kk/n14/c0{i}.jpg',f'{H}2027-01-14-kathy-interpreta-c0{i}.jpg')
for p in glob.glob('posts/2027-01-1[1-7]*/post.json'):
    if 'story' in p or 'site' in p:j=json.load(open(p));j['status']=ST;json.dump(j,open(p,'w'),ensure_ascii=False,indent=2)
for d in('13','20','27'):shutil.copy(f'/tmp/mg/n{d}.html',glob.glob(f'posts/2027-01-{d}-1929*/index_novo.html')[0])
print('ok',ST)
