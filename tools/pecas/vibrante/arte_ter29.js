
;ARTS.paozinho=function(t){ // saquinho de pão passeando de tênis
 let s=halo(540,390,330,t);const w=t*5,b=-Math.abs(S(w))*22,r=3.5*S(w);
 // rua passando atrás
 const X=(x,v)=>((x-t*v)%1500+1500)%1500-200;
 [[120,150,V],[480,190,K],[900,140,L]].forEach(([x,h,c],i)=>{const q=X(x,38);s+=re(q-80,640-h,160,h,10,c,'opacity=".85"')+pa(`M${q-100} ${640-h}L${q} ${640-h-80}L${q+100} ${640-h}Z`,[R,T,O][i])+re(q-20,640-70,40,70,6,W,'opacity=".9"')});
 const px=X(300,70);s+=re(px-6,330,12,310,6,M)+pa(`M${px-34} 330H${px+34}L${px+20} 268H${px-20}Z`,O)+ci(px,345,60,O,'opacity=".18"');
 s+=re(-160,640,1400,18,9,M,'opacity=".85"');for(let i=0;i<10;i++)s+=re(X(i*150,150)-30,676,70,10,5,W,'opacity=".9"');
 const leg=(x,p)=>{const a=30*S(w+p),lift=Math.max(0,C(w+p))*26,fx=x+a*1.7,fy=622-lift;return li(`M${x} 520Q${x+a*.4} 575 ${fx} ${fy-22}`,M,16)+g(fx,fy,1,-a*.35,pa('M-34 -30Q-6 -40 8 -22Q34 -14 52 0V14H-36Z',R)+re(-38,10,94,14,7,W)+li('M-4 -24L10 -10M10 -18L22 -5',W,5))};
 s+=leg(490,0)+leg(590,PI);
 let c=g(462,200,1,-13,re(-34,-150,68,300,34,G)+[-90,-40,10].map(y=>li(`M-20 ${y+14}L20 ${y-14}`,'#FFD49A',9)).join(''))+g(560,170,1,5,re(-36,-160,72,320,36,'#D9762B')+[-100,-50,0].map(y=>li(`M-20 ${y+14}L20 ${y-14}`,'#FFD49A',9)).join(''))+g(640,215,1,16,re(-30,-130,60,260,30,G)+[-70,-25].map(y=>li(`M-18 ${y+12}L18 ${y-12}`,'#FFD49A',8)).join(''));
 c+=pa('M398 262L426 240L454 262L482 240L510 262L540 240L570 262L598 240L626 262L654 240L682 262L668 540H412Z',B)+pa('M398 262L426 240L454 262L460 540H412Z','#D9C3A2');
 const bl=(t%3.4)>3.2?.12:1;c+=g(500,372,1,0,`<ellipse rx="13" ry="${17*bl}" fill="${M}"/>`+(bl>.5?ci(4,-6,4.5,W):''))+g(590,372,1,0,`<ellipse rx="13" ry="${17*bl}" fill="${M}"/>`+(bl>.5?ci(4,-6,4.5,W):''))+li('M510 414Q545 452 580 414',M,10)+ci(466,412,16,K,'opacity=".9"')+ci(626,412,16,K,'opacity=".9"');
 c+=li(`M406 420Q350 ${440+20*S(w)} ${352+20*C(w)} ${380+26*S(w)}`,M,13)+li(`M676 420Q736 ${440-20*S(w)} ${730-20*C(w)} ${380-26*S(w)}`,M,13);
 s+=`<g transform="translate(0 ${b}) rotate(${r} 540 520) translate(540 540) scale(.9) translate(-540 -540)">${c}</g>`;
 for(let i=0;i<3;i++){const u=(t*.45+i/3)%1;s+=li(`M${478+i*62} ${72-u*34}q-14 -18 0 -36q14 -18 0 -36`,W,8,`opacity="${.9*S(u*PI)}"`)}
 return s};
