{const $=i=>document.getElementById(i),b=document.body,m=+b.dataset.m,k=b.dataset.k,c=CARDS[m],x=c[k];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
b.style.setProperty('--c',c.c);b.style.setProperty('--y',x.y);
Object.assign($('hot').style,{left:x.h[0]+'%',top:x.h[1]+'%',width:x.h[2]+'%',height:x.h[2]*.5625+'%'});$('flash').style.top=x.h[1]+'%';
$('im').alt=x.a;$('tip').textContent=c.o+' 눌러 보세요';$('hot').setAttribute('aria-label',c.o+' 눌러 카드 열기');
const text=()=>{const r=unpack(location.hash.slice(1)),d={...base(m,k,r.w),...r};$('hi').textContent=d.hi;$('by').textContent=d.by&&'보내는 사람 '+d.by;$('lt').textContent=d.lt;$('tx').textContent=d.tx;$('sg').textContent=d.by&&d.by+' 드림'};
text();addEventListener('hashchange',text);
const au=m===11?new Audio('../carol.mp3'):null;let on=true;if(au){au.loop=true;au.volume=.6}
const snd=()=>$('snd').textContent=au&&!au.paused?'음악 끄기':'음악 켜기',play=()=>au.play().catch(()=>{}).then(snd);
$('snd').onclick=()=>{on=au.paused;on?play():(au.pause(),snd())};
document.addEventListener('visibilitychange',()=>{if(!au||$('snd').hidden)return;document.hidden?au.pause():on&&play()});
window.show=o=>{b.classList.toggle('open',o);$('letter').scrollTop=0};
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
