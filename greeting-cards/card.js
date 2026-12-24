{const $=i=>document.getElementById(i),b=document.body,m=+b.dataset.m,k=b.dataset.k,c=CARDS[m],x=c[k];
// 다른 언어 카드는 페이지에서 window.L10N으로 글과 안내말을 정한다
const U=window.L10N||{tip:c.o+' 눌러 보세요',open:c.o+' 눌러 카드 열기',alt:x.a,from:n=>'보내는 사람 '+n,sign:n=>n+' 드림',on:'음악 켜기',off:'음악 끄기'};
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
b.style.setProperty('--c',c.c);b.style.setProperty('--y',x.y);
Object.assign($('hot').style,{left:x.h[0]+'%',top:x.h[1]+'%',width:x.h[2]+'%',height:x.h[2]*.5625+'%'});$('flash').style.top=x.h[1]+'%';
$('im').alt=U.alt;$('tip').textContent=U.tip;$('hot').setAttribute('aria-label',U.open);
const text=()=>{const r=unpack(location.hash.slice(1)),d={...(U.card||base(m,k,r.w)),...r};$('hi').textContent=d.hi;$('by').textContent=d.by&&U.from(d.by);$('lt').textContent=d.lt;$('tx').textContent=d.tx;$('sg').textContent=d.by&&U.sign(d.by)};
text();addEventListener('hashchange',text);
const au=m===11?new Audio('../carol.mp3'):null;let on=true;if(au){au.loop=true;au.volume=.6}
const snd=()=>$('snd').textContent=au&&!au.paused?U.off:U.on,play=()=>au.play().catch(()=>{}).then(snd);
$('snd').onclick=()=>{on=au.paused;on?play():(au.pause(),snd())};
document.addEventListener('visibilitychange',()=>{if(!au||$('snd').hidden)return;document.hidden?au.pause():on&&play()});
window.show=o=>{b.classList.add('rdy');b.classList.toggle('open',o);$('letter').scrollTop=0};
$('hot').onclick=()=>{show(true);$('letter').focus({preventScroll:true});if(au&&on){$('snd').hidden=false;play()}};
$('again').onclick=()=>{show(false);$('hot').focus({preventScroll:true})};
const f=c.f,fx=$('fx'),g=fx.getContext('2d'),P=[...Array({snow:65,fly:22,dust:30}[f]||18)].map((_,i)=>({x:Math.random(),y:Math.random(),z:.4+Math.random(),a:Math.random()*6.3,i}));let W=1,H=1;
function tick(t){g.clearRect(0,0,W,H);t/=1000;for(const p of P){const s=Math.sin(t*.8+p.a);let r=p.z*W/170;g.globalAlpha=.8;
 if(f==='snow'){p.y+=.0007*p.z;p.x+=s*.0004;g.fillStyle='#fff';g.globalAlpha=.35+.28*p.z}
 else if(f==='petal'||f==='leaf'){p.y+=.0009*p.z;p.x+=.0005+s*.0006;g.fillStyle=f==='petal'?'#ffc4d6':['#d9481f','#f0a020','#b8301c'][p.i%3];r*=2.2}
 else{p.y-=.0003*p.z;p.x+=s*.0004;g.fillStyle='#ffe08a';g.globalAlpha=Math.max(0,.25+.6*Math.sin(t*1.4+p.a*3));r*=f==='fly'?1.5:.7}
 if(p.y>1.05)p.y=-.05;if(p.y<-.05)p.y=1.05;if(p.x>1.05)p.x=-.05;if(p.x<-.05)p.x=1.05;
 g.beginPath();f==='petal'||f==='leaf'?g.ellipse(p.x*W,p.y*H,r,r*(.35+.35*Math.abs(s)),t*.6+p.a,0,7):g.arc(p.x*W,p.y*H,r,0,7);g.fill()}
 if(!calm)requestAnimationFrame(tick)}
new ResizeObserver(()=>{const d=Math.min(2,devicePixelRatio||1);W=fx.width=fx.clientWidth*d;H=fx.height=fx.clientHeight*d;if(calm)tick(0)}).observe(fx);if(!calm)requestAnimationFrame(tick)}

