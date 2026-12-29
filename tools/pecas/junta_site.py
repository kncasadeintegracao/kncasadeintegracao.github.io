# Refaz a página de uma semana futura sobre a página mais nova: python3 junta_site.py base ours theirs saida
import sys,re,subprocess
b,o,t,out=sys.argv[1:]
r=subprocess.run(["git","merge-file","-p",o,b,t],capture_output=True,text=True).stdout
CONT=("rf-","serie-","kh-velha","ki-fala","IG:","<p>")
KEEP=("A Kika te orienta","function ","wa.me/")
def esc(m):
    a,c=m.group(1),m.group(2);x=a+c
    kind="ours" if any(k in x for k in KEEP[:2]) or ("wa.me/" in x and "rf-" not in x and "kh-" not in x and "<p>" not in x) else "theirs"
    print(kind,repr(re.sub(r"\s+"," ",a)[:70]),"|",repr(re.sub(r"\s+"," ",c)[:70]));return a if kind=="ours" else c
r=re.sub(r"<<<<<<< [^\n]*\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n",esc,r,flags=re.S)
assert "<<<<<<<" not in r;open(out,"w").write(r)
