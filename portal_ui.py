"""Install metadata and the authenticated daily hub settings UI."""
from functools import lru_cache
import struct
import zlib


@lru_cache(maxsize=2)
def portal_icon(n):
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))
    rows = bytearray()
    for y in range(n):
        rows.append(0)
        for x in range(n):
            a, b = x / n, y / n
            square = 0.21 < a < 0.79 and 0.21 < b < 0.79
            tick = (0.32 <= a <= 0.49 and abs(b - (0.51 + 0.69*(a - 0.32))) < 0.033
                    or 0.47 <= a <= 0.72 and abs(b - (0.63 - 0.93*(a - 0.47))) < 0.035)
            rows.extend((250,248,255) if tick else (118,66,213) if square else (24,17,43))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", n,n,8,2,0,0,0))
            + chunk(b"IDAT", zlib.compress(bytes(rows))) + chunk(b"IEND", b""))


PORTAL_MANIFEST = {
    "id": "/", "name": "پروژه‌ها و برنامهٔ روزانه", "short_name": "برنامهٔ روزانه",
    "start_url": "/", "scope": "/", "display": "standalone",
    "background_color": "#0a0a0a", "theme_color": "#0a0a0a", "lang": "fa", "dir": "rtl",
    "icons": [{"src": "/daily-icon-" + str(n) + ".png", "sizes": str(n)+"x"+str(n),
               "type": "image/png", "purpose": "any maskable"} for n in (192,512)],
}


PORTAL_SW = r"""
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',ev=>ev.waitUntil(self.clients.claim()));
// No private HTML or progress records are stored in the browser's offline cache.
self.addEventListener('fetch',ev=>{
  if(ev.request.mode!=='navigate')return;
  ev.respondWith(fetch(ev.request).catch(()=>new Response(
    '<!doctype html><meta charset=utf-8><html lang=fa dir=rtl><title>در دسترس نیست</title><p>برای باز کردن برنامه، اتصال به سایت یا سرور محلی را بررسی کن.</p></html>',
    {status:503,headers:{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'}})));
});
"""


PORTAL_SETTINGS_HTML = r"""
<style>
#portal-setup{max-width:1240px;margin:0 auto 5px;padding:0 20px}
#portal-setup summary{width:fit-content;cursor:pointer;color:var(--dim)}
#portal-setup p{margin:4px 0}
#portal-setup [hidden],#portal-install[hidden]{display:none!important}
#portal-setup input{max-width:100%}
.private-plan-cards details{padding:10px;border:1px solid var(--stroke2);border-radius:11px;margin:5px 0;background:var(--panel)}
.private-plan-cards p{white-space:pre-wrap;overflow-wrap:anywhere}
</style>
<details id="portal-setup">
  <summary>تنظیمات برنامه و وارد کردن فایل شخصی</summary>
  <p>با فایل شروع خصوصی، جای فعلی کتاب و یادداشت‌های برنامه را بدون ذخیره در گیت‌هاب وارد کن.</p>
  <input id="portal-preset-file" type="file" accept=".json,application/json" aria-label="فایل شروع خصوصی">
  <button type="button" class="btn" id="portal-preset-load">وارد کردن فایل</button>
  <button type="button" class="btn" id="portal-install" hidden>نصب برنامه</button>
  <p id="portal-preset-status" role="status"></p>
</details>
<script>
(() => {
  const file=document.getElementById('portal-preset-file');
  const status=document.getElementById('portal-preset-status');
  const install=document.getElementById('portal-install');
  let prompt=null, loaded=false;
  window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();prompt=e;install.hidden=false;});
  install.onclick=async()=>{if(prompt){await prompt.prompt();install.hidden=true;prompt=null;}};
  if('serviceWorker' in navigator && window.isSecureContext)
    navigator.serviceWorker.register('/daily-worker.js',{scope:'/'}).catch(()=>{});
  function render(blocks){
    for(const area of ['english','workout']){
      const box=document.getElementById(area+'-private-notes');
      if(!box)continue;
      box.replaceChildren(...blocks.filter(b=>b.area===area).map(b=>{
        const details=document.createElement('details');
        const name=document.createElement('summary');name.textContent=b.title;
        const body=document.createElement('p');body.textContent=b.text;
        details.append(name,body);return details;
      }));
      box.hidden=!box.childElementCount;
    }
  }
  async function load(){
    try{
      const answer=await fetch('/api/personal-plan');
      if(!answer.ok)return;
      const data=await answer.json();
      render(data.preset||[]);
      loaded=true;
    }catch(_){}
  }
  document.addEventListener('daily:view',()=>{if(!loaded)load();});
  document.getElementById('portal-preset-load').onclick=async ev=>{
    if(!file.files[0] || file.files[0].size>80000){status.textContent='فایل JSON کوچک برنامه را انتخاب کن.';return;}
    const b=ev.currentTarget;b.disabled=true;
    try{
      const data=JSON.parse(await file.files[0].text());
      const response=await fetch('/api/personal-plan',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
      const info=await response.json();
      if(!response.ok || !info.ok)throw Error(info.message || 'وارد کردن فایل انجام نشد.');
      await load();
      file.value='';
      status.textContent=info.already_imported?'این تنظیمات قبلاً وارد شده‌اند.':'برنامهٔ شروع به‌صورت خصوصی ذخیره شد.';
      document.dispatchEvent(new CustomEvent('daily:habit-kind',{detail:location.hash==='#reading'?'reading':'exercise'}));
    }catch(e){status.textContent=e.message || 'فایل قابل خواندن نیست.';}
    finally{b.disabled=false;}
  };
  load();
})();
</script>
"""
