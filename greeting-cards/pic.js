// 속지까지 담은 카드 그림(JPEG)을 만든다. 두 편집 화면이 함께 쓴다
const PF={h:'76px "Song Myung","Nanum Myeongjo",serif',b:'45px "Gowun Batang","Nanum Myeongjo","AppleMyungjo",serif',s:'56px "Song Myung","Nanum Myeongjo",serif'};
window.letterPic=async({img,y:y0,color,hi,tx,sign,fonts:{h:L,b:B,s:S}=PF})=>{const W=1080,all=hi+tx+sign;
try{await Promise.all([document.fonts.load(L,all),document.fonts.load(B,all)])}catch{}
 const im=await new Promise((r,j)=>{const i=new Image;i.onload=()=>r(i);i.onerror=j;i.src=img}),cv=document.createElement('canvas'),g=cv.getContext('2d');
 const wrap=(t,font)=>{g.font=font;const out=[];for(const p of t.split('\n')){let l='';for(const q of p.split(/(?<= )/)){if(g.measureText(l+q).width<=W-220){l+=q;continue}if(l)out.push(l);l='';for(const ch of q){if(g.measureText(l+ch).width>W-220){out.push(l);l=''}l+=ch}}out.push(l)}return out};
 const h=wrap(hi,L),t=wrap(tx,B),n=sign?wrap(sign,S):[],ph=130+h.length*94+28+t.length*76+(n.length?36+n.length*76:0)+80,top=Math.max(700,1920-ph-84);cv.width=W;cv.height=top+ph+84;
 const mix=p=>{const a=[1,3,5].map(i=>parseInt(color.slice(i,i+2),16)),z=[20,12,18];return `rgb(${a.map((v,i)=>Math.round(v*p+z[i]*(1-p)))})`};
 const s=1.12,y=(960-960*s)-y0/100*1920;g.fillStyle='#101626';g.fillRect(0,0,W,cv.height);g.drawImage(im,(W-W*s)/2,y,W*s,1920*s);
 const env=()=>{g.beginPath();g.moveTo(0,cv.height);g.lineTo(0,top+58);g.arcTo(0,top,58,top,58);g.lineTo(W-58,top);g.arcTo(W,top,W,top+58,58);g.lineTo(W,cv.height)},gr=g.createLinearGradient(0,top,0,cv.height);gr.addColorStop(0,mix(.84));gr.addColorStop(.6,mix(.68));
 g.save();g.shadowColor='#0008';g.shadowBlur=70;g.fillStyle=gr;env();g.fill();g.restore();g.strokeStyle='#d9bb78';g.lineWidth=4;env();g.stroke();
 const px=42,py=top+42,pw=W-84;g.save();g.shadowColor='#0008';g.shadowBlur=50;g.shadowOffsetY=16;g.fillStyle='#fffcf7';g.beginPath();g.roundRect(px,py,pw,ph,8);g.fill();g.restore();
 const foil=(o,r,lw,cl)=>{const a=px+o,b=py+o,e=px+pw-o,f=py+ph-o,q=Math.PI/2;g.strokeStyle=cl;g.lineWidth=lw;g.beginPath();g.arc(a,b,r,q,0,true);g.arc(e,b,r,2*q,q,true);g.arc(e,f,r,3*q,2*q,true);g.arc(a,f,r,0,3*q,true);g.closePath();g.stroke()};
 foil(29,46,4.6,'#b48a3c');foil(43,46,2.2,'#cfae6c');g.fillStyle='#b48a3c';for(const a of [px+40,px+pw-40])for(const b of [py+40,py+ph-40]){g.beginPath();g.arc(a,b,6,0,7);g.fill()}
 g.textAlign='center';g.textBaseline='middle';let yy=py+112;const put=(ls,font,cl,lh)=>{g.font=font;g.fillStyle=cl;for(const l of ls){g.fillText(l.trim(),W/2,yy+lh/2);yy+=lh}};
 put(h,L,color,94);yy+=28;put(t,B,'#2b2622',76);yy+=36;put(n,S,'#2b2622',76);
 return new Promise(r=>cv.toBlob(r,'image/jpeg',.92))};
