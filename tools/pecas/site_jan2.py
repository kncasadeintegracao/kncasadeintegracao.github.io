# Textos do site da semana 11 a 17/1/2027, aplicados sobre a página já juntada
import re,sys
p=sys.argv[1];t=open(p).read()
def R(a,b,n=1):
    global t
    assert t.count(a)>=1,a[:60];t=t.replace(a,b)
R("Toda férias tem o seu primeiro “tô entediado”.","Todas as férias têm o seu primeiro “tô entediado”.")
S={"fr-seg":("11/1 · “Tô entediado!” Que ótima notícia.","O tédio como sala de espera do desejo, com Adam Phillips e Tom Sawyer."),"fr-segr":("11/1 · Do que você brincava?","Huizinga, Ziraldo e o vento nos pés."),"fr-ter":("12/1 · 5 brincadeiras sem tomada","Cabana, avião, panelas, mapa do tesouro e sombras, com Piaget e Stevenson."),"fr-qua":("13/1 · Narciso também não largava a tela","Um mito de Ovídio, Sherry Turkle e a balança da casa."),"kh-brincar":("14/1 · A Kitty fala de brincar","Kathy interpreta com Françoise Dolto e Fernando Sabino."),"fr-qui":("14/1 · 4 sinais de que a tela está pesando","O que observar em casa, com Julieta Jerusalinsky e Ray Bradbury."),"fr-sex":("15/1 · A tarde sem programação","O jardineiro de Alison Gopnik e o ócio de Bertrand Russell."),"fr-dom":("17/1 · Bingo das férias","Uma cartela para a família, com Roger Caillois e Italo Calvino.")}
for k,(a,b) in S.items():
    t,n=re.subn(r'(data-agendado="serie-%s">)<b>.*?</b><br>.*?( <!--IG:)'%k,lambda m:f"{m[1]}<b>{a}</b><br>{b}{m[2]}",t);assert n==1,k
i=t.index('data-agendado="kitty-brincar"');a=t.index("<p>Nas férias, a tela vira babá",i);b=t.index('<p class="ki-ass">',a)
K=["Nas férias, a tela vira babá: a casa fica em silêncio e todo mundo descansa um pouco. Não há crime nisso. O problema é quando ela ocupa o lugar de todo o resto.","A psicanalista Françoise Dolto dizia que, na criança, <i>tudo é linguagem</i>: o corpo, o choro, o silêncio, a brincadeira. Muitas vezes, ela mostra com o corpo aquilo que ainda não consegue pôr em palavras. Quem senta no chão para brincar também escuta.","E faz bem ao adulto. Em “O menino no espelho”, Fernando Sabino conta que, se ainda perguntassem o que ele queria ser quando crescesse, a resposta seria: menino.","A Kitty diz que só brinca com os brinquedos dela… e pega o chinelo de todo mundo. No fundo, o que ela quer é alguém do outro lado da bolinha."]
t=t[:a]+"\n        ".join(f"<p>{x}</p>" for x in K)+"\n        "+t[b:]
R("Klein, M. (1991). A técnica psicanalítica através do brincar: sua história e significado. In <i>Inveja e gratidão e outros trabalhos</i>. Rio de Janeiro: Imago. (Obra original de 1955)","Dolto, F. <i>Tudo é linguagem</i>. São Paulo: Martins Fontes. (Obra original de 1987) · Sabino, F. <i>O menino no espelho</i>. Rio de Janeiro: Record. (Obra original de 1982)")
R("<p>A caixa vira casa, carro, nave, esconderijo. Não tem botão, não tem bateria, não tem tela. Tem só o que a criança põe nela.</p>","""<p>A caixa vira casa, carro, nave, esconderijo. Não tem botão, não tem bateria, não tem tela. Tem só o que a criança põe nela.</p>
        <p>O escritor francês Roland Barthes reparou nisso em um texto curto de 1957, chamado “Brinquedos”. Ele observava que muitos brinquedos já chegam prontos: imitam o mundo dos adultos em miniatura e deixam para a criança o papel de quem usa. Um simples jogo de blocos, ao contrário, faz dela alguém que cria. A caixa de papelão pertence a essa segunda família. Ela não explica o que é. Pergunta.</p>
        <p>Lygia Bojunga imaginou um esconderijo parecido. Em “A bolsa amarela”, a menina Raquel guarda dentro de uma bolsa três vontades que cresciam demais: a de crescer, a de ter nascido menino e a de escrever. Toda criança precisa de um lugar assim, onde as vontades caibam sem que ninguém ria delas. Às vezes, esse lugar é um caderno. Às vezes, é uma caixa com uma janela recortada, e um aviso de “não entre” que quer dizer “venha”.</p>""")
a=t.index('São Paulo, 15 de janeiro de 2027');b=t.index('<p class="rf-ref">',a)
t=t[:b]+'<p class="rf-ref">Referências: Barthes, R. Brinquedos. In <i>Mitologias</i>. (Obra original de 1957) · Bojunga, L. <i>A bolsa amarela</i>. (Obra original de 1976)</p>\n      '+t[b:]
x=t.rfind('<p class="rf-teaser" id="rf-teaser"></p>')
if t.count('<p class="rf-teaser" id="rf-teaser"></p>')>1:t=t[:x]+'<p class="rf-teaser"></p>'+t[x+len('<p class="rf-teaser" id="rf-teaser"></p>'):]
open(p,"w").write(t)
