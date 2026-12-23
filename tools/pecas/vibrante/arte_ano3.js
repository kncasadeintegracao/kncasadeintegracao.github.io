// Semana 4–10/1/2027: porta (a KN voltou), cha (primeira conversa), prancheta (avaliação).
ARTS.porta=function(t){const u=t%8,o=ez((u-.6)/1.6);let s=halo(540,390,330,t)+sh(540,700,300);
 s+=re(330,110,420,590,20,M)+re(350,130,380,570,12,'#FFE7A8');
 for(let k=0;k<7;k++){const a=-PI/2+(k-3)*.22,q=(t*.5+k*.13)%1;s+=li(`M540 690L${540+700*C(a)*(.4+q*.2)} ${690+700*S(a)*(.4+q*.2)}`,O,10,`opacity="${.12+.12*S(t*2+k)}"`)}
 const w=380*(1-.78*o);s+=`<g>`+re(350,130,w,570,10,V)+(w>60?re(380,170,Math.max(0,w-60),220,8,T,'opacity=".35"')+re(380,430,Math.max(0,w-60),220,8,T,'opacity=".35"')+ci(350+w-30,420,13,O):'')+`</g>`;
 s+=g(540,720,1,0,re(-200,-24,400,48,24,R)+`<text x="0" y="12" text-anchor="middle" style="font:800 30px MS;letter-spacing:4px" fill="${W}">BEM-VINDO</text>`);
 for(let i=0;i<5;i++){const q=cl((u-2-i*.25)/2.2);if(q>0&&q<1)s+=heart(540+(i-2)*60*q*2,500-300*q,2.2,[R,K,O,V,W][i],0,1-q)}
 return s+[[170,200],[920,230],[190,600],[900,600]].map(([x,y],k)=>spark(x,y,2.4+S(t*2+k),[O,R,V,O][k])).join('')};
ARTS.cha=function(t){let s=halo(540,400,330,t)+sh(540,690,330)+re(150,640,780,40,20,'#C9A27E')+re(150,640,780,14,7,'#E0BE98');
 s+=cup(370,640,V,1)+cup(720,640,R,-1)+heart(370,560,2.6,W)+heart(720,560,2.6,W);
 for(let k=0;k<2;k++){const x=k?720:370;s+=li(`M${x-20} 500C${x-50+12*S(t*2+k)} 450 ${x+10} 420 ${x-20+10*S(t*2.4)} 370`,W,9,'opacity=".85"')+li(`M${x+25} 500C${x-5} 450 ${x+55+10*S(t*1.8+k)} 420 ${x+25} 380`,W,7,'opacity=".7"')}
 const u=t%6,b=(x,y,c,d,flip)=>{const q=pop(u,d);return q>0?g(x,y,q,0,pa(`M-110 -60H110Q130 -60 130 -40V20Q130 40 110 40H${flip?-30:30}L${flip?-60:60} 76L${flip?10:-10} 40H-110Q-130 40 -130 20V-40Q-130 -60 -110 -60Z`,c)+[-50,0,50].map((xx,i)=>ci(xx,-10,12,W,`opacity="${.5+.5*S(t*5+i)}"`)).join('')):''};
 s+=b(330,190,T,.4,false)+b(760,260,O,1.4,true);return s};
ARTS.prancheta=function(t){let s=halo(540,390,330,t)+sh(540,710,250)+dust(t,10,3);const u=t%8;
 s+=g(540,400,1,3,re(-230,-300,460,600,30,'#B9855A')+re(-200,-260,400,540,16,W)+re(-90,-320,180,70,20,M)+ci(0,-300,14,'#B9855A')+
 [0,1,2,3].map(i=>{const y=-170+i*115,q=cl((u-.6-i*.9)/.5);return ci(-130,y,30,[V,O,R,K][i])+li(`M-145 ${y}L-132 ${y+14}L-110 ${y-14}`,W,9,`stroke-dasharray="60" stroke-dashoffset="${60*(1-q)}"`)+li(`M-70 ${y}H${-70+230*ez(q)}`,'#D9CBB8',14)}).join(''));
 const a=t*.9;s+=g(800+30*S(a),300+24*C(a*1.3),1,-30,ci(0,0,80,'none',`stroke="${T}" stroke-width="22"`)+ci(0,0,70,L,'opacity=".35"')+re(-14,80,28,120,12,T)+pa('M-30 -30Q-20 -50 0 -54','none',`stroke="${W}" stroke-width="10" stroke-linecap="round"`));
 s+=g(250,560,1.6,t*12,pa('M-20 -20H-6A8 8 0 1 1 6 -20H20V-6A8 8 0 1 0 20 6V20H-20Z',O))+g(250,170,1.2,-t*10,pa('M-20 -20H-6A8 8 0 1 1 6 -20H20V-6A8 8 0 1 0 20 6V20H-20Z',R));
 return s};
