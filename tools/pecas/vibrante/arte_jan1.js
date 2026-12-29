;const P2='#F06A8E',VD='#2F8F5B',AZ='#7FD0CF',ceu=(t)=>ci(850,170,70,O)+ci(850,170,94+5*S(t*2),O,'opacity=".22"');
const nuv=(x,y,k,f=W,r='')=>g(x,y,k,0,ci(0,0,56,f)+ci(62,14,44,f)+ci(-60,16,42,f)+re(-100,10,204,48,24,f)+r);
const gente=(x,y,k,c,pele,cab,t,ph=0)=>g(x,y+4*S(t*2+ph),k,2*S(t*1.6+ph),pa('M-62 0V-90Q-62 -150 0 -150Q62 -150 62 -90V0Z',c)+ci(0,-200,56,pele)+pa('M-60 -196A60 60 0 0 1 60 -196Q30 -236 0 -232Q-34 -230 -60 -196Z',cab)+olho(-19,-196,t,.5,ph)+olho(19,-196,t,.5,ph)+li('M-14 -176Q0 -162 14 -176',M,5));
ARTS.casaacorda=function(t){ // a casa acorda e se espreguiça
 const e=1+.03*S(t*1.8);let s=halo(540,390,340,t)+sh(540,706,260);
 s+=`<g transform="translate(540 700) scale(${2-e} ${e}) translate(-540 -700)">`+re(320,340,440,360,18,V)+pa('M270 360L540 130L810 360Z',R)+li('M270 360L540 130L810 360','#C23E20',14)+re(660,160,56,120,6,M);
 const ab=.12+.88*cl((S(t*.9)+.9)/1.2);[[430],[650]].forEach(([x])=>s+=re(x-58,410,116,100,16,W)+ci(x,462,26*Math.min(1,ab+.3),M)+ci(x+8,454,8,W)+re(x-58,410,116,100*(1-ab),12,'#127A73')+li(`M${x-58} ${410+100*(1-ab)}H${x+58}`,M,6));
 s+=pa(`M490 700V610Q490 560 540 560T590 610V700Z`,O)+ci(572,640,7,M)+ci(376,560,20,K)+ci(704,560,20,K)+li('M470 536Q540 566 610 536',M,9)+'</g>';
 s+=li(`M322 470Q220 ${430-40*S(t*1.8)} ${190} ${330-50*S(t*1.8)}`,'#127A73',22)+li(`M758 470Q860 ${430-40*S(t*1.8)} ${890} ${330-50*S(t*1.8)}`,'#127A73',22);
 for(let i=0;i<4;i++){const u=(t*.35+i/4)%1;s+=ci(688+26*S(u*5),150-u*110,12+u*20,W,`opacity="${.8*S(u*PI)}"`)}return s};
ARTS.anfora=function(t){ // ânfora grega que faz alongamento
 const w=S(t*1.6);let s=halo(540,390,340,t)+sh(540,706,170);
 s+=`<g transform="rotate(${4*w} 540 700)">`+li('M440 230Q300 230 340 390Q356 440 410 450',R,30)+li('M640 230Q780 230 740 390Q724 440 670 450',R,30)+pa('M470 130H610L596 250Q740 330 700 500Q672 620 600 660L620 700H460L480 660Q408 620 380 500Q340 330 484 250Z',R)+re(452,112,176,34,14,M)+pa('M372 440H708Q712 500 690 540H390Q368 500 372 440Z',M);
 for(let i=0;i<6;i++)s+=li(`M${402+i*50} 524V468H${436+i*50}V506H${418+i*50}V488`,O,7);
 s+=rosto(540,350,t,1)+pa('M458 268Q540 300 622 268','none',`stroke="${M}" stroke-width="10"`);for(let i=0;i<5;i++)s+=pa(`M${440+i*50} ${636-6*(i%2)}q12 -34 24 0q-12 16 -24 0Z`,O);s+='</g>';
 [-1,1].forEach(d=>{s+=li(`M${540+d*330} 690Q${540+d*400} 520 ${540+d*330} 360`,VD,10);for(let i=0;i<5;i++)s+=g(540+d*(350+22*S(i*.8)),650-i*62,1,d*(40+8*S(t*2+i)),`<ellipse cx="${d*24}" cy="0" rx="34" ry="14" fill="${VD}"/>`)});return s};
ARTS.laranja=function(t){ // as duas metades da laranja de Machado
 const a=36+30*(.5+.5*S(t*1.2));let s=halo(540,390,340,t)+sh(540,690,290);
 const met=(d,ph)=>{const gx=d<0?-1:1;let q=pa('M0 -210A210 210 0 0 0 0 210Z',G)+pa('M0 -180A180 180 0 0 0 0 180Z','#FFE0A3')+pa('M-8 -164A164 164 0 0 0 -8 164Z',O);[-54,-18,18,54].forEach(r=>q+=li(`M-10 0L${-160*C(r*PI/180)} ${160*S(r*PI/180)}`,'#FFE0A3',8));return `<g transform="scale(${d<0?1:-1} 1)">`+q+'</g>'+olho(gx*92-24,-30,t,.95,ph)+olho(gx*92+24,-30,t,.95,ph)+li(`M${gx*92-22} 18Q${gx*92} ${44} ${gx*92+22} 18`,M,9)+ci(gx*92-58,12,13,R,'opacity=".5"')+ci(gx*92+58,12,13,R,'opacity=".5"')};
 s+=g(540-a,440,1,-8-3*S(t*2),met(-1,0))+g(540+a,440,1,8+3*S(t*2),met(1,1));
 s+=li('M540 214Q536 170 556 138',M,14)+pa('M556 150Q610 90 680 120Q640 184 556 150Z',VD);
 const u=(t%3)/3;s+=li(`M290 ${330}q-60 -40 -110 ${-30-10*S(t*3)}`,W,8,'stroke-dasharray="4 22"')+heart(160,280+8*S(t*2),6,W)+li(`M790 330q60 -40 110 ${-30-10*S(t*3)}`,W,8,'stroke-dasharray="4 22"')+star(925,275+8*S(t*2+1),5,W);
 for(let i=0;i<5;i++){const v=(t*.5+i/5)%1;s+=g(500+i*20,470+v*200,1,0,pa('M0 -14Q12 6 0 12Q-12 6 0 -14Z',G),`opacity="${S(v*PI)}"`)}return s};
