(() => {
  'use strict';
  const scene=document.getElementById('responseAnimation');
  if(!scene)return;
  const byId=id=>document.getElementById(id);
  const origin={x:48,y:132};
  const specs=[
    {name:'child',x:213,y:78,color:'#8ccfb6',draw:0,project:2.3},
    {name:'bicycle',x:263,y:106,color:'#9abde7',draw:.2,project:3.8},
    {name:'reverses',x:128,y:212,color:'#f0b08f',draw:.4,project:5.3}
  ].map(s=>{const group=byId('response-'+s.name);return {...s,group,vector:group.querySelector('.response-vector'),label:group.querySelector('text'),drop:group.querySelector('.response-drop'),share:group.querySelector('.response-share'),landing:group.querySelector('.response-landing'),word:scene.querySelector('.token-'+s.name)};});
  const svg=scene.querySelector('.core-response-svg'),output=byId('responseOutput'),outputLabel=byId('responseOutputLabel');
  const current=byId('responseProjectionLabel'),currentText=current.querySelector('text');
  const capBar=byId('responseCapBar'),realBar=byId('responseRealBar');
  const capValue=byId('responseCapValue'),realValue=byId('responseRealValue'),gapValue=byId('responseGapValue');
  const measurements=scene.querySelector('.core-gap-example');
  const clamp=x=>Math.max(0,Math.min(1,x));
  const ramp=(t,a,b)=>{const v=clamp((t-a)/(b-a));return v*v*(3-2*v);};
  const vectorProgress=(spec,t)=>ramp(t,spec.draw,spec.draw+1.05);
  const set=(node,attrs)=>{for(const [key,value] of Object.entries(attrs))node.setAttribute(key,String(value));};
  let activeName='';
  function render(t){
    const fade=1-ramp(t,9.4,10.1);
    svg.style.opacity=fade;measurements.style.opacity=fade;
    const aggregate=ramp(t,1.55,2.15);
    set(output,{x2:origin.x+(520-origin.x)*aggregate,opacity:aggregate});
    outputLabel.style.opacity=aggregate;
    const active=t>=5.3?2:t>=3.8?1:0;
    const chosen=specs[active];
    if(activeName!==chosen.name){activeName=chosen.name;currentText.textContent=chosen.name+' · projected response';current.style.color=chosen.color;}
    current.style.opacity=ramp(t,2.3,2.6);
    for(let i=0;i<specs.length;i++){
      const s=specs[i],grow=vectorProgress(s,t),drop=ramp(t,s.project,s.project+.65),share=ramp(t,s.project+.35,s.project+1.3);
      set(s.vector,{x2:origin.x+(s.x-origin.x)*grow,y2:origin.y+(s.y-origin.y)*grow,opacity:grow*(t<2.3||active===i?1:.48)});
      s.label.style.opacity=grow*(t<2.3||active===i?1:.55);
      s.word.style.opacity=t<2.3||active===i?'1':'.58';
      set(s.drop,{y2:s.y+(origin.y-s.y)*drop,opacity:drop*(active===i?.75:.1)});
      set(s.share,{x2:origin.x+(s.x-origin.x)*share,opacity:share*(active===i?1:.08)});
      s.landing.style.opacity=share*(active===i?1:.08);
    }
    // Synchronize the reveal of Cap with reverses itself, independently of the
    // later aggregate arrow. The final normalized measurements remain unchanged.
    const cap=vectorProgress(specs[2],t),real=ramp(t,5.65,6.6);
    capBar.style.transform='scaleX('+cap+')';realBar.style.transform='scaleX('+real+')';
    capValue.textContent=(3.81*cap).toFixed(2)+'%';realValue.textContent=(2.50*real).toFixed(2)+'%';
    gapValue.style.opacity=ramp(t,6.6,7.05);
  }
  const preference=matchMedia('(prefers-reduced-motion: reduce)');
  let visible=false,elapsed=0,previous=0,frame=0;
  const canRun=()=>visible&&!document.hidden&&!document.body.classList.contains('motion-paused')&&!preference.matches;
  function tick(now){
    if(!canRun()){frame=0;previous=0;return;}
    if(previous)elapsed+=(now-previous)/1000;
    previous=now;render(elapsed%10.5);frame=requestAnimationFrame(tick);
  }
  function refresh(){
    if(preference.matches||(elapsed===0&&document.body.classList.contains('motion-paused'))){cancelAnimationFrame(frame);frame=0;previous=0;render(8);return;}
    if(canRun()){if(!frame)frame=requestAnimationFrame(tick);}
    else{cancelAnimationFrame(frame);frame=0;previous=0;}
  }
  render(preference.matches?8:0);
  if('IntersectionObserver' in window)new IntersectionObserver(entries=>{visible=entries[0].isIntersecting&&entries[0].intersectionRatio>=.15;refresh();},{threshold:.15}).observe(scene);
  else{visible=true;refresh();}
  new MutationObserver(refresh).observe(document.body,{attributes:true,attributeFilter:['class']});
  document.addEventListener('visibilitychange',refresh);preference.addEventListener('change',refresh);
})();
