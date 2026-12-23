// Ilustrações da KN (papel recortado, paleta da casa). art(nome,t) devolve SVG 1080x760; tudo em movimento contínuo.
const T='#0D5F64',V='#1B9A9C',L='#7FD0CF',O='#FFBD2E',G='#F4872B',R='#E4512F',K='#F9AFA3',M='#4E2D0C',B='#EAD8C4',W='#FFF8EC';
const S=Math.sin,C=Math.cos,PI=Math.PI;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ez=x=>{x=cl(x);return 1-Math.pow(1-x,3)};
const pop=(t,d)=>{const x=cl((t-d)/.6);return x<=0?0:1+Math.pow(2,-9*x)*S((x*10-.75)*2*PI/3)*(x<1?1:0)};
const ci=(x,y,r,f,e='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${e}/>`;
const re=(x,y,w,h,r,f,e='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${e}/>`;
const pa=(d,f,e='')=>`<path d="${d}" fill="${f}" ${e}/>`;
const li=(d,c,w,e='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
const g=(x,y,s,r,c,e='')=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" ${e}>${c}</g>`;
const heart=(x,y,s,f,r=0,o=1)=>g(x,y,s,r,pa('M0 9C-14 -1 -11 -13 -4.5 -12C-1.5 -11.6 0 -8 0 -8C0 -8 1.5 -11.6 4.5 -12C11 -13 14 -1 0 9Z',f),`opacity="${o}"`);
const star=(x,y,s,f,r=0,o=1)=>{let d='';for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,q=i%2?4.6:10;d+=(i?'L':'M')+(q*C(a)).toFixed(2)+' '+(q*S(a)).toFixed(2)}return g(x,y,s,r,pa(d+'Z',f,`stroke="${f}" stroke-width="2.4" stroke-linejoin="round"`),`opacity="${o}"`)};
const spark=(x,y,s,f,o=1)=>g(x,y,s,0,pa('M0 -10Q1.5 -1.5 10 0Q1.5 1.5 0 10Q-1.5 1.5 -10 0Q-1.5 -1.5 0 -10Z',f),`opacity="${o}"`);
const sh=(x,y,rx,ry=14)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${T}" opacity=".10"/>`;
const halo=(x,y,r,t)=>window.HC?ci(x,y,r*(1+.02*S(t*1.4)),window.HC):'';
function dust(t,n=16,seed=1){let o='';for(let i=0;i<n;i++){const u=(i*137.5*seed)%1000,x=40+u,sp=14+(i%5)*6,y=((i*211+t*sp)%760);const f=[O,L,K,W][i%4];o+=i%3?ci(x+12*S(t+i),y,4+i%4,f,`opacity="${.55+.35*S(t*2+i)}"`):spark(x,y,1.1+.4*S(t*2+i),O,.5+.4*S(t*2.4+i))}return o}
function person(x,y,h,o){const w=h*.46;return `<g transform="translate(${x} ${y}) rotate(${o.r||0})">`+
 (o.back||'')+pa(`M${-w/2} 0V${-h*.42}Q${-w/2} ${-h*.68} 0 ${-h*.68}Q${w/2} ${-h*.68} ${w/2} ${-h*.42}V0Z`,o.c)+
 (o.l?ci(-w/2,-h*.36,h*.045,o.s)+ci(w/2,-h*.36,h*.045,o.s):'')+
 (o.hair==='long'?pa(`M${-h*.155} ${-h*.60}V${-h*.82}A${h*.155} ${h*.155} 0 0 1 ${h*.155} ${-h*.82}V${-h*.60}Z`,o.hc):'')+
 ci(0,-h*.80,h*.125,o.s)+
 (o.hair==='bun'?ci(0,-h*.955,h*.055,o.hc):'')+(o.hair==='curl'?[-.11,-.06,0,.06,.11].map((q,i)=>ci(q*h,-h*(.88+.04*(2-Math.abs(i-2))*.5),h*.055,o.hc)).join(''):'')+
 pa(`M${-h*.13} ${-h*.80}A${h*.13} ${h*.13} 0 0 1 ${h*.13} ${-h*.80}Q${h*.05} ${-h*.89} 0 ${-h*.875}Q${-h*.07} ${-h*.87} ${-h*.13} ${-h*.80}Z`,o.hc)+
 ci(-h*.042,-h*.79,h*.011,M)+ci(h*.042,-h*.79,h*.011,M)+li(`M${-h*.035} ${-h*.75}Q0 ${-h*.715} ${h*.035} ${-h*.75}`,M,h*.011)+
 ci(-h*.078,-h*.758,h*.018,R,'opacity=".35"')+ci(h*.078,-h*.758,h*.018,R,'opacity=".35"')+(o.f||'')+'</g>'}
const bulbs=(t,y,sag,n,ph=0)=>{const x0=-90,x1=1170;let s=li(`M${x0} ${y}Q540 ${y+sag*2} ${x1} ${y}`,T,4,'opacity=".55"');for(let i=0;i<n;i++){const u=(i+.5)/n,x=x0+(x1-x0)*u,yy=y+sag*4*u*(1-u),c=[O,R,V,K][i%4],on=.5+.5*S(t*2.6+i*1.7+ph),sw=5*S(t*1.6+i);
 s+=g(x,yy,1,sw,ci(0,40,44+10*on,c,`opacity="${.08+.2*on}"`)+re(-8,0,16,16,4,M)+pa('M0 14C20 18 22 44 0 62C-22 44 -20 18 0 14Z',c)+pa('M-6 26Q-10 36 -5 44','none',`stroke="${W}" stroke-width="4" stroke-linecap="round" opacity="${.5+.5*on}"`))}return s};
const cup=(x,y,c,f=1)=>g(x,y,1,0,`<g transform="scale(${f} 1)">`+li('M88 -86C150 -96 150 -14 80 -22',c,18)+'</g>'+pa('M-92 -120H92V-50Q92 0 40 0H-40Q-92 0 -92 -50Z',c)+`<ellipse cx="0" cy="-120" rx="92" ry="20" fill="${W}"/><ellipse cx="0" cy="-118" rx="76" ry="13" fill="${M}" opacity=".75"/>`+heart(0,-58,2.2,W,0,.9)+`<ellipse cx="0" cy="8" rx="128" ry="16" fill="${W}"/>`);
const house=(x,y,s,c,roof,t,ph=0)=>g(x,y,s,0,sh(0,4,150)+re(62,-285,34,80,4,M)+re(-110,-180,220,184,6,c)+pa('M-146 -172L0 -296L146 -172Z',roof,`stroke="${roof}" stroke-width="14" stroke-linejoin="round"`)+
 re(-26,-86,52,90,[26,0],T)+ci(14,-38,5,O)+[-72,50].map((q,i)=>re(q-12,-142,46,46,8,O,`opacity="${.65+.35*S(t*2+i*2+ph)}"`)+li(`M${q+11} -142V-96M${q-12} -119H${q+34}`,W,4)).join('')+ci(0,-215,20,W)+heart(0,-212,1,R));
const ARTS={
tree(t){const tiers=[[560,250,T],[440,210,V],[330,165,T],[230,118,V]];let s=halo(540,370,340,t)+dust(t,18)+sh(540,708,260)+re(508,620,64,86,8,M);
 tiers.forEach(([y,w,c],i)=>{const q=3*S(t*1.2+i*.5);s+=`<g transform="rotate(${q*.25} 540 700)">`+pa(`M540 ${y-190}Q${540+w*.55} ${y-30} ${540+w} ${y+56}Q540 ${y+104} ${540-w} ${y+56}Q${540-w*.55} ${y-30} 540 ${y-190}Z`,c)+li(`M${540-w*.72} ${y+6}Q540 ${y+78} ${540+w*.72} ${y-8}`,O,5,'opacity=".9"')+'</g>'});
 const b=[[400,560],[480,600],[600,604],[690,566],[440,455],[540,490],[640,462],[470,350],[590,362],[540,262],[350,604],[738,600]];
 b.forEach(([x,y],i)=>{const on=.5+.5*S(t*2.4+i*1.3),c=[O,R,K,W][i%4];s+=ci(x,y,26+12*on,c,`opacity="${.25*on}"`)+ci(x,y+2,15,c)+ci(x-5,y-3,4,W,'opacity=".8"')});
 s+=ci(540,62,52+8*S(t*2),O,'opacity=".25"')+star(540,62,4.2+.25*S(t*2),O,6*S(t*1.3));
 const gi=(x,w,h,c,r)=>re(x,706-h,w,h,8,c)+re(x+w/2-8,706-h,16,h,0,r)+li(`M${x+w/2} ${706-h}c-34 -34 -44 4 0 0c44 4 34 -34 0 0`,r,8);
 return s+gi(262,110,78,K,R)+gi(708,130,96,B,G)+gi(392,78,56,L,T)},
cups(t){let s=halo(540,360,330,t)+re(90,640,900,16,8,G,'opacity=".5"')+sh(360,642,130,10)+sh(720,642,130,10);
 for(const d of[-1,1]){let a='';for(let k=0;k<3;k++){const o=(t*.28+k/3)%1;a+='';const p=u=>{const y=480-u*260,x=540+d*(180-Math.pow(u,1.5)*160)+14*S(u*9+t*2.2+k);return[x+(k-1)*20*(1-u),y]};let dd='';for(let i=0;i<=24;i++){const[x,y]=p(i/24);dd+=(i?'L':'M')+x.toFixed(1)+' '+y.toFixed(1)}a+=li(dd,[L,W,K][k],13,`opacity="${.45+.25*S(t*1.8+k*2)}"`)}s+=a}
 const p=1+.06*S(t*3);s+=ci(540,180,104*p,W,'opacity=".6"')+heart(540,188,6.6*p,R);
 [[440,110],[650,120],[410,220],[672,230]].forEach(([x,y],i)=>s+=spark(x,y,1.8+.8*S(t*2.5+i*1.6),O));
 return s+cup(360,624,V,-1)+cup(720,624,R)+g(540,640,1,0,`<ellipse cx="0" cy="-8" rx="66" ry="10" fill="${W}"/>`+pa('M-50 -14L-42 -74H42L50 -14Z',O)+pa('M-58 -70Q-54 -128 0 -128Q54 -128 58 -70Q40 -50 24 -72Q6 -48 -12 -72Q-34 -48 -58 -70Z',W,`stroke="${B}" stroke-width="3"`)+ci(0,-136,14,R))},
houses(t){let s=ci(965,105,50+3*S(t*2),O)+[...Array(10)].map((_,i)=>{const a=i*PI/5+t*.25;return li(`M${965+70*C(a)} ${105+70*S(a)}L${965+90*C(a)} ${105+90*S(a)}`,O,9)}).join('');
 const cloud=(x,y,k)=>g(x,y,k,0,ci(0,0,40,W)+ci(44,10,32,W)+ci(-42,12,30,W)+re(-70,8,146,34,17,W));
 s+=cloud(250+30*S(t*.5),140,1.3)+cloud(590-26*S(t*.5),90,.85)+pa('M50 640Q60 560 300 560T620 590T900 565Q1040 560 1040 650Q1040 735 540 735T50 640Z',L,'opacity=".75"')+pa('M50 655Q300 590 620 655T1040 650Q1040 735 540 735T50 655Z',V,'opacity=".55"');
 s+=house(235,640,1.15,W,R,t)+house(850,625,1.0,B,T,t,2);
 const P=u=>[235+615*u,330-230*4*u*(1-u)*.62+(-10)*u];let d='';for(let i=0;i<=40;i++){const[x,y]=P(.08+i/40*.84);d+=(i?'L':'M')+x.toFixed(1)+' '+y.toFixed(1)}
 s+=li(d,T,6,`stroke-dasharray="2 22" stroke-dashoffset="${-t*44}"`);
 for(let k=0;k<3;k++){const u=.08+.84*((t/4+k/3)%1),[x,y]=P(u);s+=heart(x,y,2.6+.9*S(u*PI),[R,O,K][k],10*S(t*3+k),cl(S(u*PI)*3))}
 return s},
table(t){let s=halo(540,380,350,t)+ci(540,392,268,T,'opacity=".10"')+ci(540,380,262,G)+ci(540,380,246,B);
 for(let i=0;i<16;i++){const a=i*PI/8+t*.12;s+=g(540+78*C(a),380+78*S(a),1,a*180/PI+80,`<ellipse rx="30" ry="12" fill="${i%2?V:T}"/>`)}
 for(let i=0;i<5;i++){const a=i*2*PI/5+t*.12;s+=ci(540+78*C(a),380+78*S(a),11,[R,O][i%2])}
 s+=ci(540,380,34+3*S(t*4),O,'opacity=".35"')+ci(540,380,22,W)+pa(`M540 ${358+2*S(t*9)}q14 18 0 28q-14 -10 0 -28Z`,O);
 const plate=(a,r,c,o=1)=>g(540+r*C(a),380+r*S(a),1,a*180/PI+90,ci(0,0,52,W)+ci(0,0,36,c,'opacity=".35"')+heart(0,2,1.5,c)+li('M-70 -22V26M-78 -22V-6Q-70 4 -62 -6V-22',G,5),`opacity="${o}"`);
 for(let i=0;i<7;i++)s+=plate(-PI/2+(i+1)*2*PI/8,186,[V,R,O][i%3]);
 const q=ez(((t%6)-.4)/1.3),wob=1+.05*S(t*4);s+=ci(540,194,74*wob,O,`opacity="${.4*q}"`)+plate(-PI/2,186+230*(1-q),R);
 [[200,150],[880,160],[190,600],[890,610]].forEach(([x,y],i)=>s+=spark(x,y,2.4+S(t*2+i*1.7),i%2?R:O));return s},
letter(t){const up=14*S(t*1.5);let s=halo(540,390,330,t)+dust(t,12,3)+sh(540,700,250);
 s+=pa('M290 420L540 250L790 420V680H290Z',G);s+=g(540,300+up,1,-2,re(-200,-190,400,420,12,W,`stroke="${B}" stroke-width="3"`)+[0,1,2,3].map(i=>{const w=[270,300,250,150][i],p=cl(((t%6)-.2-i*.7)/.8);let d='M-150 '+(-110+i*52);for(let x=0;x<=w*p;x+=6)d+=`L${-150+x} ${(-110+i*52+8*S(x/9)*(.6+.4*S(x/31))).toFixed(1)}`;return p>0?li(d,i==3?R:T,6):''}).join('')+heart(120,56,2.6+.2*S(t*3),R));
 s+=pa('M290 420L540 590L790 420V668Q790 690 768 690H312Q290 690 290 668Z',K)+li('M302 684L500 560M778 684L580 560',R,5,'opacity=".5"')+ci(540,585,38,R)+heart(540,588,1.9,W);
 const a=(t*.6)%2*PI;return s+g(800+10*S(t*6),230+up+8*C(t*5),1,30+4*S(t*6),re(-11,-120,22,120,6,T)+pa('M-11 0H11L0 30Z',B)+pa('M-4 19H4L0 30Z',M)+re(-11,-138,22,22,6,O))},
people(t){const a=i=>3*S(t*2+i*1.1),y=i=>-Math.abs(9*S(t*2+i*.9));let s=halo(540,420,350,t)+bulbs(t,20,46,9)+sh(540,722,440);
 const P=[[150,300,{c:R,s:'#8A5A3C',hc:'#3A2417',hair:'curl'}],[290,400,{c:T,s:'#F0C9A8',hc:'#8A8580'}],[440,372,{c:O,s:'#D9A27A',hc:'#4E2D0C',hair:'long'}],[572,232,{c:K,s:'#F0C9A8',hc:G}],[690,392,{c:V,s:'#6E4630',hc:'#2B1A10'}],[826,350,{c:B,s:'#E9BC98',hc:'#CFCBC4',hair:'bun'}],[948,262,{c:L,s:'#B97F58',hc:'#3A2417',hair:'curl'}]];
 P.forEach(([x,h,o],i)=>{if(i<6){const n=P[i+1];s+=li(`M${x+h*.2} ${712-h*.36+y(i)}Q${(x+n[0])/2} ${712-(h+n[1])*.15} ${n[0]-n[1]*.2} ${712-n[1]*.36+y(i+1)}`,o.c,24)}});
 P.forEach(([x,h,o],i)=>s+=person(x,712+y(i),h,{...o,r:a(i),l:1}));
 for(let i=0;i<4;i++){const u=(t*.22+i/4)%1;s+=heart(250+i*195+16*S(t*2+i),330-u*150,1.8,[R,O,R,V][i],0,S(u*PI)*.9)}return s},
basket(t){let s=halo(540,400,330,t)+sh(540,704,260);const ph=(x,y,r,c)=>g(x,y,1,r,re(-52,-110,104,210,20,T)+re(-42,-92,84,166,10,c)+li('M-22 -20Q-14 -10 -6 -20M6 -20Q14 -10 22 -20',T,6)+li('M-10 10Q0 18 10 10',T,5));
 const b=k=>6*S(t*1.6+k);s+=li('M300 520C300 210 780 210 780 520',G,24)+li('M300 520C300 210 780 210 780 520',O,7,'stroke-dasharray="20 20"');
 s+=ph(420,470+b(0),-13,L)+ph(660,474+b(2),12,K)+ph(540,448+b(1),-1,B);
 s+=pa('M262 520H818L770 690Q766 706 748 706H332Q314 706 310 690Z',G);for(let r=0;r<4;r++)for(let i=0;i<11;i++){const w=(556-r*26)/11;s+=re(262+r*13+i*w+4,532+r*42,w-8,30,10,(i+r)%2?O:'#C9A35C')}
 s+=re(246,504,588,32,16,M,'opacity=".85"');
 for(let i=0;i<4;i++){const u=(t*.25+i/4)%1;s+=`<text x="${650+u*130+14*S(u*8)}" y="${330-u*230}" font-family="CG" font-style="italic" font-weight="600" font-size="${44+u*50}" fill="${V}" opacity="${S(u*PI)}">z</text>`}
 return s+g(540,604,1,0,re(-110,-32,220,66,33,W)+heart(0,4,2.2*(1+.08*S(t*3)),R))},
music(t){let s=halo(540,400,330,t)+sh(540,702,280);const k=1+.012*S(t*9);
 s+=`<g transform="translate(540 700) scale(${1/k} ${k}) translate(-540 -700)">`+li('M400 400V330Q400 300 430 300H650Q680 300 680 330V400',M,16)+re(270,390,540,306,44,T)+re(292,412,496,262,30,V)+ci(415,545,92,T)+ci(415,545,74,B)+[20,38,56].map(r=>ci(415,545,r+3*S(t*9),'none',`stroke="${G}" stroke-width="5"`)).join('')+ci(415,545,12,M)+re(552,448,200,70,14,W)+li(`M${572+80+75*S(t*.9)} 456V510`,R,6)+li('M572 492H732',T,3,'stroke-dasharray="2 14"')+ci(594,596,32,O)+ci(708,596,32,O)+li(`M594 596L${594+24*C(t)} ${596+24*S(t)}`,M,6)+li(`M708 596L${708+24*C(-t*.7)} ${596+24*S(-t*.7)}`,M,6)+'</g>';
 const n=(x,y,c,r,o,two)=>g(x,y,1.5,r,two?`<ellipse cx="-16" cy="20" rx="12" ry="9" fill="${c}" transform="rotate(-20 -16 20)"/><ellipse cx="24" cy="14" rx="12" ry="9" fill="${c}" transform="rotate(-20 24 14)"/>`+li('M-5 18V-26L35 -32V12',c,6)+li('M-5 -22L35 -28',c,10):`<ellipse cx="0" cy="20" rx="13" ry="10" fill="${c}" transform="rotate(-20 0 20)"/>`+li('M12 17V-30Q30 -18 24 0',c,6),`opacity="${o}"`);
 for(let i=0;i<7;i++){const u=(t*.2+i/7)%1,d=i%2?1:-1;s+=n(540+d*(90+u*270)+20*S(u*9+i),350-u*270+(i%3)*24,[R,O,V,T][i%4],14*S(t*2+i),cl(S(u*PI)*1.6),i%2)}return s},
lights(t){return halo(540,380,360,t)+bulbs(t,10,60,8,1)+bulbs(t,220,70,9,3)+bulbs(t,440,60,8,5)+dust(t,14,2)},
noel(t){let s='';for(let k=0;k<5;k++){const u=(t*.5+k/5)%1,x=[170,900,250,830,540][k],y=[170,150,560,540,60][k];for(let i=0;i<14;i++){const a=i*PI/7+k,r=20+120*ez(u);s+=i%2?ci(x+r*C(a),y+r*S(a),6*(1-u)+2,[O,R,V,K][k%4],`opacity="${1-u}"`):spark(x+r*C(a),y+r*S(a),1.6*(1-u)+.6,O,1-u)}}
 s+=halo(540,390,320,t);const sw=2.5*S(t*8)*Math.exp(-((t-.6)%2)*1.6);s+=`<g transform="rotate(${sw} 540 120)">`+ci(540,390,262,T)+ci(540,390,236,O)+ci(540,390,222,W);
 for(let i=0;i<12;i++){const a=i*PI/6;s+=i%3?ci(540+186*C(a),390+186*S(a),8,V):heart(540+184*C(a),390+184*S(a),2.6+.3*S(t*4+i),R)}
 s+=li(`M540 390L${540+104*S(5*PI/180)} ${390-104*C(5*PI/180)}`,T,18)+li(`M540 390L${540+156*S(60*PI/180)} ${390-156*C(60*PI/180)}`,T,11)+ci(540,390,17,R);
 s+=pa('M540 124Q430 40 386 92Q372 148 540 130Z',V)+pa('M540 124Q650 40 694 92Q708 148 540 130Z',V)+pa('M540 124Q470 30 440 44Q440 110 540 130Z',T)+pa('M540 124Q610 30 640 44Q640 110 540 130Z',T)+[[518,122],[562,122],[540,146]].map(([x,y])=>ci(x,y,17,R)+ci(x-5,y-5,4,W)).join('');
 return s+'</g>'+dust(t,14,5)},
retrato(t){let s='';for(let k=0;k<5;k++){const u=(t*.5+k/5)%1,x=[110,975,130,960,900][k],y=[150,110,640,600,20][k];for(let i=0;i<14;i++){const a=i*PI/7+k,r=20+120*ez(u);s+=i%2?ci(x+r*C(a),y+r*S(a),6*(1-u)+2,[O,R,V,K][k%4],`opacity="${1-u}"`):spark(x+r*C(a),y+r*S(a),1.6*(1-u)+.6,O,1-u)}}
 const rg=(r,c,w)=>ci(540,400,r,'none',`stroke="${c}" stroke-width="${w}"`);s+=rg(350,T,24)+rg(333,O,10)+rg(304,W,50)+rg(278,O,5);
 for(let i=0;i<60;i++){const a=i*PI/30;if(i%5)s+=ci(540+304*C(a),400+304*S(a),2.4,V,'opacity=".55"')}
 for(let i=0;i<12;i++){const a=i*PI/6;s+=i%3?ci(540+304*C(a),400+304*S(a),8,V):heart(540+304*C(a),402+304*S(a),2.2+.3*S(t*4+i),R)}
 s+=pa('M540 66Q400 -40 350 26Q334 98 540 74Z',V)+pa('M540 66Q680 -40 730 26Q746 98 540 74Z',V)+pa('M540 66Q456 -50 420 -30Q422 48 540 76Z',T)+pa('M540 66Q624 -50 660 -30Q658 48 540 76Z',T)+[[514,62],[566,62],[540,92]].map(([x,y])=>ci(x,y,20,R)+ci(x-6,y-6,5,W)).join('');
 return s},
luz(t){const q=.5+.5*S(t*3.1);let s='';for(let k=4;k>0;k--)s+=ci(540,430,80+k*72+14*S(t*2.2-k*.6),O,`opacity="${.08+.05*q}"`);for(let i=0;i<16;i++){const a=i*PI/8+t*.18,r=330+16*S(t*3+i);s+=li(`M${540+r*C(a)} ${400+r*S(a)}L${540+(r+34)*C(a)} ${400+(r+34)*S(a)}`,i%2?O:K,9)}
 for(let i=0;i<9;i++){const u=(t*.25+i/9)%1,a=-PI/2+(i%5-2)*.5;s+=heart(540+(80+u*330)*C(a),480+(60+u*330)*S(a),1.5+(i%3)*.5,[R,O,K][i%3],10*S(t+i),S(u*PI))}
 s+=sh(540,724,190)+person(540,722,600,{c:T,s:'#D9A27A',hc:'#4E2D0C',hair:'long',l:1,r:1.2*S(t*1.4)})+ci(540,496,66+16*q,W,'opacity=".35"')+ci(540,496,48+10*q,O,'opacity=".75"')+heart(540,500,3.6+.5*q,W);return s},
pulso(t){let s=halo(540,380,350,t);const u=(t%2)/2,bt=p=>1+.16*Math.exp(-(((t+p)%1)*7));
 let d='';for(let x=270;x<=810;x+=6){const w=S((x-270)/540*PI),c=270+540*u,e=Math.exp(-Math.pow((x-c)/60,2));d+=(x>270?'L':'M')+x+' '+(400+12*w*S(x/26-t*5)-120*e*w*S((x-c)/13)).toFixed(1)}s+=li(d,O,12)+li(d,W,4,'opacity=".7"');
 s+=ci(230,400,150*bt(0),R,'opacity=".13"')+ci(850,400,150*bt(.5),V,'opacity=".15"')+heart(230,408,9*bt(0),R)+heart(850,408,9*bt(.5),V);
 for(const x of[230,850])s+=ci(x-34,388,7,W)+ci(x+34,388,7,W)+li(`M${x-22} 412Q${x} 434 ${x+22} 412`,W,7);
 for(let i=0;i<6;i++){const v=(t*.35+i/6)%1,r=i%2;s+=heart(r?270+540*v:810-540*v,400-190*S(v*PI)*(i%3?1:-.9),2.2,[R,V,O][i%3],12*S(t*2+i),S(v*PI))}return s},
strand(t){return bulbs(t,10,60,8,1)},
toast(t){const c=((t%3)/3),hit=Math.pow(S(cl(c*2)*PI),2),a=15+7*hit,dx=24*(1-hit);let s=halo(540,380,340,t);
 const gl=(d,col)=>g(540+d*(192+dx),520,1.12,d*-a,pa('M-72 -300H72Q84 -150 0 -130Q-84 -150 -72 -300Z',W,`opacity=".92" stroke="${T}" stroke-width="6" stroke-linejoin="round"`)+pa(`M-74 ${-236+5*S(t*4)*d}Q0 ${-226-5*S(t*4)*d} 74 ${-236-5*S(t*4)*d}Q74 -154 0 -137Q-74 -154 -74 -236Z`,col)+[0,1,2,3].map(i=>{const u=(t*.6+i/4)%1;return ci(-30+i*20,-150-u*74,5,W,`opacity="${.8*S(u*PI)}"`)}).join('')+li('M0 -130V20',T,9)+`<ellipse cx="0" cy="26" rx="60" ry="12" fill="${T}"/>`);
 s+=gl(-1,O)+gl(1,K);const b=cl(c*3-.75);for(let i=0;i<11;i++){const q=-PI+i*PI/10,r=60+170*ez(b);s+=(i%3?ci:(x,y,r,f,e)=>spark(x,y,3,f,cl(1-b+.25)))(540+r*C(q),170+r*S(q)*.8,9,[O,R,V][i%3],`opacity="${cl(1.2-b)}"`)}
 return s+[[190,200],[890,220],[170,480],[910,500]].map(([x,y],i)=>star(x,y,2.6+.4*S(t*2+i),i%2?O:R,10*S(t+i),.8)).join('')},
gift(t){const o=.5-.5*C(Math.min(t%6,3)/3*2*PI>PI?PI:(t%6)/1.5*PI),l=70+14*S(t*2);let s=halo(540,400,340,t)+sh(540,702,260);
 for(let i=0;i<13;i++){const u=(t*.3+i/13)%1,a=-PI/2+(i%7-3)*.27,r=90+u*400,x=540+r*C(a)+12*S(t*2+i),y=450+r*S(a);s+=[heart(x,y,2.4,R,12*S(t+i),S(u*PI)),star(x,y,2,O,t*30+i*20,S(u*PI)),ci(x,y,12,[V,K,L][i%3],`opacity="${S(u*PI)}"`),spark(x,y,2.4,G,S(u*PI))][i%4]}
 s+=re(340,470,400,230,14,V)+re(505,470,70,230,0,O)+pa('M340 470H740V496H340Z',T,'opacity=".25"');
 return s+g(540,440-l,1,-7+3*S(t*1.6),re(-224,-34,448,68,14,T)+re(-35,-34,70,68,0,O)+pa('M0 -32C-70 -130 -150 -70 -90 -36C-60 -22 -20 -28 0 -32C70 -130 150 -70 90 -36C60 -22 20 -28 0 -32Z',O)+ci(0,-38,20,G))},
hammock(t){const w=S(t*1.3);let s=ci(820,170,82+3*S(t*2),O)+ci(820,170,120+6*S(t*2),O,'opacity=".2"')+pa('M30 690Q60 615 300 625T640 640T900 622Q1050 620 1050 690Q1050 750 540 750T30 690Z',L,'opacity=".8"')+pa('M30 695Q340 655 700 698T1050 690Q1050 750 540 750T30 695Z',V,'opacity=".45"');
 const palm=(x,d)=>li(`M${x} 690Q${x-d*26} 470 ${x+d*22} 250`,M,28)+g(x+d*22,246,1,3*S(t*1.1+x),[-165,-120,-70,-25,20,200].map((a,i)=>`<g transform="rotate(${a})">`+pa('M0 0Q90 -54 196 10Q96 -4 0 14Z',i%2?V:T)+'</g>').join('')+ci(-10,18,15,G)+ci(14,20,15,M))+bulbLine(x,d);
 const bulbLine=()=>'';s+=palm(190,1)+palm(890,-1);
 s+=`<g transform="rotate(${w*2.4} 540 330)">`+li('M214 440L330 500M866 440L750 500',G,6)+person(0,0,0.01,{c:W,s:W,hc:W})+g(440,545,1,-62,ci(0,-70,50,'#D9A27A')+pa('M-52 -70A52 52 0 0 1 52 -70Q20 -108 0 -102Q-28 -100 -52 -70Z','#4E2D0C')+li('M-24 -66Q-16 -58 -8 -66M8 -66Q16 -58 24 -66',M,4)+li('M-12 -46Q0 -36 12 -46',M,4))+pa('M318 492Q540 720 762 492Q540 640 318 492Z',R)+pa('M318 492Q540 690 762 492Q740 560 640 606Q540 640 440 606Q340 560 318 492Z',K)+li('M372 552Q540 664 708 552',W,8,'opacity=".8"')+li('M420 596Q540 660 660 596',O,8)+'</g>';
 for(let i=0;i<3;i++){const u=(t*.2+i/3)%1;s+=heart(430-u*50+12*S(t*2+i),440-u*200,1.9,R,0,S(u*PI)*.9)}
 return s+[0,1].map(i=>{const x=((t*36+i*430)%1200)-60,y=110+i*60+12*S(t*2+i),f=10*S(t*8+i);return li(`M${x-26} ${y-f}Q${x-10} ${y-14} ${x} ${y}Q${x+10} ${y-14} ${x+26} ${y-f}`,T,6)}).join('')},
toys(t){let s=halo(540,400,340,t)+sh(540,704,400);const bl=(x,y,c,ch,r=0)=>g(x,y,1,r,re(-62,-124,124,124,16,c)+re(-48,-110,96,96,10,W,'opacity=".85"')+ch);
 s+=bl(330,700,V,heart(0,-58,3.6,R))+bl(466,700,O,star(0,-62,3.2,G))+bl(398,574,R,ci(0,-62,30,L),2*S(t*2))+g(398,448,1,3*S(t*2),star(0,-40,4.4+.2*S(t*4),O,8*S(t*2)));
 const b=Math.abs(S(t*2.2)),y=640-b*300,q=1-.12*cl(1-b*5);s+=sh(690,704,60-25*b,10)+g(690,y,1,t*90,`<g transform="scale(1 ${q})">`+ci(0,0,62,T)+pa('M0 0L0 -62A62 62 0 0 1 53.7 -31Z',R)+pa('M0 0L53.7 31A62 62 0 0 1 0 62Z',O)+pa('M0 0L-53.7 31A62 62 0 0 1 -53.7 -31Z',V)+ci(0,0,12,W)+'</g>');
 const a=12*S(t*1.2);s+=`<path d="M900 690Q${860+a} 520 ${850+a*2} 300" fill="none" stroke="${T}" stroke-width="4"/>`+g(850+a*2,210,1,a*.6,pa('M0 -110L80 0L0 110L-80 0Z',K)+pa('M0 -110L80 0H-80Z',R)+pa('M0 0H80L0 110Z',O)+li('M0 -110V110M-80 0H80',W,4))+ci(170,200,36,O,'opacity=".9"')+li(`M170 236Q${160+a} 400 190 560`,T,4)+`<ellipse cx="170" cy="170" rx="62" ry="74" fill="${V}"/><ellipse cx="150" cy="140" rx="12" ry="22" fill="${W}" opacity=".5"/>`;
 return s+[[560,180],[300,260],[620,90]].map(([x,y],i)=>spark(x,y,2.4+S(t*2.4+i*2),[O,R,V][i])).join('')},
hug(t){const b=1+.012*S(t*2),r=2*S(t*1.4);let s=halo(540,390,350,t)+dust(t,14,4)+sh(540,724,230);
 s+=`<g transform="rotate(${r} 540 720) translate(540 720) scale(${b}) translate(-540 -720)">`+person(455,720,520,{c:T,s:'#F0C9A8',hc:'#CFCBC4',hair:'bun',r:7})+person(625,720,480,{c:R,s:'#B97F58',hc:'#3A2417',hair:'long',r:-8})+li('M372 560Q470 640 660 560',T,54)+li('M372 560Q470 640 660 560',V,8,'stroke-dasharray="1 26"')+ci(672,556,27,'#F0C9A8')+'</g>';
 const p=1+.08*S(t*3);s+=heart(540,120,6*p,R)+ci(540,118,110*p,R,'opacity=".08"');
 for(let i=0;i<6;i++){const u=(t*.2+i/6)%1;s+=heart(200+(i%2)*640+(i*37%90)+14*S(t*2+i),560-u*420,1.8+(i%3)*.5,[O,K,R][i%3],0,S(u*PI))}return s}
};
window.art=(n,t)=>`<svg viewBox="0 0 1080 760" width="100%" height="100%" style="overflow:visible">${ARTS[n](t)}</svg>`;
;const FR='#A3234E',FR2='#7E173A';
ARTS.cortina=function(t){const o=.5-.5*C(Math.min(1,(t%8)/2.2)*PI),cw=390-300*o;let s=halo(540,390,330,t)+re(150,110,780,580,24,T)+pa(`M${540-60-200*o} 690L540 150L${540+60+200*o} 690Z`,W,`opacity="${.10+.12*o}"`)+`<ellipse cx="540" cy="690" rx="440" ry="42" fill="${M}"/>`;
 s+=g(540,420,1,0,star(0,0,6.5+.5*S(t*3),O,10*S(t))+[0,1,2,3,4].map(i=>spark(-170+i*85,120+20*S(t*2+i),1.6+.6*S(t*3+i),[O,W,K][i%3])).join(''),'');
 for(const d of[-1,1]){const x0=d<0?150:930,x1=x0-d*cw,sw=14*S(t*1.6);s+=pa(`M${x0} 110L${x1} 110Q${x1+d*30+sw} 420 ${x1+d*10+sw} 690L${x0} 690Z`,FR);for(let k=1;k<5;k++){const x=x0-d*cw*k/5;s+=li(`M${x} 120Q${x+d*14+sw*.7} 420 ${x+d*6+sw*.7} 685`,FR2,8,'opacity=".55"')}}
 s+=re(120,70,840,78,24,'#C43A63');for(let i=0;i<12;i++)s+=ci(155+i*70,150,34,'#C43A63');s+=[0,1,2,3,4,5,6,7,8,9,10,11].map(i=>ci(155+i*70,150,9,O)).join('');return s};
ARTS.cores=function(t){let s=halo(540,420,340,t);const cs=[R,G,O,V,T];cs.forEach((c,i)=>{const r=350-i*56,p=Math.min(1,Math.max(0,(t%7)/1.8-i*.1)),a=PI*p;if(p>0)s+=li(`M${540-r} 650A${r} ${r} 0 0 1 ${(540-r*C(a)).toFixed(1)} ${(650-r*S(a)).toFixed(1)}`,c,50)});
 const cl=(x,y,k)=>g(x,y,k,0,ci(0,0,48,W)+ci(52,12,38,W)+ci(-50,14,36,W)+re(-86,10,178,42,21,W));s+=cl(190,650,1.1)+cl(890,650,1.1);
 [[160,250,R],[930,230,O],[250,140,V],[820,120,'#A3234E'],[540,560,T]].forEach(([x,y,c],i)=>{const q=1+.18*S(t*2.4+i);s+=g(x,y,q,i*40,ci(0,0,22,c)+ci(26,-14,9,c)+ci(-22,18,8,c)+ci(14,24,6,c))});
 return s+g(820,330+10*S(t*2),1,32+6*S(t*2.6),re(-15,-230,30,230,12,M)+re(-24,0,48,42,6,'#D9D2C6')+pa('M-24 42Q0 140 24 42Z','#A3234E'))};
ARTS.espelho=function(t){let s=halo(540,390,340,t)+dust(t,12,6)+re(520,640,40,70,8,M)+`<ellipse cx="540" cy="712" rx="150" ry="20" fill="${M}"/>`;
 s+=`<defs><clipPath id="esp"><ellipse cx="540" cy="370" rx="206" ry="266"/></clipPath></defs><ellipse cx="540" cy="370" rx="236" ry="296" fill="${O}"/><ellipse cx="540" cy="370" rx="220" ry="280" fill="${G}"/><ellipse cx="540" cy="370" rx="206" ry="266" fill="#D3F0EC"/>`;
 s+=`<g clip-path="url(#esp)">`+person(540,700,520,{c:'#A3234E',s:'#F0C9A8',hc:'#C99A5B',hair:'long',r:2*S(t*1.4)})+li('M380 160L470 90M400 250L520 140',W,14,'opacity=".55"')+'</g>';
 for(let i=0;i<8;i++){const a=i*PI/4+t*.4;s+=spark(540+300*C(a),370+330*S(a),1.8+.9*S(t*3+i),[O,W,K][i%3])}return s+heart(540,60,5+.5*S(t*3),R)};
ARTS.sol=function(t){const u=ez(((t%8))/3),y=600-210*u;let s='';s+=`<g transform="translate(540 ${y}) rotate(${t*14})">`+[...Array(16)].map((_,i)=>pa('M-16 -190L0 -300L16 -190Z',O,`transform="rotate(${i*22.5})" opacity=".9"`)).join('')+'</g>';
 s+=ci(540,y,170+6*S(t*2),O,'opacity=".25"')+ci(540,y,150,O)+ci(540,y,112,'#FFD86E')+ci(495,y-20,12,M)+ci(585,y-20,12,M)+li(`M490 ${y+30}Q540 ${y+70} 590 ${y+30}`,M,10);
 s+=pa('M-40 760V560Q200 470 420 560T860 540Q1000 500 1120 560V760Z',V)+pa('M-40 760V620Q260 560 560 640T1120 610V760Z',T);
 for(let k=0;k<3;k++){const x=((t*60+k*360)%1300)-110,yy=170+k*70+10*S(t*3+k),f=10*S(t*8+k);s+=li(`M${x-24} ${yy-f}Q${x-10} ${yy-14} ${x} ${yy}Q${x+10} ${yy-14} ${x+24} ${yy-f}`,M,6)}return s};
;ARTS.calendario=function(t){const u=(t%7),f=ez((u-1.2)/1.1),ang=-178*f;let s=halo(540,390,330,t)+dust(t,14,7)+sh(540,690,240);
 s+=re(300,170,480,500,34,M)+re(310,180,460,480,28,W);
 s+=g(540,180,1,0,re(-230,0,460,120,28,R)+`<text x="0" y="86" text-anchor="middle" style="font:900 70px FR" fill="${W}">JANEIRO</text>`);
 s+=`<text x="540" y="520" text-anchor="middle" style="font:900 300px FR" fill="${T}">1</text><text x="540" y="610" text-anchor="middle" style="font:700 54px MS" fill="${V}">2027</text>`;
 const pg=`<g transform="translate(540 200) scale(1 ${C(ang*PI/180).toFixed(3)})">`+re(-230,0,460,470,28,B)+re(-230,0,460,120,28,G)+`<text x="0" y="86" text-anchor="middle" style="font:900 64px FR" fill="${W}">DEZEMBRO</text><text x="0" y="330" text-anchor="middle" style="font:900 250px FR" fill="${M}">31</text></g>`;
 if(f<.5)s+=pg;[360,450,540,630,720].forEach(x=>s+=re(x-12,150,24,60,12,'#9A8774'));
 for(let i=0;i<9;i++){const q=cl((u-2.2-i*.08)/1.6),a=-PI/2+(i-4)*.32,r=80+340*ez(q);if(q>0&&q<1)s+=[star(540+r*C(a),330+r*S(a),2.4,O,t*40,1-q),heart(540+r*C(a),330+r*S(a),2,R,0,1-q),spark(540+r*C(a),330+r*S(a),2,V,1-q)][i%3]}
 return s};
ARTS.caderno=function(t){let s=halo(540,390,330,t)+sh(540,700,260);const u=t%8;
 s+=g(540,400,1,-4,re(-250,-290,500,580,24,M)+re(-240,-284,480,566,18,W)+[...Array(9)].map((_,i)=>ci(-200,-250+i*62,9,'#C9B9A6')).join('')+
 [0,1,2].map(i=>{const y=-160+i*130,q=cl((u-.6-i*1.1)/.6);return re(-150,y-34,64,64,14,'none',`stroke="${T}" stroke-width="8"`)+li(`M-80 ${y}H180`,'#D9CBB8',10)+li(`M-138 ${y}L-120 ${y+20}L-82 ${y-24}`,[R,V,O][i],12,`stroke-dasharray="90" stroke-dashoffset="${90*(1-q)}"`)}).join(''));
 const i=Math.min(2,Math.floor(cl((u-.4)/1.1,0,2.99))),y=-160+i*130;s+=g(470+14*S(t*9),400+y+6*C(t*9)-20,1,38,re(-14,-150,28,150,8,O)+re(-14,-150,28,22,6,R)+pa('M-14 0H14L0 34Z',B)+pa('M-5 22H5L0 34Z',M));
 return s+[[160,200],[900,240],[180,600]].map(([x,y],k)=>spark(x,y,2.4+S(t*2+k),[O,R,V][k])).join('')};
ARTS.semente=function(t){const u=t%8,h=ez(u/3)*210,o=ez((u-1.6)/1.4);let s=halo(540,380,330,t)+ci(860,150,62+4*S(t*2),O)+ci(860,150,90+6*S(t*2),O,'opacity=".22"');
 for(let k=0;k<3;k++){const q=((t*.6+k/3)%1);s+=pa('M0 -14C10 0 10 8 0 12C-10 8 -10 0 0 -14Z',L,`transform="translate(${640+k*30} ${180+q*240})" opacity="${1-q}"`)}
 s+=li(`M540 600Q${530+8*S(t*2)} ${600-h/2} 540 ${600-h}`,'#3E8E5A',16);
 const lf=(a,sc)=>g(540,600-h*.62,sc*o,a+6*S(t*2),pa('M0 0C40 -60 120 -40 130 0C90 30 30 30 0 0Z','#5FB36B')+li('M6 0Q60 -14 120 0','#3E8E5A',4));
 s+=lf(-35,1)+lf(215,1);s+=g(540,600-h,o,0,ci(0,0,26,R)+[0,1,2,3,4].map(i=>ci(34*C(i*1.256),34*S(i*1.256),20,K)).join('')+ci(0,0,18,O));
 s+=sh(540,712,200)+pa('M400 590H680L650 710Q646 724 630 724H450Q434 724 430 710Z',G)+re(386,566,308,46,14,R)+pa('M440 640H640','none',`stroke="${W}" stroke-width="6" opacity=".4"`);
 return s+dust(t,10,9)};
ARTS.passos=function(t){let s=halo(540,380,340,t);const P=u=>[160+760*u,620-420*u+70*S(u*PI*2)];let d='';for(let i=0;i<=40;i++){const[x,y]=P(i/40);d+=(i?'L':'M')+x.toFixed(0)+' '+y.toFixed(0)}
 s+=li(d,B,70,'opacity=".9"')+li(d,W,4,'stroke-dasharray="14 18" opacity=".8"');const n=10,u0=t%6;
 for(let i=0;i<n;i++){const u=(i+.5)/n,[x,y]=P(u),[x2,y2]=P(u+.01),a=Math.atan2(y2-y,x2-x)*180/PI+90,side=i%2?1:-1,q=cl((u0-i*.35)/.3);if(q>0)s+=g(x+side*16*C((a-90)*PI/180+PI/2),y+side*16*S((a-90)*PI/180+PI/2),q,a,`<ellipse rx="13" ry="22" fill="${[R,T,O][i%3]}"/>`+[-9,-3,3,9].map(k=>ci(k,-29,4.5,[R,T,O][i%3])).join(''))}
 const [fx,fy]=P(1);s+=li(`M${fx} ${fy}V${fy-150}`,M,8)+g(fx,fy-150,1,0,pa(`M0 0C40 ${-10+8*S(t*4)} 70 ${18+8*S(t*4)} 110 10L110 70C70 ${78+8*S(t*4)} 40 ${50+8*S(t*4)} 0 60Z`,R));
 return s+[[220,200],[860,560],[320,90]].map(([x,y],k)=>spark(x,y,2.2+S(t*2+k),[O,V,R][k])).join('')};
ARTS.lua=function(t){let s='';for(let i=0;i<22;i++){const x=(i*173)%1000+40,y=(i*97)%520+40,on=.5+.5*S(t*2.4+i);s+=i%4?ci(x,y,3+on*3,W,`opacity="${.4+.6*on}"`):star(x,y,1.6+on,O,0,.6+.4*on)}
 s+=ci(540,340,230,O,'opacity=".18"')+ci(540,340,190,'#FFE7A8')+ci(600,300,170,'#0D5F64')+ci(470,300,16,'#F2C766')+ci(500,420,22,'#F2C766')+ci(420,380,10,'#F2C766');
 const cl_=(x,y,k)=>g(x,y,k,0,ci(0,0,40,W)+ci(44,10,32,W)+ci(-42,12,30,W)+re(-70,8,146,34,17,W));s+=cl_(300+20*S(t*.5),560,1.2)+cl_(800-20*S(t*.5),520,1);
 for(let i=0;i<3;i++){const u=(t*.3+i/3)%1;s+=`<text x="${700+u*120}" y="${300-u*200}" font-family="FR" font-style="italic" font-weight="600" font-size="${50+u*40}" fill="${W}" opacity="${S(u*PI)}">z</text>`}return s};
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
// Semanas de 11, 18 e 25/1/2027: tela, pipa, cidade, respira, mochila.
ARTS.tela=function(t){let s=halo(540,390,330,t)+sh(540,700,280);const u=t%8,on=u<4;
 s+=g(420,420,1,-6,re(-150,-210,300,420,34,M)+re(-132,-190,264,350,18,on?L:'#2E4A4C')+ci(0,180,10,'#9A8774')+(on?[0,1,2].map(i=>re(-100,-150+i*90,200,60,12,[O,K,V][i],`opacity="${.6+.4*S(t*4+i)}"`)).join(''):`<text x="0" y="-10" text-anchor="middle" style="font:900 90px FR" fill="${W}" opacity=".85">zzz</text>`));
 const bx=720+60*S(t*1.6),by=560-Math.abs(S(t*3))*220;s+=sh(bx,700,70*(1-.3*Math.abs(S(t*3))))+g(bx,by,1,t*120,ci(0,0,70,R)+pa('M-70 0A70 70 0 0 1 70 0',O)+ci(0,0,70,'none','stroke="'+M+'" stroke-width="5"'));
 return s+[[160,200],[930,220]].map(([x,y],k)=>spark(x,y,2.4+S(t*2+k),[O,V][k])).join('')};
ARTS.pipa=function(t){let s=halo(540,380,340,t);const x=600+40*S(t*.9),y=240+30*S(t*1.3),r=8*S(t*1.1);
 s+=li(`M${x} ${y+150}Q${x-200} ${y+400} 300 700`,M,4);
 let tail='';for(let i=0;i<6;i++){const tx=x+(i+1)*26*S(t*2+i*.6)-i*6,ty=y+150+i*48;tail+=g(tx,ty,1,40*S(t*3+i),pa('M0 -14L12 0L0 14L-12 0Z',[R,O,V,K,W,O][i]))}
 s+=tail+g(x,y,1,r,pa('M0 -150L110 0L0 150L-110 0Z',R)+pa('M0 -150L110 0L0 0Z',O)+pa('M0 0L-110 0L0 150Z',W)+pa('M0 0L110 0L0 150Z',K)+li('M0 -150V150M-110 0H110',W,5));
 s+=pa('M0 760C200 680 420 740 640 700S960 660 1080 700V760Z','#5FB36B')+[[160,150],[920,120],[860,520]].map(([a,b],k)=>g(a+10*S(t+k),b,1,0,pa('M-40 10a30 30 0 0 1 40-30a40 40 0 0 1 60 20a20 20 0 0 1 0 20H-40Z',W,'opacity=".9"'))).join('');
 return s};
ARTS.cidade=function(t){let s=halo(540,380,340,t);const B=[[120,300,90,V],[220,220,80,T],[310,340,110,O],[430,160,90,R],[530,280,100,T],[640,200,80,V],[730,320,110,K],[850,240,90,T]];
 B.forEach(([x,y,w,c],i)=>{s+=re(x,y,w,620-y,6,c);for(let k=0;k<Math.floor((620-y)/60);k++)for(let j=0;j<2;j++)s+=re(x+14+j*(w/2-4),y+20+k*60,w/2-28,30,4,W,`opacity="${.35+.5*(.5+.5*S(t*2+i+k+j))}"`)});
 s+=re(470,100,12,60,4,T);const tx=((t*260)%1500)-420;s+=re(60,600,960,16,6,M)+g(tx,560,1,0,re(0,0,360,60,18,R)+[0,1,2,3].map(i=>re(20+i*85,12,60,26,6,W)).join('')+ci(60,62,14,M)+ci(300,62,14,M));
 return s+sh(540,700,320)};
ARTS.respira=function(t){let s='';const b=.5+.5*S(t*2*PI/6),r=150+90*b;
 s+=ci(540,380,r+120,L,'opacity=".18"')+ci(540,380,r+60,V,'opacity=".25"')+ci(540,380,r,W)+heart(540,390,9+3*b,R);
 s+=`<text x="540" y="${380+r+90}" text-anchor="middle" style="font:700 46px MS" fill="${M}">${b>.5?'inspira…':'solta…'}</text>`;
 for(let i=0;i<10;i++){const a=i*PI/5+t*.2;s+=spark(540+(r+170)*C(a),380+(r+170)*S(a)*.8,1.6+.6*S(t*2+i),[O,V,K,R][i%4],.7)}return s};
ARTS.mochila=function(t){let s=halo(540,390,330,t)+sh(540,710,230);const w=4*S(t*2);
 s+=g(540,430,1,w,li('M-90 -250C-90 -340 90 -340 90 -250',M,22)+re(-200,-260,400,520,80,R)+re(-150,-60,300,220,40,'#C43A2A')+re(-120,-30,240,40,20,O)+re(-200,-120,400,30,10,'#C43A2A')+ci(-120,60,14,O)+ci(120,60,14,O));
 const u=t%6;[[-60,V],[0,O],[60,K]].forEach(([dx,c],i)=>{const q=ez(cl((u-.5-i*.4)/.8));s+=g(540+dx,200-90*q,1,(i-1)*15,re(-14,-90,28,140,8,c)+pa('M-14 50H14L0 80Z',B)+pa('M-5 70H5L0 80Z',M))});
 s+=g(820,560,1.3,10*S(t*2),ci(0,0,50,R)+pa('M0 -50c-4 -20 6 -34 20 -40',M,'stroke="'+M+'" stroke-width="6" fill="none"')+pa('M8 -60c20 -20 44 -14 50 -4c-20 10 -38 10 -50 4z','#3E8E5A'));
 return s+[[170,200],[900,230]].map(([x,y],k)=>spark(x,y,2.4+S(t*2+k),[O,V][k])).join('')};