ARTS.cadeira=function(t){ // poltrona reservada para a alma de dentro
 let s=halo(540,390,340,t)+sh(540,712,300);s+=re(330,640,30,70,8,M)+re(720,640,30,70,8,M)+pa('M340 300Q340 170 540 170T740 300V560H340Z',FRB)+re(280,410,110,250,50,'#7E173A')+re(690,410,110,250,50,'#7E173A')+re(330,520,420,130,36,FRB);
 for(let i=0;i<3;i++)for(let j=0;j<2;j++)s+=ci(430+i*110,270+j*90,9,'#7E173A');
 s+=g(540,500,1,3*S(t*1.8),re(-120,-78,240,156,26,O)+heart(0,-2,7,R));
 s+=li('M480 186L540 100L600 186',M,6)+g(540,188,1,5*S(t*2),re(-126,-4,252,74,14,W)+txt(0,46,38,M,'reservado'));
 s+=li('M900 712V330',M,14)+pa('M820 330H980L940 210H860Z',O)+pa('M826 334H974L1060 700H740Z',O,`opacity="${.16+.06*S(t*2)}"`)+sh(900,714,60);
 s+=re(120,560,130,16,8,M)+li('M185 576V712',M,14)+g(180,556,.9,0,pa('M-44 -76H44L34 0H-34Z',T)+li('M44 -60C78 -62 78 -22 38 -26',T,10));for(let i=0;i<2;i++){const u=(t*.4+i/2)%1;s+=li(`M${168+i*26} ${470-u*50}q10 -14 0 -28t0 -28`,W,7,`opacity="${S(u*PI)}"`)}return s};
ARTS.cacto=function(t){ // cacto que ganhou cachecol
 const w=S(t*1.7);let s=halo(540,390,340,t)+sh(540,712,190);s+=pa('M400 560H680L650 712H430Z',R)+re(384,536,312,50,18,'#C23E20');
 s+=`<g transform="rotate(${3*w} 540 560)">`+li('M420 430H350Q330 430 330 400V330',VD,64)+li('M660 390H730Q750 390 750 360V280',VD,64)+re(420,130,240,420,120,VD);[[470,210],[610,240],[460,470],[620,480],[540,170],[330,350],[750,310]].forEach(([x,y])=>s+=li(`M${x-10} ${y-10}L${x+10} ${y+10}M${x+10} ${y-10}L${x-10} ${y+10}`,W,5));
 s+=rosto(540,300,t,1.05)+re(410,392,260,52,26,O)+pa(`M600 420Q${640+16*w} 480 ${620+26*w} 540L${570+26*w} 536Q580 480 556 426Z`,O)+li(`M430 406H650`,R,8)+g(540,128,1,8*w,[0,72,144,216,288].map(a=>ci(26*C(a*PI/180),26*S(a*PI/180),20,P2)).join('')+ci(0,0,16,O))+'</g>';
 for(let i=0;i<5;i++){const u=(t*.4+i/5)%1;s+=heart([240,820,300,880,200][i]+16*S(t+i),620-u*380,4+i%3,[R,K,O][i%3],10*S(t+i),S(u*PI))}return s};
ARTS.camaleao=function(t){ // camaleão que se aceita e muda de cor
 const cs=[[47,143,91],[255,175,46],[240,106,142],[244,135,43]],u=(t*.5)%4,i=Math.floor(u),f=u-i,a=cs[i],b=cs[(i+1)%4],k=cl((f-.5)*2),col=`rgb(${a.map((v,j)=>Math.round(v+(b[j]-v)*k)).join(',')})`;
 let s=halo(540,380,340,t)+li('M-200 600Q300 560 620 600T1160 570',M,34);for(let i=0;i<4;i++)s+=g([170,360,800,960][i],586-6*(i%2),1,[-30,20,-20,30][i]+6*S(t*2+i),pa('M0 0Q-30 -60 0 -100Q30 -60 0 0Z',VD));
 s+=li(`M330 500Q200 520 210 410Q222 330 300 344Q356 360 340 412Q322 446 288 430`,col,40)+pa('M300 520Q320 330 520 310Q640 300 700 350Q820 330 850 420Q856 490 760 510Q640 580 420 570Q310 570 300 520Z',col);
 s+=[0,1,2,3,4,5].map(i=>pa(`M${380+i*50} ${352-20*S((i+1)*.6)}l24 -40l24 34Z`,col)).join('')+[0,1,2,3].map(i=>ci(420+i*66,440+18*(i%2),16,W,'opacity=".4"')).join('')+li('M450 560L436 600M610 550L626 596',col,30);
 s+=ci(752,396,48,W)+ci(752+14*S(t*1.4),396+10*C(t*1.4),20,M)+ci(758+14*S(t*1.4),390+10*C(t*1.4),6,W)+li('M770 468Q812 474 842 440',M,9)+ci(716,462,16,K);
 const z=(t%4)/4,fx=920+30*S(t*2),fy=250+30*C(t*1.6);s+=g(fx,fy,1,10*S(t*3),`<ellipse cx="-18" cy="-10" rx="${22*Math.abs(S(t*9))+6}" ry="16" fill="${O}"/><ellipse cx="18" cy="-10" rx="${22*Math.abs(S(t*9))+6}" ry="16" fill="${O}"/>`+re(-5,-22,10,40,5,M));return s};