// 입체 배경: 그림(img)의 원근 지도(img/d-*)로 카메라가 천천히 도는 것처럼 보여 준다. 안 되는 기기에서는 원래 그림이 그대로 보인다
{const im=document.getElementById('im'),pic=document.getElementById('pic'),hot=document.getElementById('hot'),cv=document.createElement('canvas'),gl=!matchMedia('(prefers-reduced-motion:reduce)').matches&&cv.getContext('webgl',{alpha:false,antialias:false});
if(gl){const dm=new Image;dm.src=im.src.replace(/([^/]+)$/,'d-$1');
const VS='attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
const FS=`precision highp float;varying vec2 v;uniform sampler2D I,D;uniform float t;
vec2 off(float d){vec2 cam=vec2(sin(t*.55),.35*sin(t*.41));return cam*.07*(d-.5)+vec2(sin(t*1.25)*.009*clamp((.8-v.y)*2.,0.,1.),sin(t*1.9)*.0022)*smoothstep(.3,.45,d)*(1.-smoothstep(.62,.8,d));}
void main(){vec2 p=(v-.5)/1.08+.5,u=p;float d=1.,pd=1.,pg=-1.;
for(int i=0;i<24;i++){d=1.-float(i)/23.;u=p+off(d);float g=texture2D(D,u).r-d;if(g>=0.){float k=pg/(pg-g);u=p+off(mix(pd,d,clamp(k,0.,1.)));break;}pd=d;pg=g;}
u=clamp(u,.002,.998);vec3 c=texture2D(I,u).rgb;vec2 q=texture2D(D,u).rg;
float n=sin(u.x*61.+t*2.1+sin(u.y*23.))*sin(u.y*47.-t*1.6+sin(u.x*19.));
c*=1.+q.y*mix(.55*n,.1*sin(t*2.),smoothstep(.3,.45,q.x));gl_FragColor=vec4(c,1.);}`;
const go=()=>{const pr=gl.createProgram();for(const [k,s] of [[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,FS]]){const h=gl.createShader(k);gl.shaderSource(h,s);gl.compileShader(h);gl.attachShader(pr,h)}gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return;gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const a=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
 try{[im,dm].forEach((x,i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,x);for(const q of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,q,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR)})}catch{return}
 gl.uniform1i(gl.getUniformLocation(pr,'I'),0);gl.uniform1i(gl.getUniformLocation(pr,'D'),1);const ut=gl.getUniformLocation(pr,'t');
 cv.id='gl';im.after(cv);im.style.animation='none';const spot=z=>{for(const [s,i] of [['left',0],['top',1]])hot.style[s]=50+(CARDS[+document.body.dataset.m][document.body.dataset.k].h[i]-50)*z+'%'};spot(1.08);
 let live=true,t0,q=1,n0,w0,cnt=0;const off=()=>{live=false;cv.remove();spot(1);im.style.animation=''};cv.addEventListener('webglcontextlost',off);
 const fit=()=>{const r=Math.min(1.5,devicePixelRatio||1)*q;cv.width=Math.min(1080,Math.round(cv.clientWidth*r))||1;cv.height=Math.round(cv.width*16/9);gl.viewport(0,0,cv.width,cv.height)};new ResizeObserver(fit).observe(cv);fit();
 const draw=n=>{if(!live)return;t0??=n;
  // 30장 평균이 초당 20장보다 느리면 화질을 낮추고, 그래도 느리면 원래 그림으로 돌아간다
  if(n-n0<1000){if(++cnt===30){const ms=(n-w0)/30;cnt=0;w0=n;if(ms>50){if(q<.5)return off();q*=.6;fit()}}}else{cnt=0;w0=n}n0=n;gl.uniform1f(ut,(n-t0)/1000);gl.drawArrays(gl.TRIANGLES,0,3);requestAnimationFrame(draw)};requestAnimationFrame(draw)};
Promise.all([im.decode(),dm.decode()]).then(go,()=>{})}}
