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