ARTS.pipa=function(t){ // pipa que muda de caminho com o vento
 let s=nuv(((t*24+200)%1400)-150,200,1)+nuv(((t*16+900)%1400)-150,470,.8);const x=560+130*S(t*.8),y=290+50*S(t*1.3),r=14*S(t*.8+1);
 s+=li(`M${x} ${y+40}Q${x-160} 560 250 700`,W,6);
 s+=`<g transform="translate(${x} ${y}) rotate(${r})">`+pa('M0 -190L140 0L0 220L-140 0Z',O)+pa('M0 -190L140 0H0Z',R)+pa('M0 220L-140 0H0Z',P2)+li('M0 -190V220M-140 0H140',M,6)+rosto(0,30,t,.8)+li(`M0 220Q${40*S(t*2)} 290 ${50*S(t*2+1)} 350T${60*S(t*2+2)} 440`,M,6)+[0,1,2].map(i=>g((44+i*8)*S(t*2+.6+i*.7),280+i*62,1,20*S(t*2+i),pa('M0 0L-34 -20V20ZM0 0L34 -20V20Z',[V,R,W][i]))).join('')+'</g>';
 s+=pa('M-200 760V700Q240 640 560 700T1280 680V760Z',VD)+gente(236,716,.62,R,'#9C6644','#E9E4DA',t);return s};
ARTS.regador=function(t){ // regador no próprio jardim
 const a=-14+8*S(t*1.4);let s=halo(540,370,330,t);
 for(let i=0;i<16;i++){const u=(t*.9+i/16)%1;s+=li(`M${300-i%4*26-u*40} ${330+u*260}l-5 22`,AZ,8,`opacity="${1-u*.6}"`)}
 s+=`<g transform="translate(640 330) rotate(${a})">`+li('M110 -90Q230 -60 190 60Q170 110 110 110',M,24)+pa('M-120 -100H120L140 150H-140Z',T)+re(-134,-120,268,36,16,V)+li('M-128 100L-270 -40',T,40)+pa('M-318 -44L-252 -104L-232 -72L-292 -14Z',V)+rosto(0,20,t,.95)+'</g>';
 s+=pa('M-200 760V660Q300 620 600 660T1280 650V760Z',M);[[150,R],[260,O],[370,P2]].forEach(([x,c],i)=>{const h=110+30*i+14*S(t*1.2+i);s+=li(`M${x} 670V${670-h}`,VD,11)+pa(`M${x} ${640-h*.2}q34 -34 58 -10q-20 34 -58 10Z`,VD)+g(x,662-h,1,8*S(t*2+i),[0,60,120,180,240,300].map(a=>ci(28*C(a*PI/180),28*S(a*PI/180),20,c)).join('')+ci(0,0,18,W))});return s};
ARTS.porta=function(t){ // porta que recebe
 const a=.5+.5*S(t*.9),w=250*(1-.42*a);let s=halo(540,390,350,t)+re(388,110,304,600,24,M)+re(410,132,260,578,12,'#FFE0A3');s+=ci(540,420,60+20*a,O,`opacity="${.35*a}"`)+g(560,700,.8,0,gente(0,0,1.15,P2,'#C68B5E','#4E2D0C',t));
 s+=pa(`M412 134L${412+w} ${134-20*a}V${710+20*a}L412 710Z`,V)+pa(`M${440} 180L${412+w*.84} ${172-14*a}V360L440 356Z`,'#127A73')+ci(412+w*.86,430,16,O)+`<g transform="translate(${412+w*.48} 520) scale(${w/250} 1)">`+rosto(0,-10,t,.85)+'</g>';
 s+=pa('M300 710H790L830 756H260Z',R)+txt(545,748,34,W,'bem-vindo')+pa('M790 716L776 600H880L866 716Z',T);for(let i=0;i<5;i++)s+=g(828,604,1,-50+i*25+5*S(t*2+i),pa('M0 0Q-26 -80 0 -150Q26 -80 0 0Z',VD));
 s+=g(250,300,1,14*S(t*7)*cl(S(t*1.4)),pa('M-44 30Q-44 -46 0 -50Q44 -46 44 30L58 46H-58Z',O)+ci(0,54,13,M))+li('M250 250V214H330',M,10);return s};
ARTS.novelo=function(t){ // novelo que vai se desenrolando
 const r=t*40;let s=halo(540,380,330,t)+sh(420,700,190);s+=ci(420,490,200,P2)+`<g transform="rotate(${r} 420 490)">`+[0,1,2,3].map(i=>li(`M${240+i*22} ${430+i*46}Q420 ${330+i*60} ${596-i*18} ${420+i*52}`,FRB,9)).join('')+[0,1,2].map(i=>li(`M${330+i*60} 312Q${300+i*90} 490 ${340+i*60} 672`,'#FDD0C6',8)).join('')+'</g>'+rosto(420,480,t,1.05);
 let d='M600 600';for(let i=0;i<=12;i++){const x=620+i*42,k=1-i/12;d+=`Q${x-20} ${640-90*k*S(i*1.7+t)} ${x} ${650-60*k*S(i*1.3+t*1.2)}`}s+=li(d,P2,13);
 s+=g(860,300,1,6*S(t*1.6),pa('M-130 -90H130Q160 -90 160 -60V60Q160 90 130 90H-40L-90 140V90H-130Q-160 90 -160 60V-60Q-160 -90 -130 -90Z','#FDD0C6')+[0,1,2].map(i=>ci(-60+i*60,0,16+4*S(t*4-i),[R,O,V][i])).join(''));return s};
