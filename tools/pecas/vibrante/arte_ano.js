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