ARTS.latinhas=function(t){ // telefone de latinha
 let s=halo(540,390,330,t)+sh(210,690,120)+sh(870,690,120);
 const am=22*S(t*9)*(.6+.4*S(t*1.3)),P=u=>{const x=330+420*u,y=400+Math.sin(u*PI)*70+am*Math.sin(u*PI*3);return[x,y]};
 let d='';for(let i=0;i<=40;i++){const[x,y]=P(i/40);d+=(i?'L':'M')+x.toFixed(1)+' '+y.toFixed(1)}s+=li(d,M,7);
 for(let i=0;i<4;i++){const u=(t*.28+i/4)%1,[x,y]=P(u);s+=heart(x,y-16,4.2+1.2*S(t*4+i),[R,O,'#A3234E',V][i],8*S(t*3+i),cl(S(u*PI)*2))}
 const lata=(x,c,c2,f,ph,fala)=>{const k=1+.02*S(t*8+ph),r=f*(4+3*S(t*2.4+ph));let q=re(-105,-170,210,340,26,c)+re(-105,-128,210,22,0,c2)+re(-105,106,210,22,0,c2)+`<ellipse cx="0" cy="-168" rx="105" ry="26" fill="#E9E2D5"/><ellipse cx="0" cy="-168" rx="82" ry="17" fill="#CFC5B4"/>`;
  const bk=((t+ph)%3.7)>3.5?.12:1;q+=[-36,36].map(e=>`<ellipse cx="${e}" cy="-34" rx="13" ry="${17*bk}" fill="${M}"/>`+(bk>.5?ci(e+4,-40,4.5,W):'')).join('')+ci(-66,4,15,K,'opacity=".95"')+ci(66,4,15,K,'opacity=".95"');
  q+=fala?`<ellipse cx="0" cy="24" rx="${24}" ry="${8+16*Math.abs(S(t*6))}" fill="${M}"/>`:li('M-28 14Q0 46 28 14',M,10);return g(x,500,k,r,q)};
 const v=(t%6)<3;s+=lata(225,V,O,-1,0,v)+lata(855,O,R,1,1.3,!v);
 const bal=(x,tx,on,c,fc)=>g(x,170,on,0,re(-120,-62,240,118,40,c)+pa(`M${x<540?-40:10} 48L${x<540?-60:60} 104L${x<540?10:40} 50Z`,c)+`<text x="0" y="20" text-anchor="middle" font-family="FR" font-weight="900" font-size="60" fill="${fc}">${tx}</text>`);
 const o1=v?pop(t%6,.2):0,o2=v?0:pop(t%6,3.2);if(o1>0)s+=bal(270,'Alô?',o1,T,W);if(o2>0)s+=bal(800,'Oi!',o2,R,W);
 return s};
