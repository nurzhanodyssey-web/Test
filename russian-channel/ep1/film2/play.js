const tm=o=>{for(const[a,b,n]of MAP)if(o<=b)return n+Math.max(0,o-a)/SP;return END};
const TL=SH.map(([o,s])=>[o?tm(o):0,s]);let cur=-1;
window.draw=t=>{let i=TL.length-1;while(i&&t<TL[i][0]-1e-6)i--;const[a,s]=TL[i],e=i+1<TL.length?TL[i+1][0]:END,u=t-a,p=C(u/(e-a));if(i!=cur){B.innerHTML=s.bg;cur=i}
const[x,y,z,r]=s.cam(u,p);W.setAttribute('transform',`translate(640 360) scale(${z}) rotate(${r||0}) translate(${-x} ${-y})`);F.innerHTML=s.fg(u,p,t);X.setAttribute('opacity',C((t-(END-.5))/.45))};
window.CUTS=TL.map(x=>x[0]);
