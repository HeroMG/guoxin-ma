(() => {
  'use strict';
  const section=document.getElementById('method');
  if(!section)return;
  const ns='http://www.w3.org/2000/svg',flows=[],visible=new Set();
  const node=(tag,attrs)=>{const n=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs||{}))n.setAttribute(k,String(v));return n;};
  const svgs=[...section.querySelectorAll('.core-method-fork,.core-recovery-svg')];
  for(const [index,svg] of svgs.entries()){
    const defs=node('defs'),gradient=node('radialGradient',{id:'flowGlow'+index});
    gradient.append(node('stop',{offset:'0%','stop-color':'#e9fff6','stop-opacity':'.8'}),node('stop',{offset:'28%','stop-color':'#a4efd0','stop-opacity':'.5'}),node('stop',{offset:'100%','stop-color':'#86dfc5','stop-opacity':'0'}));
    defs.append(gradient);svg.append(defs);
    const paths=svg.matches('.core-method-fork')?svg.querySelectorAll('.core-flow-base'):svg.querySelectorAll('.core-flow,.core-rollout-base');
    let order=0;
    for(const source of paths){
      // A single glow crosses each connection, while its underlying arrow stays solid.
      for(const segment of source.getAttribute('d').match(/[Mm][^Mm]*/g)||[]){
        const path=node('path',{d:segment,fill:'none',stroke:'none','aria-hidden':'true'});
        svg.append(path);
        let length;try{length=path.getTotalLength();}catch(_){path.remove();continue;}
        if(length<5){path.remove();continue;}
        const light=node('g',{class:'flow-light','aria-hidden':'true'});
        light.append(node('circle',{r:'11',fill:'url(#flowGlow'+index+')'}),node('circle',{r:'2.1',fill:'#dcfff1'}));
        svg.append(light);
        flows.push({svg,path,light,length,delay:(order*.68+index*.25)%5,duration:Math.max(.75,Math.min(2.0,length/200))});order++;
      }
    }
  }
  const preference=matchMedia('(prefers-reduced-motion: reduce)');
  let frame=0,previous=0,elapsed=0;
  const enabled=()=>visible.size>0&&!document.hidden&&!preference.matches&&!document.body.classList.contains('motion-paused');
  function tick(now){
    if(!enabled()){frame=0;previous=0;return;}
    if(previous)elapsed+=(now-previous)/1000;
    previous=now;
    for(const f of flows){
      if(!visible.has(f.svg)){f.light.style.opacity=0;continue;}
      const local=(elapsed+6-f.delay)%6,p=local/f.duration;
      if(p>1){f.light.style.opacity=0;continue;}
      const pos=f.path.getPointAtLength(f.length*p);
      f.light.setAttribute('transform','translate('+pos.x+' '+pos.y+')');
      f.light.style.opacity=Math.min(1,p*7,(1-p)*7)*.95;
    }
    frame=requestAnimationFrame(tick);
  }
  function refresh(){
    if(enabled()){if(!frame)frame=requestAnimationFrame(tick);}
    else{cancelAnimationFrame(frame);frame=0;previous=0;for(const f of flows)f.light.style.opacity=0;}
  }
  if('IntersectionObserver' in window){
    const observer=new IntersectionObserver(entries=>{for(const e of entries){if(e.isIntersecting)visible.add(e.target);else visible.delete(e.target);}refresh();},{threshold:0});
    svgs.forEach(svg=>observer.observe(svg));
  }else{svgs.forEach(svg=>visible.add(svg));refresh();}
  new MutationObserver(refresh).observe(document.body,{attributes:true,attributeFilter:['class']});
  document.addEventListener('visibilitychange',refresh);preference.addEventListener('change',refresh);
})();
