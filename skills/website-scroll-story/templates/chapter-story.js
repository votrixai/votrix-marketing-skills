// Native video chapter controller. The page owns layout and accessible fallback copy.
export class ChapterStory extends EventTarget {
  constructor({stage, scenes, transitions, threshold = 170, playbackRate = 1, cooldown = 420, quiet = 220, returnMode = 'still', reduced = matchMedia('(prefers-reduced-motion: reduce)')}) {
    super();
    if (!stage || scenes.length < 2 || transitions.length !== scenes.length - 1) throw new Error('A story needs ordered scenes and one transition per neighboring pair');
    if(!Number.isFinite(playbackRate)||playbackRate<=0)throw new Error('Playback rate must be a positive number');
    Object.assign(this, {stage, scenes, transitions, threshold, playbackRate, cooldown, quiet, returnMode, reduced});
    this.state = {index:0, phase:'idle', amount:0, direction:0, transitions:0, lastError:null};
    this.awaitFreshGesture=false;this.arrivalDirection=0;this.lastInput = -Infinity; this.acceptAfter = 0; this.movies = new Map(); this.sourceChoice = new Map(); this.stillImages = new Map(); this.shown = null;
    this.downloads = new Map(); this.downloadQueue = []; this.activeDownloads = 0; this.downloadLimit = 2;
    this.abort = new AbortController(); this.navigation = false; this.disposed = false;
    const listen = (target,name,fn,options={})=>target.addEventListener(name,fn,{...options,signal:this.abort.signal});
    listen(stage,'wheel',e=>{if(this.editable(e.target))return;e.preventDefault();this.feed(e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?innerHeight:1));},{passive:false});
    let touch = null;
    listen(stage,'touchstart',e=>{touch=this.editable(e.target)?null:e.touches[0].clientY;},{passive:true});
    listen(stage,'touchmove',e=>{if(touch===null)return;e.preventDefault();const y=e.touches[0].clientY;this.feed((touch-y)*1.25);touch=y;},{passive:false});
    listen(stage,'touchend',()=>{touch=null;},{passive:true});
    listen(stage,'touchcancel',()=>{touch=null;},{passive:true});
    listen(window,'keydown',e=>{if(this.editable(e.target)||e.repeat)return;const d=['ArrowDown','PageDown',' '].includes(e.key)?1:['ArrowUp','PageUp'].includes(e.key)?-1:0;if(d){e.preventDefault();this.feed(d*this.threshold);}});
    listen(document,'visibilitychange',()=>{if(this.state.phase==='playing'&&this.shown){if(document.hidden)this.shown.pause();else this.shown.play().catch(e=>this.playFailure?.(e));}});
  }
  editable(target) {return !!document.querySelector('dialog[open]') || !!target.closest('input,textarea,select,button,a,[contenteditable],[data-story-scroll]');}
  emit() {this.dispatchEvent(new CustomEvent('statechange',{detail:this.snapshot()}));}
  snapshot() {const downloads=[...this.downloads.values()];return {...this.state,downloads:{total:downloads.length,complete:downloads.filter(x=>x.status==='complete').length,failed:downloads.filter(x=>x.status==='failed').length,error:downloads.find(x=>x.status==='failed')?.error||null,active:this.activeDownloads},threshold:this.threshold,playbackRate:this.playbackRate,videoTime:this.shown?.currentTime||0,videoWidth:this.shown?.videoWidth||0,videoHeight:this.shown?.videoHeight||0};}
  reset() {this.state.amount=0;this.state.direction=0;}
  feed(delta) {
    if(this.disposed||!Number.isFinite(delta)||Math.abs(delta)<.2)return;
    const now=performance.now(),gap=now-this.lastInput,direction=Math.sign(delta);this.lastInput=now;
    if(this.navigation||this.state.phase!=='idle')return;
    // Same-direction momentum is discarded. A deliberate reversal is a new
    // gesture, even when its events arrive without the old quiet interval.
    const reversed=this.awaitFreshGesture&&direction!==this.arrivalDirection;
    if(!reversed&&now<this.acceptAfter)return;
    if(this.awaitFreshGesture){
      if(!reversed&&gap<this.quiet)return;
      this.awaitFreshGesture=false;
    }
    const next=this.state.index+direction;
    if(next<0||next>=this.scenes.length){this.reset();this.emit();return;}
    if(direction!==this.state.direction){this.reset();this.state.direction=direction;}
    this.state.amount+=Math.abs(delta);this.emit();
    if(this.state.amount>=this.threshold)void this.transition(direction);
  }
  sources(leg,direction) {
    let sources=this.transitions[leg]?.[direction];if(!sources)return [];
    if(typeof sources==='string')sources=[{src:sources,type:'video/mp4'}];
    const probe=document.createElement('video');
    return sources.filter(x=>!x.type||probe.canPlayType(x.type));
  }
  // Download files independently from the small set of live video decoders.
  download(src,priority=false,retry=false) {
    const url=new URL(src,location.href).href;
    let item=this.downloads.get(url);
    if(item?.status==='failed'&&retry){this.downloads.delete(url);item=null;}
    if(!item){
      item={url,status:'queued',controller:new AbortController()};
      item.promise=new Promise((resolve,reject)=>Object.assign(item,{resolve,reject}));
      item.promise.catch(()=>{}); // Background failures are also exposed in snapshot().
      this.downloads.set(url,item);this.downloadQueue.push(item);
    }
    if(priority&&item.status==='queued'){
      this.downloadQueue=this.downloadQueue.filter(x=>x!==item);this.downloadQueue.unshift(item);
    }
    this.pumpDownloads();return item;
  }
  pumpDownloads() {
    while(!this.disposed&&this.activeDownloads<this.downloadLimit&&this.downloadQueue.length){
      const item=this.downloadQueue.shift();item.status='loading';this.activeDownloads++;
      this.fetchDownload(item).then(()=>{item.status='complete';item.resolve(item);},error=>{
        item.status='failed';item.error=error.message;item.reject(error);
        this.dispatchEvent(new CustomEvent('warmerror',{detail:error.message}));
      }).finally(()=>{this.activeDownloads--;if(!this.disposed){this.pumpDownloads();this.emit();}});
    }
  }
  async fetchDownload(item) {
    const crossOrigin=new URL(item.url).origin!==location.origin;
    const cached=crossOrigin&&navigator.serviceWorker?.controller?.scriptURL.endsWith('/story-cache.js');
    const timer=setTimeout(()=>item.controller.abort(),600000);
    try{
      if(cached){
        const cache=await caches.open('chapter-story-media-v1');
        if(!await cache.match(item.url,{ignoreVary:true})){
          const response=await fetch(item.url,{mode:'no-cors',signal:item.controller.signal});
          if(response.type!=='opaque'&&!response.ok)throw new Error(`Movie request failed (${response.status})`);
          await cache.put(item.url,response);
        }
        item.cached=true;
      }else{
        const response=await fetch(item.url,{signal:item.controller.signal});
        if(!response.ok)throw new Error(`Movie request failed (${response.status})`);
        const blob=await response.blob();
        if(this.disposed)throw new Error('Story closed');
        item.objectURL=URL.createObjectURL(blob);
      }
    }finally{clearTimeout(timer);}
  }
  preloadAll() {
    if(this.disposed||this.reduced.matches)return;
    // The first departure and its return get the two initial download slots.
    for(let leg=0;leg<this.transitions.length;leg++)for(const direction of ['forward','reverse']){
      const candidates=this.sources(leg,direction);
      if(candidates.length)this.download(candidates[this.sourceChoice.get(`${leg}:${direction}`)||0].src);
    }
    this.emit();
  }
  retryDownloads() {
    for(const item of [...this.downloads.values()])if(item.status==='failed')this.download(item.url,false,true);
    this.emit();
  }
  getVideo(leg,direction) {
    const key=`${leg}:${direction}`;
    if(this.movies.has(key))return this.movies.get(key);
    const candidates=this.sources(leg,direction);
    if(!this.transitions[leg]?.[direction])return null;
    if(!candidates.length)throw new Error('This browser cannot decode the available movie. Use the chapter images below.');
    const video=document.createElement('video');
    video.muted=true;video.defaultMuted=true;video.playsInline=true;video.preload='auto';video.setAttribute('muted','');video.setAttribute('playsinline','');video.setAttribute('aria-hidden','true');
    video.dataset.leg=String(leg);video.dataset.direction=direction;
    video._candidateIndex=this.sourceChoice.get(key)||0;video._candidateCount=candidates.length;
    const selected=candidates[video._candidateIndex].src;
    const item=this.download(selected,true,true);video._assetURL=item.url;
    video._download=item.promise.then(asset=>{
      if(video._released)return;
      video._complete=true;video.src=asset.objectURL||asset.url;video.load();
    }).catch(error=>{
      if(video._released)return;
      // CORS/cache failure may still permit native playback. Do not claim the
      // asset is downloaded when using this limited streaming fallback.
      if(new URL(selected,location.href).origin!==location.origin){video._streaming=true;video.src=selected;video.load();}
      else{video._downloadError=error;video.dispatchEvent(new Event('error'));}
    });
    this.stage.querySelector('[data-story-videos]').append(video);this.movies.set(key,video);return video;
  }
  prepareReturn(leg,direction) {
    if(this.reduced.matches||this.disposed||!this.transitions[leg]?.[direction])return;
    try{this.getVideo(leg,direction);}catch(error){this.dispatchEvent(new CustomEvent('warmerror',{detail:error.message}));}
  }
  warm() {
    if(this.disposed)return;
    this.prepareStill(this.state.index).catch(()=>{});
    if(this.state.index>0)this.prepareStill(this.state.index-1).catch(()=>{});
    if(this.state.index<this.scenes.length-1)this.prepareStill(this.state.index+1).catch(()=>{});
    this.preloadAll();
    if(this.reduced.matches)return;
    if(this.state.index<this.scenes.length-1)this.prepareReturn(this.state.index,'forward');
    if(this.state.index>0)this.prepareReturn(this.state.index-1,'reverse');
    const keep=new Set([`${this.state.index}:forward`,`${this.state.index-1}:reverse`]);
    for(const [key,v] of this.movies)if(v!==this.shown&&!keep.has(key))this.release(key,v);
  }

  release(key,v) {v._released=true;v.pause();v.removeAttribute('src');v.replaceChildren();v.load();v.remove();this.movies.delete(key);}
  buffer(video) {
    return new Promise((resolve,reject)=>{
      const events=['progress','canplaythrough','loadeddata','loadedmetadata'];let timer;
      const clean=()=>{clearTimeout(timer);for(const e of events)video.removeEventListener(e,check);video.removeEventListener('error',fail);};
      const fail=()=>{clean();reject(new Error(video._downloadError?.message||video.error?.message||'The next movie could not load'));};
      const check=()=>{if(video.error||video._downloadError)return fail();if((video._complete&&video.readyState>=2)||(video._streaming&&video.readyState>=4)){clean();resolve();return;}if(video.readyState<2||!Number.isFinite(video.duration))return;for(let i=0;i<video.buffered.length;i++)if(video.buffered.start(i)<.1&&video.buffered.end(i)>=video.duration-.1){clean();resolve();return;}};
      for(const e of events)video.addEventListener(e,check);video.addEventListener('error',fail);
      timer=setTimeout(()=>{clean();reject(new Error('Loading is taking longer than expected. Try again.'));},120000);check();
    });
  }
  prepareStill(index) {
    if(this.stillImages.has(index))return this.stillImages.get(index);
    const image=new Image();image.src=this.scenes[index].image;
    const ready=image.decode().then(()=>image).catch(error=>{this.stillImages.delete(index);throw error;});
    this.stillImages.set(index,ready);return ready;
  }
  async showStill(index) {
    const poster=this.stage.querySelector('[data-story-poster]'),image=await this.prepareStill(index);
    poster.src=image.src;poster.alt=this.scenes[index].alt||this.scenes[index].title||'';
    if(this.shown)this.shown.classList.remove('visible');this.shown=null;
  }
  async play(video) {
    video.defaultPlaybackRate=this.playbackRate;video.playbackRate=this.playbackRate;
    video.currentTime=0;let timer,watch,frameCallback,settled=false;
    const old=this.shown;
    return new Promise((resolve,reject)=>{
      const clean=()=>{clearTimeout(timer);clearInterval(watch);video.removeEventListener('ended',ended);video.removeEventListener('error',failure);video.removeEventListener('playing',revealFallback);if(frameCallback!==undefined)video.cancelVideoFrameCallback(frameCallback);this.playFailure=null;};
      const finish=(error)=>{if(settled)return;settled=true;clean();error?reject(error):resolve();};
      const reveal=()=>{video.classList.add('visible');video.style.zIndex='2';if(old&&old!==video){old.classList.remove('visible');old.style.zIndex='1';}this.shown=video;this.state.phase='playing';this.emit();};
      const revealFallback=()=>requestAnimationFrame(reveal);
      const ended=()=>{video.pause();finish();};const failure=()=>finish(new Error(video.error?.message||'Playback failed. Try again.'));
      this.playFailure=finish;video.addEventListener('ended',ended);video.addEventListener('error',failure);
      if(video.requestVideoFrameCallback)frameCallback=video.requestVideoFrameCallback(reveal);else video.addEventListener('playing',revealFallback,{once:true});
      timer=setTimeout(()=>finish(new Error('Playback could not start. Tap to try again.')),15000);
      let previous=-1,stalled=0;
      watch=setInterval(()=>{if(document.hidden)return;if(video.currentTime===previous)stalled++;else{stalled=0;clearTimeout(timer);}previous=video.currentTime;if(stalled>=30)finish(new Error('Playback stalled. Try again.'));},500);
      video.play().catch(finish);
    });
  }
  async transition(direction) {
    if(this.disposed||this.state.phase!=='idle')return false;
    const previous=this.state.index,next=previous+Math.sign(direction);if(next<0||next>=this.scenes.length||next===previous)return false;
    const old=this.shown;let video;
    this.reset();this.state.lastError=null;this.state.requestedDirection=Math.sign(direction);this.state.phase='buffering';this.emit();
    try {
      video=this.reduced.matches?null:this.getVideo(Math.min(previous,next),direction>0?'forward':'reverse');
      const responsiveReturn=direction<0&&this.returnMode==='responsive'&&(!video||!video._complete||video.readyState<2);
      if(responsiveReturn)await this.showStill(next);
      else if(!video){if(!this.reduced.matches&&direction>0)throw new Error('Forward movie unavailable');if(!this.reduced.matches&&this.returnMode!=='still')throw new Error('Return movie unavailable');await this.showStill(next);}
      else{await this.buffer(video);this.prepareStill(next).catch(()=>{});this.prepareReturn(Math.min(previous,next),direction>0?'reverse':'forward');await this.play(video);}
      this.state.index=next;this.state.transitions++;this.state.phase='idle';this.reset();this.arrivalDirection=Math.sign(direction);this.awaitFreshGesture=true;this.acceptAfter=performance.now()+this.cooldown;this.emit();this.warm();return true;
    }catch(error){
      const key=`${Math.min(previous,next)}:${direction>0?'forward':'reverse'}`;
      const fallback=video&&!this.disposed&&error.name!=='NotAllowedError'&&video._candidateIndex+1<video._candidateCount;
      if(video&&error.name!=='NotAllowedError')this.release(key,video);
      else if(video)video.pause(); // Keep a prepared movie for a gesture-based retry.
      this.shown=old;if(old){old.classList.add('visible');old.style.zIndex='2';}
      this.state.index=previous;this.state.phase='idle';this.state.lastError=error.message;this.reset();this.acceptAfter=performance.now()+this.cooldown;
      if(fallback){this.sourceChoice.set(key,video._candidateIndex+1);this.dispatchEvent(new CustomEvent('sourcefallback',{detail:{key,reason:error.message}}));return this.transition(direction);}
      this.emit();return false;
    }
  }

  async goTo(index) {
    if(!Number.isInteger(index)||index<0||index>=this.scenes.length||this.state.phase!=='idle'||this.navigation)return false;
    this.navigation=true;
    try{while(this.state.index!==index){if(!await this.transition(Math.sign(index-this.state.index)))return false;}return true;}finally{this.navigation=false;this.emit();}
  }
  destroy() {this.disposed=true;this.abort.abort();for(const item of this.downloads.values()){item.controller.abort();if(item.objectURL)URL.revokeObjectURL(item.objectURL);if(item.status==='queued'){item.status='failed';item.reject(new Error('Story closed'));}}this.downloadQueue=[];this.playFailure?.(new Error('Story closed'));for(const [key,v]of this.movies)this.release(key,v);}
}

export async function prepareStoryCache() {
  if(!('serviceWorker' in navigator)||!isSecureContext)return false;
  try{
    await navigator.serviceWorker.register(new URL('./story-cache.js',import.meta.url),{scope:'./'});
    await navigator.serviceWorker.ready;
    if(!navigator.serviceWorker.controller)await new Promise((resolve,reject)=>{
      const done=()=>{clearTimeout(timer);navigator.serviceWorker.removeEventListener('controllerchange',done);resolve();};
      const timer=setTimeout(()=>{navigator.serviceWorker.removeEventListener('controllerchange',done);reject(new Error('Movie cache unavailable'));},4000);
      navigator.serviceWorker.addEventListener('controllerchange',done);
    });
    return navigator.serviceWorker.controller?.scriptURL.endsWith('/story-cache.js')||false;
  }catch{return false;}
}
