(() => {
  'use strict';
  const cases=window.CORE_CASES||[], demo=window.CORE_DEMO_TIMELINE||window.CORE_DEMO_V9||window.CORE_DEMO||{};
  const $=id=>document.getElementById(id), roles=['base','zero','self'], labels=['Base','CoRe-zero','CoRe-self'];
  const models={hy:'HunyuanVideo',ltx:'LTX-2.3',h3:'MiniMax-H3'};
  const names=[...new Set(cases.map(c=>c.chapter))];
  const shortNames=['Motion','Interactions','Expression','Camera','Transformations','Counts'];
  const descriptions=['Stops, reversals, and precise paths.','Who acts, what moves, and which object goes where.','Subtle expressions and specific human actions.','The requested viewpoint, movement, and framing.','Changes that unfold over time.','Exact counts, states, and constraints.'];
  const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
  let motion=!reduced,galleryPlaying=!reduced,demoPlaying=false,heroVisible=true;
  const controllers=[],heroVideos=[];
  const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;};
  const speed=()=>Number($('globalSpeed')?.value)||1.5;
  function promptContent(c){
    const text=c.prompt,ranges=[];
    for(const phrase of c.highlights||[]){let from=0,at;while(phrase&&(at=text.toLowerCase().indexOf(phrase.toLowerCase(),from))>=0){ranges.push([at,at+phrase.length]);from=at+phrase.length;}}
    ranges.sort((a,b)=>a[0]-b[0]);const merged=[];
    for(const r of ranges){const p=merged.at(-1);if(p&&r[0]<=p[1])p[1]=Math.max(p[1],r[1]);else merged.push([...r]);}
    const f=document.createDocumentFragment();let at=0;
    for(const [a,b] of merged){f.append(text.slice(at,a),el('mark','',text.slice(a,b)));at=b;}f.append(text.slice(at));return f;
  }
  class Comparison{
    constructor(c,card,videos,range,button,time){
      Object.assign(this,{c,card,videos,range,button,time});
      this.loaded=false;this.visible=false;this.active=false;this.wanted=false;this.manualPause=false;this.buffering=false;this.epoch=0;this.raf=0;this.scrubbing=false;
      videos.forEach(v=>{
        v.addEventListener('loadedmetadata',()=>{this.setRates();if(v.videoWidth&&v.videoHeight)v.parentElement.style.aspectRatio=v.videoWidth+' / '+v.videoHeight;});v.addEventListener('waiting',()=>this.wait());v.addEventListener('canplay',()=>this.resumeBuffer());
        v.addEventListener('error',()=>{this.stop();card.classList.add('media-error');button.textContent='Video unavailable';});v.addEventListener('click',()=>this.toggle());
      });
      button.addEventListener('click',()=>this.toggle());
      range.addEventListener('pointerdown',()=>{this.scrubbing=true;this.resumeAfterSeek=this.wanted;this.stop();});
      range.addEventListener('input',()=>{this.load();this.seek(Number(range.value));});
      range.addEventListener('change',()=>{this.scrubbing=false;if(this.resumeAfterSeek){this.resumeAfterSeek=false;this.play();}});
    }
    durations(){return this.videos.map((v,i)=>Number.isFinite(v.duration)&&v.duration>0?v.duration:(this.c.durations?.[roles[i]]||5));}
    load(){if(this.loaded)return;this.loaded=true;this.videos.forEach((v,i)=>{v.src=this.c.videos[roles[i]];v.load();});}
    setRates(){const d=this.durations();d.forEach((duration,i)=>this.videos[i].playbackRate=speed()*duration/d[0]);}
    update(t){t=Math.max(0,Math.min(5,t));this.range.value=t.toFixed(3);this.range.style.setProperty('--progress',t*20+'%');this.range.setAttribute('aria-valuetext',t.toFixed(1)+' of 5 seconds');this.time.textContent=t.toFixed(1)+' / 5s';}
    seek(t){const p=Math.max(0,Math.min(1,t/5));this.durations().forEach((d,i)=>{try{this.videos[i].currentTime=Math.min(p*d,d-.002);}catch(_){}});this.update(p*5);}
    stop(manual=false){this.epoch++;this.active=false;this.wanted=false;this.buffering=false;cancelAnimationFrame(this.raf);this.videos.forEach(v=>v.pause());this.button.textContent='Play';this.button.setAttribute('aria-pressed','false');this.card.classList.remove('is-playing');if(manual)this.manualPause=true;}
    async play(){
      if(this.active||this.wanted||document.hidden)return;
      this.load();if(this.videos.some(v=>v.error))return;
      this.manualPause=false;this.wanted=true;const epoch=++this.epoch,d=this.durations();
      if(this.videos[0].currentTime/d[0]>.995)this.seek(0);this.setRates();
      const results=await Promise.allSettled(this.videos.map(v=>v.play()));
      if(epoch!==this.epoch||!this.wanted)return;
      if(results.some(r=>r.status==='rejected')){this.stop();return;}
      this.active=true;this.buffering=false;this.button.textContent='Pause';this.button.setAttribute('aria-pressed','true');this.card.classList.add('is-playing');this.tick();
    }
    toggle(){if(this.wanted||this.active)this.stop(true);else{if(demoPlaying)$('fullDemo').pause();this.play();}}
    wait(){if(!this.active||!this.wanted)return;const d=this.durations();this.bufferTime=Math.min(...this.videos.map((v,i)=>v.currentTime/d[i]))*5;this.active=false;this.buffering=true;cancelAnimationFrame(this.raf);this.videos.forEach(v=>v.pause());}
    resumeBuffer(){if(this.buffering&&this.wanted&&this.videos.every(v=>v.readyState>=3||v.ended)){this.buffering=false;this.wanted=false;this.seek(this.bufferTime);this.play();}}
    tick(){
      if(!this.active)return;if(this.videos.some(v=>v.readyState<3&&!v.ended)){this.wait();return;}
      const d=this.durations(),p=this.videos.map((v,i)=>v.currentTime/d[i]);this.update(Math.min(...p)*5);
      if(p.every((x,i)=>x>.997||this.videos[i].ended)){this.stop();this.seek(0);if(this.visible&&galleryPlaying&&motion&&!demoPlaying&&!this.manualPause)this.play();return;}
      if(p[0]<.98)for(let i=1;i<3;i++)if(Math.abs(p[i]-p[0])>.022&&!this.videos[i].seeking)this.videos[i].currentTime=p[0]*d[i];
      this.raf=requestAnimationFrame(()=>this.tick());
    }
    visibility(visible){this.visible=visible;if(visible&&galleryPlaying&&motion&&!demoPlaying&&!this.manualPause&&!this.scrubbing)this.play();if(!visible)this.stop();}
  }
  names.forEach((name,index)=>{
    const items=cases.filter(c=>c.chapter===name),section=el('section','category-section');section.id='category-'+(index+1);section.dataset.category=index;
    const heading=el('header','category-heading'),headingText=el('div','category-heading-text');
    headingText.append(el('p','eyebrow',String(index+1).padStart(2,'0')+' / 06'),el('h2','',name),el('p','category-description',descriptions[index]));heading.append(headingText,el('span','category-count',items.length+' cases'));section.append(heading);
    const grid=el('div','case-grid');
    items.forEach((c,i)=>{
      const card=el('article','case-card');card.id='case-'+c.id;
      const h=el('header','case-header'),title=el('div','case-title-group');title.append(el('span','case-model',models[c.model]||c.model),el('h3','',c.title));h.append(title,el('span','case-index',String(i+1).padStart(2,'0')+' / '+String(items.length).padStart(2,'0')));
      const prompt=el('p','prompt');prompt.append(promptContent(c));const triplet=el('div','triplet');
      const videos=roles.map((role,j)=>{
        const figure=el('figure','video-panel '+role+'-panel'),caption=el('figcaption');
        if(j>0){const star=el('span','method-star','✦');star.setAttribute('aria-hidden','true');caption.append(star);}
        caption.append(el('span','',labels[j]));figure.append(caption);const wrap=el('div','video-wrap'),v=el('video');
        const dimensions=c.dimensions?.[role];if(dimensions){wrap.style.aspectRatio=dimensions.width+' / '+dimensions.height;v.width=dimensions.width;v.height=dimensions.height;}
        v.muted=true;v.playsInline=true;v.preload='none';v.poster=c.posters[role];v.setAttribute('aria-label',labels[j]+': '+c.title);wrap.append(v);figure.append(wrap);triplet.append(figure);return v;
      });
      const controls=el('div','case-controls'),button=el('button','case-play','Play'),reset=el('button','case-reset','Replay');
      button.type=reset.type='button';button.setAttribute('aria-label','Play or pause '+c.title);button.setAttribute('aria-pressed','false');reset.setAttribute('aria-label','Replay '+c.title);
      const timeline=el('div','case-timeline'),range=el('input','case-range'),ticks=el('div','case-ticks');range.type='range';range.min='0';range.max='5';range.step='.01';range.value='0';range.setAttribute('aria-label','Timeline: '+c.title);
      for(let k=0;k<=5;k++)ticks.append(el('span','',k+'s'));timeline.append(range,ticks);const time=el('span','case-time','0.0 / 5s');controls.append(button,reset,timeline,time);card.append(h,prompt,triplet,controls);grid.append(card);
      const ctl=new Comparison(c,card,videos,range,button,time);controllers.push(ctl);reset.addEventListener('click',()=>{ctl.load();ctl.stop();ctl.seek(0);ctl.play();});
    });
    section.append(grid);$('caseGallery').append(section);const link=el('a','category-link',shortNames[index]);link.href='#'+section.id;link.dataset.category=index;$('categoryNav').append(link);
  });
  const nearObserver=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){controllers.find(c=>c.card===e.target)?.load();nearObserver.unobserve(e.target);}}),{rootMargin:'450px 0px'});
  const visibleObserver=new IntersectionObserver(entries=>entries.forEach(e=>controllers.find(c=>c.card===e.target)?.visibility(e.isIntersecting&&e.intersectionRatio>.12)),{threshold:[0,.12,.3,.65]});
  controllers.forEach(c=>{nearObserver.observe(c.card);visibleObserver.observe(c.card);});
  const categoryObserver=new IntersectionObserver(entries=>{const shown=entries.filter(e=>e.isIntersecting);if(!shown.length)return;const target=shown[0].target.dataset.category;$('categoryNav').querySelectorAll('a').forEach(a=>{a.classList.toggle('is-active',a.dataset.category===target);a.setAttribute('aria-current',a.dataset.category===target?'location':'false');});},{rootMargin:'-15% 0px -70% 0px',threshold:0});
  document.querySelectorAll('.category-section').forEach(s=>categoryObserver.observe(s));
  function refreshGallery(){controllers.forEach(c=>c.visibility(c.visible));}
  function refreshButtons(){$('globalPlayback').textContent=galleryPlaying?'Pause videos':'Play videos';$('globalPlayback').setAttribute('aria-pressed',String(galleryPlaying));if($('motionToggle')){$('motionToggle').textContent=motion?'Pause motion':'Enable motion';$('motionToggle').setAttribute('aria-pressed',String(!motion));}document.body.classList.toggle('motion-paused',!motion);}
  $('globalPlayback').addEventListener('click',()=>{galleryPlaying=!galleryPlaying;if(galleryPlaying){motion=true;controllers.forEach(c=>c.manualPause=false);refreshGallery();}else controllers.forEach(c=>c.stop());refreshButtons();refreshHero();});
  $('globalSpeed').addEventListener('change',()=>controllers.forEach(c=>c.setRates()));
  for(let row=1;row<=4;row++){
    const line=el('div','mosaic-row');for(let copy=0;copy<2;copy++){
      const v=el('video','mosaic-strip');v.muted=true;v.playsInline=true;v.loop=true;v.preload='metadata';v.poster='assets/hero-row-'+row+'.jpg?v=20261124-4';v.src='assets/hero-row-'+row+'.mp4?v=20261124-4';v.playbackRate=1;v.width=1992;v.height=180;line.append(v);heroVideos.push(v);
    }$('heroMosaic').append(line);
  }
  function refreshHero(){heroVideos.forEach(v=>{if(heroVisible&&motion&&!document.hidden&&!demoPlaying)v.play().catch(()=>{});else v.pause();});}
  new IntersectionObserver(entries=>{heroVisible=entries[0].isIntersecting;refreshHero();},{threshold:0}).observe($('top'));
  $('motionToggle')?.addEventListener('click',()=>{motion=!motion;if(!motion){controllers.forEach(c=>c.stop());pauseOverview();}else{refreshGallery();resumeOverview();}refreshButtons();refreshHero();});
  const full=$('fullDemo');full.autoplay=false;full.defaultMuted=false;full.muted=false;full.volume=.75;full.src=demo.src||'assets/core-demo.mp4';full.poster=demo.poster||'';full.defaultPlaybackRate=1;full.playbackRate=1;
  let fullVisible=false,fullManualPause=false,suppressPause=false,wantsSound=true,audioBlocked=false,playAttempt=0,expectedMuted=false,expectedVolume=full.volume;
  const mayPlayOverview=()=>fullVisible&&motion&&!document.hidden&&!fullManualPause;
  function soundStatus(){const enabled=!full.muted&&full.volume>0;$('demoSound').textContent=enabled?'Mute sound':'Enable sound';$('demoSound').setAttribute('aria-pressed',String(enabled));}
  function muteOverview(value){expectedMuted=value;full.muted=value;soundStatus();}
  function pauseOverview(){playAttempt++;if(!full.paused){suppressPause=true;full.pause();}}
  async function resumeOverview(userGesture=false){
    if(!mayPlayOverview())return;
    const attempt=++playAttempt;
    if(userGesture)audioBlocked=false;
    muteOverview(!wantsSound||audioBlocked);
    try{await full.play();}
    catch(error){
      if(attempt!==playAttempt||!mayPlayOverview())return;
      if(error.name==='NotAllowedError'&&wantsSound&&!full.muted){
        audioBlocked=true;muteOverview(true);
        try{await full.play();}catch(_){return;}
      }else return;
    }
    if(!mayPlayOverview())pauseOverview();
  }
  new IntersectionObserver(entries=>{fullVisible=entries[0].isIntersecting&&entries[0].intersectionRatio>.28;if(fullVisible)resumeOverview();else pauseOverview();},{threshold:[0,.28,.5]}).observe(full);
  $('demoSound')?.addEventListener('click',()=>{
    wantsSound=full.muted||full.volume===0;audioBlocked=false;
    if(wantsSound&&full.volume===0){expectedVolume=.75;full.volume=.75;}
    muteOverview(!wantsSound);
    if(wantsSound&&!fullManualPause)resumeOverview(true);
  });
  full.addEventListener('volumechange',()=>{
    // Honor explicit choices made through native video controls as well.
    if(full.muted!==expectedMuted||full.volume!==expectedVolume){wantsSound=!full.muted&&full.volume>0;audioBlocked=false;expectedMuted=full.muted;expectedVolume=full.volume;}
    soundStatus();
  });
  function unlockOverviewSound(event){
    if(!event.isTrusted||!wantsSound||!audioBlocked)return;
    if(event.target.closest?.('#demoSound,#motionToggle,.gallery-playback,.case-controls,video'))return;
    audioBlocked=false;
    if(mayPlayOverview())resumeOverview(true);
  }
  document.addEventListener('pointerup',unlockOverviewSound,{passive:true});
  document.addEventListener('keydown',unlockOverviewSound);
  soundStatus();
  const demoChapters=demo.chapters||[],demoCases=demo.cases||[],chapterButtons=[];let currentChapter=-2;
  const getStart=c=>Number(c.start??c.start_time??0),getEnd=c=>Number(c.end??c.end_time??0),getChapter=c=>c.chapter??c.category??c.name??c.title;
  demoChapters.forEach((c,i)=>{
    const b=el('button','demo-chapter');b.type='button';b.append(el('span','chapter-fill'),el('span','chapter-label',shortNames[i]||getChapter(c)));b.setAttribute('aria-label','Jump to '+getChapter(c));b.addEventListener('click',()=>{full.currentTime=getStart(c);full.play().catch(()=>{});});$('demoChapters').append(b);chapterButtons.push(b);
  });
  function demoUpdate(){
    const t=full.currentTime,ci=demoChapters.findIndex(c=>t>=getStart(c)&&t<getEnd(c));
    chapterButtons.forEach((b,i)=>{const c=demoChapters[i],p=Math.max(0,Math.min(1,(t-getStart(c))/(getEnd(c)-getStart(c))));b.style.setProperty('--progress',p*100+'%');b.classList.toggle('is-active',ci===i);b.classList.toggle('is-complete',p===1);});
    if(ci!==currentChapter){
      currentChapter=ci;$('demoCaseTrack').replaceChildren();if(ci>=0){const category=demoChapters[ci],relevant=demoCases.filter(c=>getStart(c)>=getStart(category)&&getStart(c)<getEnd(category));
        relevant.forEach((c,i)=>{const b=el('button','demo-case-step');b.type='button';b.dataset.start=getStart(c);b.dataset.end=getEnd(c);b.append(el('span','case-step-fill'),el('span','case-step-label',String(i+1).padStart(2,'0')));b.title=c.title||'Case '+(i+1);b.setAttribute('aria-label','Jump to '+b.title);b.addEventListener('click',()=>{full.currentTime=getStart(c);full.play().catch(()=>{});});$('demoCaseTrack').append(b);});
      }
    }
    $('demoCaseTrack').querySelectorAll('button').forEach(b=>{const a=Number(b.dataset.start),z=Number(b.dataset.end),p=Math.max(0,Math.min(1,(t-a)/(z-a)));b.style.setProperty('--progress',p*100+'%');b.classList.toggle('is-active',t>=a&&t<z);});
    const current=demoCases.find(c=>t>=getStart(c)&&t<getEnd(c));$('demoStatus').textContent=current?getChapter(current)+' · '+current.title:ci>=0?getChapter(demoChapters[ci]):t<8?'Mind the Realization Gap':'Condition Recovery';
  }
  full.addEventListener('timeupdate',demoUpdate);full.addEventListener('loadedmetadata',demoUpdate);
  full.addEventListener('play',()=>{fullManualPause=false;if(wantsSound&&!audioBlocked&&full.muted)muteOverview(false);demoPlaying=true;controllers.forEach(c=>c.stop());refreshHero();});
  full.addEventListener('pause',()=>{if(fullVisible&&!suppressPause&&!document.hidden&&motion&&!full.ended)fullManualPause=true;suppressPause=false;demoPlaying=false;refreshGallery();refreshHero();});
  $('demoRate')?.addEventListener('change',e=>full.playbackRate=Number(e.target.value));
  if($('demoDuration'))$('demoDuration').textContent=Math.floor((demo.duration||155)/60)+':'+String(Math.round((demo.duration||155)%60)).padStart(2,'0')+' · 32 cases · 6 categories';
  document.addEventListener('visibilitychange',()=>{if(document.hidden){controllers.forEach(c=>c.stop());heroVideos.forEach(v=>v.pause());pauseOverview();}else{refreshHero();refreshGallery();resumeOverview();}});
  const revealTargets=document.querySelectorAll('.section:not(.gallery-intro),.category-heading,.case-card');
  if(!reduced&&'IntersectionObserver' in window){
    document.documentElement.classList.add('reveal-ready');
    const revealObserver=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('is-revealed');revealObserver.unobserve(e.target);}}),{threshold:.045,rootMargin:'0px 0px -24px 0px'});
    revealTargets.forEach(n=>{n.classList.add('reveal');revealObserver.observe(n);});
    const methodSection=$('method');if(methodSection)new IntersectionObserver(entries=>methodSection.classList.toggle('flow-visible',entries[0].isIntersecting),{threshold:.05}).observe(methodSection);
  }
  refreshButtons();refreshHero();demoUpdate();
})();