ARTS.guardachuva=function(t){ // dois embaixo do mesmo guarda-chuva
 let s=nuv(300+20*S(t*.6),110,1.1,'#D9E6E4')+nuv(780+20*S(t*.6+1),130,1.2,'#D9E6E4');for(let i=0;i<34;i++){const u=(t*1.1+i*.381)%1,x=(i*137)%1080,y=170+u*560,dentro=x>270&&x<810&&y>330;if(!dentro)s+=li(`M${x} ${y}l-6 26`,AZ,7,`opacity="${.9*(1-u*.4)}"`)}
 s+=sh(540,716,220)+gente(440,712,1.35,O,'#C68B5E','#E9E4DA',t)+gente(640,712,1.35,V,'#8A5A3B','#4E2D0C',t,1);
 s+=`<g transform="rotate(${2.5*S(t*1.5)} 540 700)">`+li('M540 300V640Q540 670 566 664',M,14)+pa('M250 350Q270 150 540 140Q810 150 830 350Q780 310 734 350Q686 310 638 350Q590 310 540 350Q490 310 442 350Q394 310 346 350Q300 310 250 350Z',R)+pa('M442 350Q440 190 540 140Q640 190 638 350Q590 310 540 350Q490 310 442 350Z','#F28A3C')+li('M540 140V112',M,12)+'</g>';return s};
ARTS.placa=function(t){ // placa de caminhos combinados
 let s=ceu(t)+pa('M-200 760V640Q260 560 560 630T1280 600V760Z',VD)+pa('M470 760Q520 680 500 640Q600 680 640 760Z','#EAD8C4');s+=re(524,130,32,560,10,M);
 [[-1,190,R,'psicoterapia'],[1,320,O,'avaliação'],[-1,450,P2,'orientação']].forEach(([d,y,c,x],i)=>{const r=2.5*S(t*1.8+i);s+=g(540,y,1,r,pa(d>0?'M-60 -50H290L346 0L290 50H-60Z':'M60 -50H-290L-346 0L-290 50H60Z',c)+txt(d*120,17,48,c==O?M:W,x))});
 const x=540+6*S(t);s+=g(570,108,1,4*S(t*3),pa('M-44 0Q-30 -50 24 -40Q64 -34 60 0Q20 22 -44 0Z',W)+pa('M60 -20L92 -12L60 -4Z',O)+olho(38,-22,t,.5)+pa(`M-20 -10Q0 ${-34+10*S(t*5)} 20 -8Q0 10 -20 -10Z`,W,'opacity=".6"'));
 [140,250,860,960].forEach((x,i)=>s+=li(`M${x} 690V${640}`,'#1D6B40',8)+ci(x,630,18,[O,W,P2,O][i])+ci(x,630,7,R));return s};
ARTS.balao=function(t){ // conversa com a Kika
 let s=halo(540,390,340,t)+sh(540,712,170);s+=re(380,110,320,600,46,M)+re(398,136,284,548,30,W)+re(490,120,100,14,7,'#7A5230');const u=(t%6);
 [[420,170,170,V,0],[500,280,160,O,1],[420,390,200,P2,2],[540,500,120,V,3]].forEach(([x,y,w,c,i])=>{const q=.25+.75*cl((u-i*.7)*3);s+=g(x+w/2,y+40,u>5.4?1:q,0,re(-w/2,-40,w,80,30,c)+li(`M${-w/2+30} -12H${w/2-34}M${-w/2+30} 14H${w/2-64}`,W,9))});
 s+=ci(446,634,28,R)+li('M434 634L444 646L460 622',W,8)+li('M490 634H650',B,22);
 [[180,250,R],[900,300,V],[210,540,O],[880,580,P2]].forEach(([x,y,c],i)=>s+=g(x,y+14*S(t*1.8+i),1,8*S(t*1.4+i),pa('M-70 -46H70Q90 -46 90 -26V26Q90 46 70 46H-20L-50 80V46H-70Q-90 46 -90 26V-26Q-90 -46 -70 -46Z',c)+(i%2?heart(0,2,3.6,W):txt(0,24,66,W,'?'))));return s};
ARTS.lagarta=function(t){ // a lagarta que faz perguntas
 let s=halo(540,360,340,t)+li('M-200 640Q300 700 640 640T1160 600',VD,40)+pa('M520 650Q760 520 1010 600Q820 730 520 650Z','#3FAE73')+li('M530 648Q760 610 1000 602',VD,8);
 for(let i=0;i<6;i++){const x=250+i*78,y=590-46*Math.abs(S(t*2.2-i*.7))-i*8;s+=ci(x,y,62,[V,O,P2,V,O,P2][i])+li(`M${x-14} ${y+56}v22M${x+14} ${y+56}v22`,M,9)}
 const y=430+10*S(t*2.2);s+=li(`M680 ${y-80}Q660 ${y-160} 620 ${y-176}M760 ${y-80}Q790 ${y-160} 826 ${y-170}`,M,10)+ci(620,y-178,16,R)+ci(828,y-172,16,R)+ci(720,y,108,'#8CCB5E')+rosto(720,y-14,t,1.15)+ci(680,y-14,34,'none',`stroke="${M}" stroke-width="7"`)+ci(766,y-14,34,'none',`stroke="${M}" stroke-width="7"`)+li(`M714 ${y-16}H732`,M,7);
 for(let i=0;i<3;i++){const u=(t*.3+i/3)%1;s+=g(470-i*110+20*S(t+i),380-u*220,.7+u*.6,14*S(t*2+i),txt(0,30,110,[R,O,W][i],'?'),`opacity="${S(u*PI)}"`)}return s};
