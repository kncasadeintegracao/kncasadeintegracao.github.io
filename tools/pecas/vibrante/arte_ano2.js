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