ARTS.carneiro=function(t){ // carneirinhos pulando a cerca
 let s='';for(let i=0;i<20;i++){const x=(i*191)%1040+20,y=(i*83)%330+20,o=.5+.5*S(t*2.2+i);s+=i%4?ci(x,y,3+3*o,W,`opacity="${.35+.6*o}"`):star(x,y+((i*67)%90),1.5+o,O,(i*31)%40,.6+.4*o)}
 s+=pa('M-160 760V575Q200 480 560 540T1240 510V760Z','#127A73')+pa('M-160 760V650Q260 590 620 640T1240 615V760Z','#1B9A8A');
 s+=[[452,1],[540,0],[628,1]].map(([x])=>re(x-13,430,26,190,8,B)+pa(`M${x-13} 436L${x} 410L${x+13} 436Z`,B)).join('')+re(420,470,240,22,8,W)+re(420,540,240,22,8,W);
 const sheep=(x,y,r,k,cap)=>g(x,y,k,r,[-46,-16,30,58].map((e,i)=>re(e-7,34,14,46+(i%2?6*S(t*10):-6*S(t*10)),7,M)).join('')+[[-56,0,40],[-24,-30,44],[20,-34,44],[58,-6,40],[24,20,42],[-24,22,42],[0,-4,56]].map(([a,b,q])=>ci(a,b,q,W)).join('')+
  `<ellipse cx="92" cy="-26" rx="34" ry="42" fill="${M}"/>`+pa('M62 -52Q34 -52 36 -30Q56 -26 68 -40Z',M)+li('M82 -30q8 9 16 0M106 -30q7 9 14 0',W,5)+(cap?pa('M62 -58Q90 -116 128 -58Z',R)+pa('M96 -96Q60 -128 30 -92Q56 -104 84 -78Z',R)+ci(30,-90,12,W)+re(56,-66,78,16,8,W):''));
 for(let i=0;i<3;i++){const u=((t+i*2)%6)/6,x=-240+1560*u,j=cl((u-.36)/.28),y=560-(j>0&&j<1?S(j*PI)*250:0)-(j<=0||j>=1?Math.abs(S(t*6+i))*14:0),r=j>0&&j<1?-22+44*j:0;s+=sheep(x,y,r,1.15,i==1)}
 const nz=Math.floor((t%6)/2)+1;s+=g(540,190,1+.05*S(t*3),-4,re(-92,-74,184,148,44,O)+`<text x="0" y="40" text-anchor="middle" font-family="FR" font-weight="900" font-size="112" fill="${M}">${nz}</text>`);
 return s};
ARTS.pote=function(t){ // pote de alegrias
 const cs=[R,O,V,'#A3234E',G,T,'#F06A8E'];let s=halo(540,390,340,t)+sh(540,712,240);
 const note=(x,y,r,c,k=1)=>g(x,y,k,r,re(-44,-28,88,56,8,c)+pa('M-44 -28L0 6L44 -28Z',W,'opacity=".45"')+heart(0,10,1.6,W));
 s+=`<rect x="330" y="230" width="420" height="470" rx="70" fill="#FFFFFF" opacity=".55"/>`;
 const slots=[];for(let r=0;r<5;r++)for(let c=0;c<4;c++)slots.push([400+c*92+(r%2?18:-6),655-r*62,((r*7+c*13)%9-4)*7]);
 slots.slice(0,11).forEach(([x,y,r],i)=>s+=note(x,y,r,cs[i%7]));
 for(let i=0;i<5;i++){const q=cl((t-.3-i*.95)/.9),[x,y,r]=slots[11+i];if(q>0){const e=q*q,sx=[220,860,300,800,540][i],yy=-60+(y+60)*e,xx=sx+(x-sx)*Math.min(1,q*1.25);s+=note(xx,yy,r+(1-q)*220*(i%2?1:-1),cs[(11+i)%7],1+.25*(1-q))}}
 s+=`<rect x="330" y="230" width="420" height="470" rx="70" fill="none" stroke="${T}" stroke-width="14"/>`+re(352,176,376,64,20,T)+re(372,192,336,10,5,L)+li('M372 330V560',W,16,'opacity=".9"')+li('M372 600V620',W,16,'opacity=".9"');
 s=s.replace(re(352,176,376,64,20,T)+re(372,192,336,10,5,L),re(358,204,364,34,14,T));
 s+=g(540,500,1,-4,re(-128,-46,256,92,16,B)+re(-116,-36,232,72,10,W)+`<text x="0" y="18" text-anchor="middle" font-family="FR" font-weight="900" font-size="46" fill="${M}">alegrias</text>`);
 for(let i=0;i<7;i++){const u=(t*.33+i/7)%1;s+=(i%2?spark(420+i*42,190-u*170,2.6*S(u*PI)+.6,[O,R,T][i%3],S(u*PI)):heart(410+i*44,190-u*170,3*S(u*PI)+.8,[R,O,'#A3234E'][i%3],0,S(u*PI)))}
 return s};