ARTS.espelhinho=function(t){ // chá com espelho que não responde
 let s=halo(540,390,340,t)+sh(540,712,180);s+=li('M540 560V680',M,30)+re(420,676,240,34,17,M)+`<ellipse cx="540" cy="350" rx="200" ry="240" fill="${O}"/><ellipse cx="540" cy="350" rx="166" ry="206" fill="${AZ}"/>`+li('M430 280Q470 190 550 180',W,14,'opacity=".8"');
 const u=(t*.6)%3,k=Math.floor(u),f=S((u-k)*PI);s+=g(540,365,.7+.5*f,8*S(t*2),[star(0,0,11,R),txt(0,70,220,FRB,'?'),heart(0,0,13,R)][k],`opacity="${cl(f*2)}"`);
 for(let i=0;i<8;i++){const a=i*PI/4+t*.2;s+=ci(540+228*C(a),350+268*S(a),13,[R,W][i%2])}return s};
ARTS.quebracabeca=function(t){ // peças que se encaixam
 const pc=(c)=>pa('M-90 -90H-24Q-40 -140 0 -140T24 -90H90V-24Q140 -40 140 0T90 24V90H-90Z',c),q=(.5+.5*S(t*1.1));let s=halo(540,390,340,t);
 [[-1,-1,V,0],[1,-1,O,90],[1,1,R,180],[-1,1,P2,270]].forEach(([a,b,c,r],i)=>s+=g(540+a*(92+46*q),390+b*(92+46*q),1,r+6*q*S(t*2+i),pc(c)));
 [[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([a,b],i)=>{const x=540+a*(92+46*q),y=390+b*(92+46*q);s+=[olho(x-20,y,t,.7,i)+olho(x+20,y,t,.7,i),heart(x,y,5,W),spark(x,y,5,W),li(`M${x-24} ${y}Q${x} ${y+28} ${x+24} ${y}`,W,10)][i]});return s};
ARTS.botaoflor=function(t){ // o que está para florescer
 const u=.5+.5*S(t*.9-1.4);let s=halo(540,380,340,t)+pa('M390 590H690L660 716H420Z',R)+re(374,566,332,46,16,'#C23E20')+li(`M540 580Q${530+12*S(t)} 460 540 340`,VD,18)+pa(`M540 520Q640 440 700 490Q650 560 540 520Z`,VD)+pa(`M540 470Q440 400 380 450Q430 510 540 470Z`,VD);
 for(let i=0;i<9;i++){const a=(-90+(i-4)*(8+32*u))*PI/180;s+=g(540,340,1,a*180/PI+90,`<ellipse cx="0" cy="${-84-26*u}" rx="${34+8*u}" ry="${88+14*u}" fill="${i%2?P2:O}"/>`)}
 s+=ci(540,340,30+36*u,M)+(u>.35?`<g opacity="${cl((u-.35)*4)}">`+li('M518 350Q540 372 562 350',W,8)+ci(520,330,7,W)+ci(560,330,7,W)+'</g>':'');
 [[200,280,R],[880,240,V]].forEach(([x,y,c],i)=>s+=g(x+30*S(t+i),y+24*C(t*1.3+i),1,0,`<ellipse cx="-20" cy="0" rx="${24*Math.abs(S(t*8+i))+6}" ry="22" fill="${c}"/><ellipse cx="20" cy="0" rx="${24*Math.abs(S(t*8+i))+6}" ry="22" fill="${c}"/>`+re(-5,-20,10,42,5,M)));return s};
ARTS.boia=function(t){ // a boia que chega
 let s=ceu(t);const o=(y,c,v,a)=>{let d=`M-200 800V${y}`;for(let x=-200;x<=1280;x+=40)d+=`L${x} ${(y+a*S(x/110+t*v)).toFixed(1)}`;return pa(d+'V800Z',c)};s+=o(430,'#127A73',1.1,18);const y=450+16*S(t*1.5),r=6*S(t*1.5+1);
 s+=`<g transform="translate(540 ${y}) rotate(${r})">`+ci(0,0,190,W)+[0,90,180,270].map(a=>`<g transform="rotate(${a+45})">`+pa('M-52 -183A190 190 0 0 1 52 -183L26 -92A96 96 0 0 0 -26 -92Z',R)+'</g>').join('')+ci(0,0,94,V)+ci(0,0,190,'none',`stroke="${M}" stroke-width="7" stroke-dasharray="70 80"`)+heart(0,6,9+.8*S(t*3),O)+'</g>';
 s+=li(`M700 ${y-80}Q860 ${y-190} 1290 ${y-170}`,M,10);s+=o(560,V,-1.3,16)+o(640,T,1.6,14);return s};
ARTS.luaacordada=function(t){ // lua que não dorme
 let s='';[[160,170],[300,90],[840,130],[930,300],[210,420],[760,560],[420,620]].forEach(([x,y],i)=>s+=spark(x,y,2.4+1.4*S(t*2+i),W));const w=6*S(t*1.2);
 s+=g(540,350,1,w,pa('M70 -230A236 236 0 1 0 210 130A190 190 0 0 1 70 -230Z',O)+olho(-86,-10,t,1.15)+olho(-6,4,t,1.15)+li('M-120 -52L-74 -60M-22 -46L24 -30',M,9)+li('M-76 76Q-50 62 -20 80',M,10)+ci(-126,44,18,G,'opacity=".6"'));
 s+=g(840,430,1,0,ci(0,0,88,W)+ci(0,0,88,'none',`stroke="${P2}" stroke-width="16"`)+li('M0 0V-50',M,10)+li(`M0 0L${36*C(t*.6)} ${36*S(t*.6)}`,R,10)+ci(0,0,9,M));s+=nuv(260,560,1,'#127A73');return s};
ARTS.nuvemzinha=function(t){ // nuvem que acompanha e alguém que chega
 let s=sh(540,712,330);const x=400;s+=gente(x,708,1.5,V,'#C68B5E','#4E2D0C',t);const cx=x+10*S(t);s+=nuv(cx,210,1.35,'#B9CFCC')+[0,1,2,3,4].map(i=>{const u=(t*.8+i/5)%1;return li(`M${cx-80+i*40} ${300+u*70}l-4 18`,AZ,7,`opacity="${1-u}"`)}).join('');
 const k=.5+.5*S(t*.8);s+=gente(760-50*k,708,1.4,O,'#8A5A3B','#E9E4DA',t,1.3);s+=ci(850,190,60,O)+ci(850,190,84+6*S(t*2),O,'opacity=".25"')+heart(570,470,6+S(t*3),R);return s};
ARTS.vitrola=function(t){ // disco parado, à espera da música
 let s=halo(540,390,350,t)+sh(540,716,300);s+=re(250,470,580,220,34,G)+re(250,470,580,50,24,'#C96A1C')+rosto(540,590,t,1);const v=S(t*.7)>0?1:.15;
 s+=`<g transform="translate(500 400) scale(1 .42)">`+ci(0,0,220,M)+[180,140,100].map(r=>ci(0,0,r,'none','stroke="#7A5230" stroke-width="6"')).join('')+`<g transform="rotate(${t*60*v})">`+ci(0,0,64,R)+ci(0,-34,12,W)+'</g></g>';
 s+=li('M770 440V360L620 390',W,16)+ci(770,440,26,W);for(let i=0;i<4;i++){const u=(t*.3+i/4)%1;s+=g(330+i*140+20*S(t+i),320-u*230,1,12*S(t*2+i),txt(0,0,80,[R,V,W,P2][i],i%2?'♪':'♫'),`opacity="${.8*S(u*PI)}"`)}return s};
ARTS.ponte=function(t){ // duas ilhas e uma ponte
 let s=ceu(t)+pa('M-200 800V520H1280V800Z',V);for(let i=0;i<6;i++)s+=li(`M${((i*220+t*26)%1320)-120} ${580+(i%3)*56}q30 -14 60 0t60 0`,AZ,7);
 s+=pa('M-200 560Q120 440 330 560Q200 620 -200 600Z',O)+pa('M750 560Q940 440 1280 540V600Q900 620 750 560Z',O)+li(`M260 530Q540 ${650+10*S(t*2)} 820 530`,M,16)+li(`M260 440Q540 ${550+10*S(t*2)} 820 440`,M,8);for(let i=1;i<10;i++){const u=i/10,x=260+560*u,y=530+4*u*(1-u)*(60+5*S(t*2));s+=li(`M${x} ${y}V${y-88}`,M,7)}
 const w=.5+.5*S(t*.8),px=q=>530+4*q*(1-q)*(60+5*S(t*2)),q1=.14+.28*w,q2=.86-.28*w;s+=gente(260+560*q1,px(q1),.72,R,'#C68B5E','#4E2D0C',t)+gente(260+560*q2,px(q2),.72,P2,'#8A5A3B','#E9E4DA',t,1);
 const pal=(x,y)=>li(`M${x} ${y}Q${x+14} ${y-90} ${x-4} ${y-190}`,M,18)+[-150,-110,-60,-20,20].map((a,i)=>g(x-4,y-190,1,a+6*S(t*1.6+i),pa('M0 0Q60 -40 130 10Q60 14 0 0Z',VD))).join('');s+=pal(130,530)+pal(980,520)+heart(540,330,8+S(t*3),R);return s};
ARTS.xicaras=function(t){ // duas xícaras que conversam cedo
 let s=halo(540,390,350,t)+re(120,650,840,36,18,M);const xi=(x,c,ph)=>g(x,650,1,4*S(t*2+ph),pa('M-120 -200H120L96 0H-96Z',c)+`<ellipse cx="0" cy="-200" rx="120" ry="26" fill="#7A5230"/>`+li(ph?'M116 -150Q190 -150 180 -90Q170 -50 104 -56':'M-116 -150Q-190 -150 -180 -90Q-170 -50 -104 -56',c,20)+rosto(0,-112,t,.9,ph));
 s+=xi(380,V,0)+xi(700,R,1);for(let k=0;k<2;k++)for(let i=0;i<3;i++){const u=(t*.35+i/3)%1;s+=li(`M${350+k*320+i*30} ${420-u*90}q14 -18 0 -36t0 -36`,W,8,`opacity="${.9*S(u*PI)}"`)}s+=heart(540,300+10*S(t*2),9,O);return s};
ARTS.bolso=function(t){ // bolso cheio de pequenos cuidados
 let s=halo(540,390,350,t);[[380,O,()=>star(0,-60,9,O)],[470,R,()=>re(-34,-140,68,140,12,W)+re(-34,-140,68,34,12,R)],[570,P2,()=>[0,72,144,216,288].map(a=>ci(38*C(a*PI/180),-80+38*S(a*PI/180),26,P2)).join('')+ci(0,-80,20,O)+li('M0 -40V20',VD,10)],[680,V,()=>heart(0,-60,9,R)]].forEach(([x,,f],i)=>s+=g(x,296-14*Math.abs(S(t*2+i*.8)),1,-14+i*9+5*S(t*2+i),f()));
 s+=pa('M290 330H790V570Q790 700 540 716Q290 700 290 570Z',T)+re(270,300,540,74,20,V)+li('M314 392V566Q316 676 540 690Q764 676 766 566V392',O,8,'stroke-dasharray="22 16"')+rosto(540,510,t,1.25)+ci(540,337,17,O);return s};
ARTS.janelaceu=function(t){ // janela e nuvem com cara de bicho
 let s=re(230,80,620,560,26,W)+`<svg x="262" y="112" width="556" height="496" viewBox="262 112 556 496">`+re(262,112,556,496,8,'#8ED6D2');const x=520+70*S(t*.7),k=1.15;s+=g(x,320,k,2*S(t),ci(0,0,70,W)+ci(76,14,54,W)+ci(-70,18,50,W)+re(-116,14,240,58,28,W)+ci(120,-46,42,W)+pa('M96 -78L84 -126L120 -92Z',W)+pa('M136 -86L156 -128L160 -78Z',W)+olho(110,-46,t,.55)+olho(138,-46,t,.55)+li(`M-118 30Q-170 ${10+16*S(t*3)} -160 -30`,W,20))+ci(740,190,44,O)+'</svg>';
 s+=re(530,112,20,496,4,W)+re(262,350,556,18,4,W)+pa(`M210 70Q330 100 ${300+8*S(t*1.4)} 640H210Z`,R)+pa(`M870 70Q750 100 ${780+8*S(t*1.4+1)} 640H870Z`,R)+re(190,56,700,26,13,M)+re(200,636,680,32,14,M)+g(450,636,.8,0,pa('M-60 -80H60L46 0H-46Z',O)+[0,1,2].map(i=>g(0,-78,1,-30+i*30+5*S(t*2+i),pa('M0 0Q-20 -60 0 -110Q20 -60 0 0Z',VD))).join(''));return s};
ARTS.joaninha=function(t){ // coisas desimportantes
 let s=pa('M-200 760V600Q300 540 620 600T1280 570V760Z',VD);for(let i=0;i<12;i++){const x=i*100-10;s+=li(`M${x} 640Q${x-10+10*S(t*2+i)} 580 ${x+14*S(t*2+i)} 530`,'#3FAE73',12)}
 const x=240+((t*46)%680),y=590-34*S((x-240)/680*PI)-10*Math.abs(S(t*8));s+=li('M120 650Q540 480 980 640','#7A5230',22);s+=g(560+60*S(t*.6),470,1,4*S(t*2.4),pa('M-190 60A190 170 0 0 1 190 60Z',R)+li('M0 -110V60',M,10)+[[-100,-10],[-60,-66],[80,-50],[110,16],[-50,20],[50,26]].map(([a,b])=>ci(a,b,22,M)).join('')+pa('M150 60A74 74 0 0 1 280 20Q300 60 270 62Z',M)+olho(232,20,t,.6).replace(/#4E2D0C/g,W)+li('M240 -14Q250 -54 284 -60M214 -14Q210 -56 236 -76',M,8)+li('M-120 60v34M-30 60v36M70 60v34',M,12));
 s+=ceu(t)+[0,1,2].map(i=>g(190+i*110,250+40*S(t+i),.8+.2*i,20*S(t*1.4+i),pa('M0 -60Q40 0 0 40Q-40 0 0 -60Z',[O,P2,W][i]))).join('');return s};
ARTS.avisoporta=function(t){ // aviso de porta: um não educado
 const r=7*S(t*1.7);let s=re(250,60,580,660,30,'#127A73')+re(300,110,480,240,16,T)+re(300,470,480,250,16,T);s+=li('M700 410H790',O,34)+ci(690,410,40,O)+`<g transform="rotate(${r} 690 410)">`+pa('M600 420Q600 340 690 340T780 420V680Q780 716 744 716H636Q600 716 600 680Z',W)+ci(690,412,46,O)+txt(690,520,30,M,'volto')+txt(690,556,30,M,'já')+heart(690,622,3.6,R)+li('M640 668H740',M,7)+'</g>';
 s+=g(420,560,1,3*S(t*2),re(-150,-110,300,200,36,P2)+rosto(0,-20,t,.95))+[0,1,2].map(i=>{const u=(t*.35+i/3)%1;return g(500+u*60,440-u*110,.6+u*.7,-8,txt(0,0,70,O,'z'),`opacity="${S(u*PI)}"`)}).join('');return s};
ARTS.banco=function(t){ // banco de praça, conversa sem tela
 let s=ceu(t)+pa('M-200 760V650Q300 610 640 650T1280 630V760Z',VD)+re(150,300,40,370,14,M)+ci(170,250,140,'#3FAE73')+ci(260,310,90,'#3FAE73')+ci(90,320,90,'#3FAE73');s+=re(330,460,520,26,10,G)+re(330,510,520,26,10,G)+gente(470,620,1.35,FRB,'#C68B5E','#E9E4DA',t)+gente(690,620,1.35,O,'#8A5A3B','#E9E4DA',t,1.2)+re(310,590,560,34,12,'#C96A1C')+re(350,620,26,80,8,M)+re(804,620,26,80,8,M);
 const u=(t*.5)%1;[0,1,2].forEach(i=>s+=li(`M560 ${400-i*24}q20 -${12+i*4} 40 0`,W,7,`opacity="${.4+.6*Math.abs(S(t*3+i))}"`));s+=[0,1].map(i=>g(300+i*600+10*S(t*2+i),700,.55,0,pa('M-60 0Q-50 -50 10 -44Q54 -70 70 -40Q60 6 -10 10Z',W)+pa('M70 -44L96 -36L70 -30Z',O)+ci(50,-46,6,M))).join('');return s};
ARTS.anzol=function(t){ // pescar perguntas
 let s=ceu(t)+pa('M-200 800V470H1280V800Z',V);for(let i=0;i<5;i++)s+=li(`M${((i*260+t*24)%1340)-130} ${520+(i%3)*70}q30 -14 60 0t60 0`,AZ,7);
 s+=pa('M240 440H640L590 540H300Z',R)+re(230,424,420,26,12,'#C23E20')+gente(400,440,1.15,O,'#8A5A3B','#E9E4DA',t);const d=10*S(t*1.6);s+=li(`M440 330Q600 180 760 ${200+d}`,M,11)+li(`M760 ${200+d}V${560+d}`,W,5);
 s+=g(760,640+d,1,10*S(t*1.6),txt(0,60,230,O,'?'));for(let i=0;i<3;i++)s+=g(((i*330-t*50)%1200+1200)%1200-60,610+i*44,.8,0,pa('M-50 0Q0 -36 46 0Q0 36 -50 0ZM42 0L84 -26V26Z',[P2,G,W][i])+ci(-24,-5,5,M));return s};
ARTS.roseira=function(t){ // da pedra, a roseira
 let s=halo(540,360,330,t)+pa('M-200 760V690H1280V760Z',M)+pa('M280 700Q270 560 400 530Q520 480 640 530Q800 550 800 700Z','#9FB3B0')+li('M470 700Q500 630 560 610L540 540','#6F8784',9)+rosto(660,630,t,.85);
 const h=1;s+=li(`M540 548Q${520+10*S(t)} 420 560 330Q590 260 540 180`,VD,14)+li(`M556 380Q640 360 680 290M548 440Q450 410 420 340`,VD,11);const ro=(x,y,k,c,i)=>g(x,y,k*(1+.05*S(t*2+i)),10*S(t*1.4+i),ci(0,0,54,c)+li('M-30 6Q-20 -34 16 -26Q40 -10 20 14Q0 30 -12 10Q-14 -6 4 -6',FRB,8));s+=ro(540,170,1.25,P2,0)+ro(690,280,1,R,1)+ro(410,330,1,K,2)+[[600,350,30],[500,400,-40],[600,230,20]].map(([x,y,a])=>g(x,y,1,a,pa('M0 0Q30 -30 66 -10Q36 20 0 0Z',VD))).join('');
 for(let i=0;i<4;i++){const u=(t*.22+i/4)%1;s+=g(420+i*90+40*S(u*6),250+u*420,1,u*300,`<ellipse rx="16" ry="10" fill="${P2}"/>`,`opacity="${S(u*PI)}"`)}return s};
ARTS.gaveta=function(t){ // cômoda com perguntas guardadas
 let s=halo(540,390,350,t)+sh(540,716,280);const a=60*(.5+.5*S(t*1.1));s+=re(290,190,500,500,24,G)+re(270,170,540,44,16,'#C96A1C')+re(330,686,40,36,8,M)+re(710,686,40,36,8,M);
 s+=re(326,390,428,130,12,'#C96A1C')+ci(540,455,15,O)+re(326,540,428,130,12,'#C96A1C')+ci(540,605,15,O);
 [[400,R],[490,V],[590,P2],[680,W]].forEach(([x,c],i)=>s+=g(x,268-a*.8-14*Math.abs(S(t*2+i)),1,-12+i*8+4*S(t*2+i),re(-44,-90,88,120,12,c)+txt(0,0,76,c==W?R:W,'?')));s+=re(316-8,236+a*.25,448,134,14,'#E07A22')+rosto(532,290+a*.25,t,.85);return s};
ARTS.cartaazul=function(t){ // carta que guarda a resposta para depois
 const a=.5+.5*S(t*1.1);let s=halo(540,390,340,t)+sh(540,700,230)+pa('M270 330L540 120L810 330Z','#C96A1C');s+=g(540,430-120*a,1,2*S(t*2),re(-210,-190,420,330,16,W)+[0,1,2].map(i=>li(`M-160 ${-130+i*48}H${[150,110,20][i]}`,B,12)).join('')+txt(110,30,120,R,'?'));
 s+=pa('M270 330L540 520L810 330V650Q810 684 776 684H304Q270 684 270 650Z',G)+li('M284 676L470 480M796 676L610 480','#C96A1C',8)+rosto(540,560,t,1);
 [[170,260,O],[910,240,P2],[930,520,W]].forEach(([x,y,c],i)=>s+=g(x+22*S(t*.9+i),y+18*C(t*1.2+i),.9,20*S(t+i),pa('M-54 -34H54V34H-54Z',c)+li('M-54 -34L0 10L54 -34',M,6)));return s};
