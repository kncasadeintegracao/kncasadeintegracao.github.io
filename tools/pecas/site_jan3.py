# Textos do site da semana 18 a 24/1/2027
import re,sys
p=sys.argv[1];t=open(p).read()
S={"sp-seg":("18/1 · São Paulo corre. Seu peito também?","A cidade de Georg Simmel e a pressa de Maria Rita Kehl."),"sp-segr":("18/1 · Trânsito parado? Respire comigo.","O engarrafamento de Julio Cortázar e a resposta de relaxamento de Herbert Benson."),"sp-ter":("19/1 · 5 pausas que cabem no caminho","A borboleta de Rubem Braga, a atenção larga de Marion Milner e cinco minutos a mais."),"sp-qua":("20/1 · “Pânico” vem de um deus meio bode","O mito de Pã e o detector de fumaça de Randolph Nesse."),"kh-sampa":("21/1 · A Kitty passeia por Sampa","Kathy interpreta com Jacques Lacan e Montaigne."),"sp-qui":("21/1 · 4 luzes do painel que pedem parada","A ansiedade no corpo, com Walter Cannon e Kierkegaard."),"sp-sex":("22/1 · São Paulo também é quintal","O banco de James Gibson e o passeio de Baudelaire."),"sp-dom":("24/1 · Próxima estação: respiro","Um mapa de pausas, com um dia comum de Virginia Woolf.")}
for k,(a,b) in S.items():
    t,n=re.subn(r'(data-agendado="serie-%s">)<b>.*?</b><br>.*?( <!--IG:)'%k,lambda m:f"{m[1]}<b>{a}</b><br>{b}{m[2]}",t);assert n==1,k
def R(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]);t=t.replace(a,b)
R("A Kitty puxa a guia, cheira todos os postes… e, quando cansa, deita na grama sem culpa nenhuma. Pausa também é cuidado. E, quando a ansiedade não passa, é hora de conversar com alguém.","""Montaigne escreveu, nos “Ensaios”: “Quando danço, danço; quando durmo, durmo.” Parece pouco, e é dificílimo. A Kitty nunca leu, mas pratica: puxa a guia, cheira todos os postes e, quando cansa, deita na grama sem culpa nenhuma.</p>
        <p>Pausa também é cuidado. E, quando a ansiedade não passa, aperta o peito ou tira o sono, é hora de conversar com alguém.""")
R("Rio de Janeiro: Zahar. (Seminário de 1962-1963)","Rio de Janeiro: Zahar. (Seminário de 1962-1963) · Montaigne, M. de. <i>Ensaios</i>, livro III, “Da experiência”. (Obra original de 1588)")
i=t.index("<h3>O banco da praça");a=t.index("<p>A cidade não vai parar por isso.",i)
N=["A psicóloga Ecléa Bosi passou anos ouvindo velhos moradores de São Paulo. Em “Memória e sociedade”, eles contam a cidade a partir do que viveram: a casa, a calçada, o trabalho, a rua onde se brincava. A memória, ali, tem endereço. Quem senta em uma praça sem pressa ganha um pouco dessa cidade de dentro, que nenhum mapa mostra.","Zélia Gattai fez o mesmo em “Anarquistas, graças a Deus”. A São Paulo da infância dela cabia na Alameda Santos, com a oficina do pai, os vizinhos e a rua como extensão da casa.","O psicanalista Christian Dunker lembra que fomos, aos poucos, trocando a rua pelo muro. O condomínio promete sossego e, sem querer, ensina a desconfiar de quem está do lado de fora. O banco da praça faz o caminho contrário: qualquer um pode sentar. Ele não pede senha, não tem síndico e aceita até quem chegou só para olhar o movimento."]
t=t[:a]+"".join(f"<p>{x}</p>\n        " for x in N)+t[a:]
a=t.index("São Paulo, 22 de janeiro de 2027",i);b=t.index('<p class="rf-ref">',a)
t=t[:b]+'<p class="rf-ref">Referências: Bosi, E. <i>Memória e sociedade: lembranças de velhos</i>. (Obra original de 1979) · Dunker, C. I. L. (2015). <i>Mal-estar, sofrimento e sintoma: uma psicopatologia do Brasil entre muros</i>. São Paulo: Boitempo · Gattai, Z. <i>Anarquistas, graças a Deus</i>. (Obra original de 1979)</p>\n      '+t[b:]
open(p,"w").write(t)
