# Textos do site da semana 25 a 31/1/2027. Uso: python3 site_jan4.py pagina_27.html
import sys,re
f=sys.argv[1];h=open(f).read()
def r(a,b):
    global h;assert h.count(a)==1,(h.count(a),a[:60]);h=h.replace(a,b)
i=h.index('<article class="card reflexao" id="rf-bilhete"');j=h.index('</article>',i);b=h[i:j]
P=["Tem mãe que esconde um bilhete na lancheira. Tem pai que desenha um coração torto no guardanapo. Tem avó que manda um beijo no bolso da mochila, junto com um casaco que ninguém pediu, em pleno janeiro.",
"O bilhete quase nunca diz algo extraordinário. “Estou pensando em você. Te busco às cinco.” A letra é apressada, o papel pega cheiro de banana. E, no entanto, no meio do recreio, entre gente nova e corredor desconhecido, ele faz um trabalho enorme: lembra a criança de que alguém guardou um lugar para ela.",
"A psicóloga Mary Ainsworth, que estudou os primeiros laços, chamou de base segura aquela pessoa de quem a gente se afasta com coragem porque sabe que pode voltar. O bebê engatinha até a porta e olha para trás. A criança maior já não olha: apalpa o papel no bolso. A base segura aprende a caber na lancheira.",
"Conta-se uma história parecida sobre Franz Kafka. Quem a contou foi Dora Diamant, sua companheira no último ano de vida. Em 1923, em um parque de Berlim, os dois encontraram uma menina aos prantos: tinha perdido a boneca. Kafka explicou que a boneca havia saído em viagem e que mandaria notícias. Sabia disso porque ela lhe escrevera uma carta. A menina quis ver. No dia seguinte, ele voltou com a carta e, por algum tempo, escreveu outras.",
"As cartas nunca foram encontradas. Gosto de pensar que cumpriram a função e seguiram caminho, como os bilhetes de lancheira, que desaparecem entre o farelo e a tampa do suco.",
"Kafka não disse à menina que era só uma boneca. Também não correu para comprar outra. Levou a falta a sério e deu a ela palavras, um dia depois do outro. É mais ou menos o que fazemos quando ajudamos alguém a suportar uma ausência: não apagamos a saudade, damos a ela um lugar para morar.",
"Na volta às aulas, há sempre quem fique do lado de fora do portão com a sensação de ter esquecido alguma coisa. Esqueceu, sim. Entrou lá dentro, de uniforme novo e tênis duro. Para esses, sugiro o mesmo remédio: peça um bilhete de volta. Pode ser um desenho. Pode vir com erro de ortografia, que é a melhor parte.",
"E, se a separação dói demais, por semanas, em quem entra ou em quem fica, vale conversar com alguém. Às vezes, o adulto também está esperando uma carta.",
"Um ótimo começo de aulas, com carinho, meu e de toda a KN Casa de Integração®."]
n=re.sub(r'(<div class="rf-texto">).*?(\n      </div>)',lambda m:m[1]+"".join(f"\n        <p>{x}</p>" for x in P)+m[2],b,count=1,flags=re.S)
R='<p class="rf-ref">© 2027';assert n.count(R)==1
n=n.replace(R,'<p class="rf-ref">Ainsworth, M. et al. <i>Patterns of attachment</i> (1978) · Episódio de Kafka e a boneca: relato de Dora Diamant (Berlim, 1923).</p>\n      '+R);h=h[:i]+n+h[j:]
r('<span>Sobre o papelzinho dobrado que acompanha o primeiro dia de aula.</span>','<span>Sobre um papelzinho dobrado, uma boneca que saiu em viagem e as cartas que ajudam a esperar.</span>')
k=h.index('kh-video-kh-escola');e=h.index('kh-antes',k);b=h[k:e]
b=re.sub(r'(QUASE!”</p>).*?(\n        <p class="ki-ass">)',lambda m:m[1]+"".join(f"\n        <p>{x}</p>" for x in[
"Todo começo mexe com a casa toda. A mochila é da criança; o frio na barriga costuma ser distribuído.",
"A psicanalista Margaret Mahler acompanhou bebês e mães para entender como alguém se torna uma pessoa separada. Viu que isso acontece em idas e voltas. A criança engatinha para longe, olha para trás, volta, encosta e parte outra vez. Ela não testa a paciência de ninguém: confere se o amor continua no lugar.",
"Quem fica também faz a sua parte. Na “Odisseia”, Ulisses volta para casa depois de vinte anos, disfarçado de mendigo. Quase ninguém o reconhece. Argos, o seu cão, já velhinho, abana o rabo na mesma hora. A Kitty nunca esperou vinte anos. Se a gente demora vinte minutos no mercado, a festa é igual.",
"Na volta às aulas, a criança precisa saber que será reconhecida na saída, seja qual for o dia que teve. “Eu volto para te buscar” é uma frase curta e enorme. Quando o choro e o medo duram semanas, vale conversar com quem entende."])+m[2],b,count=1,flags=re.S)
b=b.replace("(Obra original de 1975)","(Obra original de 1975)<br>Homero. <i>Odisseia</i>, canto XVII.");h=h[:k]+b+h[e:]
for key,t,x in(("va-sp","25/1 · 473 anos. Ainda em obras","Uma cidade que nasceu em uma escola, os sambas de Adoniran Barbosa e as oito idades de Erikson."),
("va-segr","25/1 · Quem chora mais no portão?","Mary Ainsworth, Bartolomeu Campos de Queirós e um tchau com assinatura."),
("va-ter","26/1 · Escola nova pede ensaio","Cinco dicas, com Jerome Bruner e Daniel Pennac."),
("va-qua","27/1 · E se ninguém falar comigo?","A plateia imaginária, de David Elkind, e o boné vermelho de Holden."),
("va-qui","28/1 · Só é brincadeira quando todos riem","Bullying: como reconhecer, como escutar e o que diz a lei."),
("va-sex","29/1 · A véspera salva a manhã","Uma meia fujona, o sono que ajuda a lembrar e o embrulho de Carlos Heitor Cony."),
("va-dom","31/1 · Saiu o boletim de janeiro","Para adultos: a nota “ainda”, de Carol Dweck, e o “não sei” de Szymborska.")):
    h,c=re.subn(rf'(data-agendado="serie-{key}">)<b>.*?</b><br>.*?( <!--IG:{key}-->)',lambda m:f"{m[1]}<b>{t}</b><br>{x}{m[2]}",h,flags=re.S);assert c==1,key
open(f,"w").write(h);print("ok")
