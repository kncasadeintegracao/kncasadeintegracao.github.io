# Copia os títulos das séries já publicadas da página anterior para a seguinte: python3 sincroniza_series.py anterior.html seguinte.html
import re,sys
a,b=(open(x).read() for x in sys.argv[1:3]);P=r'data-agendado="(serie-[^"]+)">(<b>.*?)(?= ?<!--IG)'
D=dict(re.findall(P,a,re.S));n=0
def f(m):
    global n
    v=D.get(m[1],m[2]);n+=v!=m[2];return f'data-agendado="{m[1]}">{v}'
b=re.sub(P,f,b,flags=re.S);open(sys.argv[2],"w").write(b);print("atualizados",n)
