// Cache complete opaque cross-origin movies without requiring CDN CORS headers.
const MEDIA_CACHE = 'chapter-story-media-v1';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',event=>event.waitUntil(self.clients.claim()));
self.addEventListener('fetch',event=>{
 if(event.request.destination!=='video')return;
 event.respondWith(caches.open(MEDIA_CACHE).then(cache=>cache.match(event.request.url,{ignoreVary:true})).then(hit=>hit||fetch(event.request)));
});
