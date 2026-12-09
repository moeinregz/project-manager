"""Embedded twelve-week workout schedule and per-date completion checklist."""

import json

# Weekday indices use Saturday = 0, Friday = 6. Keep movement IDs stable.
def _session(title, skill, volume):
    return {"title": title, "groups": [{"name": "مهارت", "moves": skill},
                                       {"name": "تمرین اصلی", "moves": volume}]}


WORKOUT_DAYS = {
    0: _session("شنبه | Push (فشاری)", [
        (0, "Wall Handstand", "4×20–40s"),
        (1, "Handstand Shoulder Shrug", "3×10"),
        (2, "Pike Push-up", "3×6–10"),
    ], [
        (3, "Decline Push-up", "4×10–15"),
        (4, "Dips", "3×8–12"),
        (5, "Dumbbell Floor Press", "3×10–15"),
        (6, "Dumbbell Lateral Raise", "3×12–15"),
        (7, "Diamond Push-up", "2×10–15"),
    ]),
    1: _session("یکشنبه | Pull (کششی)", [
        (8, "Muscle-up", "3×2–3"),
        (9, "Explosive Pull-up", "3×4–6"),
    ], [
        (10, "Wide Grip Pull-up", "3×6–10"),
        (11, "Close Grip Chin-up", "3×8–12"),
        (12, "Supported Dumbbell Row", "3×10–15"),
        (13, "Dumbbell Biceps Curl", "3×8–12"),
        (14, "Hammer Curl", "2×10–12"),
        (15, "Band Face Pull", "3×15–20"),
    ]),
    3: _session("سه‌شنبه | Legs & Core (پا و میان‌تنه)", [
        (16, "Tuck L-sit", "4×10–20s"),
        (17, "Seated Knee Lift", "3×10"),
    ], [
        (18, "Bulgarian Split Squat", "4×8–12 هر پا"),
        (19, "Dumbbell Goblet Squat", "3×12–15"),
        (20, "Reverse Lunge", "3×10 هر پا"),
        (21, "Glute Bridge", "3×15"),
        (22, "Single Leg Calf Raise", "4×15–20"),
        (23, "Hanging Bent Knee Raise", "3×10–15"),
        (24, "Dead Bug", "3×10 هر سمت"),
        (25, "Side Plank", "3×30s"),
    ]),
    5: _session("پنجشنبه | Skill & Upper (مهارت و بالاتنه)", [
        (26, "Planche Lean", "4×10–20s"),
        (27, "Scapular Push-up", "3×12"),
        (28, "Wall Handstand", "4×20–40s"),
        (29, "Tuck L-sit", "3×10–20s"),
    ], [
        (30, "Pseudo Planche Push-up", "3×6–10"),
        (31, "Archer Push-up", "3×6–8 هر سمت"),
        (32, "Pull-up", "3×8–10"),
        (33, "Dumbbell Shoulder Press", "3×8–12"),
        (34, "Band Triceps Extension", "3×12–15"),
        (35, "Hammer Curl", "2×12"),
    ]),
}
PHASES = [
    {"from": 1, "to": 4, "title": "Foundation · پایه"},
    {"from": 5, "to": 8, "title": "Power · قدرت"},
    {"from": 9, "to": 12, "title": "Performance · عملکرد"},
]

WORKOUT_HTML = r"""
<style>
#wp-plan[hidden],#wp-plan [hidden]{display:none!important}
#wp-plan{background:var(--panel);border:1px solid var(--stroke);border-radius:16px;padding:clamp(12px,3vw,24px);margin-bottom:14px;min-width:0}
#wp-plan .wp-top,#wp-plan .wp-row,#wp-plan .wp-nav{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
#wp-plan h1{font-size:clamp(21px,4vw,27px);margin:0}
#wp-plan h2{font-size:18px;margin:6px 0}
#wp-plan p{margin:4px 0}
#wp-plan .wp-muted{color:var(--dim);font-size:12px}
#wp-plan .wp-days{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px;margin:12px 0}
#wp-plan .wp-day{display:grid;justify-items:center;align-content:center;box-sizing:border-box;min-width:0;min-height:54px;padding:5px;font-size:13px;
  color:var(--ink);background:var(--bg2);border:1px solid var(--stroke);border-radius:10px;cursor:pointer;text-align:center}
#wp-plan .wp-day small{color:var(--dim);font-size:11px}
#wp-plan .wp-day[aria-pressed=true]{border-color:var(--accent);outline:1px solid var(--accent);background:var(--accent-soft)}
#wp-plan .wp-day:focus-visible,#wp-plan input:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#wp-plan .wp-group{padding:8px 0;margin-top:8px}
#wp-plan .wp-group h3{font-size:13px;color:var(--dim);margin:0 0 4px}
#wp-plan .wp-move{display:grid;grid-template-columns:22px minmax(0,1fr) max-content;gap:8px;align-items:center;padding:6px;min-height:45px;border-bottom:1px solid var(--stroke)}
#wp-plan .wp-move input{width:19px;height:19px;padding:0;accent-color:var(--accent)}
#wp-plan .wp-move bdi{overflow-wrap:anywhere}
#wp-plan .wp-move bdi:last-child{font-weight:bold;font-size:12px;white-space:nowrap}
#wp-plan .wp-count{font-weight:bold;font-size:13px}
#wp-plan details{margin-top:12px;border-top:1px solid var(--stroke);padding-top:8px}
#wp-plan summary,#habits-pane .hb-extra>summary{cursor:pointer;font-weight:700}
#wp-plan .wp-nav{justify-content:flex-start;margin:8px 0}
#wp-plan .wp-nav input,#wp-plan .wp-nav select{background:var(--bg);color:var(--ink);border:1px solid var(--stroke);border-radius:8px;padding:6px}
#habits-pane .hb-extra{border:1px solid var(--stroke);border-radius:12px;padding:12px;margin:10px 0}
@media(max-width:480px){#wp-plan .wp-days{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>
<section id="wp-plan" aria-labelledby="wp-heading" hidden>
  <div class="wp-top">
    <div><h1 id="wp-heading">برنامهٔ تمرین</h1><p class="wp-muted">جلسه رو انتخاب کن؛ حرکت‌های انجام‌شده رو تیک بزن.</p></div>
    <button class="btn" type="button" id="wp-today">امروز / جلسهٔ بعد</button>
  </div>
  <div class="wp-days" id="wp-days" role="group" aria-label="چهار جلسهٔ تمرین"></div>
  <p class="wp-muted" id="wp-context"></p>
  <div class="wp-row">
    <h2 id="wp-session"></h2>
    <span id="wp-count" class="wp-count" aria-live="polite"></span>
  </div>
  <div id="wp-movements"></div>
  <p class="wp-muted" id="wp-status" role="status"></p>
  <button class="btn" type="button" id="wp-retry" hidden>تلاش دوباره</button>
  <details>
    <summary>گرم‌کردن و روتین تحرک</summary>
    <p class="wp-muted">طبق برنامه‌ات: ۵ تا ۸ دقیقه گرم‌کردن؛ بعد مهارت و بعد تمرین اصلی. اگر فقط سه روز وقت داری، سه جلسهٔ اول را انتخاب کن. دوشنبه روز تحرک است؛ چهارشنبه و جمعه روز استراحت‌اند.</p>
    <p class="wp-muted">روتین تحرک از برنامهٔ خودت: Bird Dog (۳×۸ هر طرف)، Dead Bug (۲×۱۰ هر طرف)، Glute Bridge (۲×۱۵)، کشش همسترینگ (۲×۳۰ ثانیه هر پا)، کشش جلوی لگن (۲×۳۰ ثانیه هر طرف) و Seated Compression (۲×۱۰ با زانو خم). اگر حرکتی درد ایجاد کرد، ادامه نده.</p>
  </details>
  <details id="wp-settings">
    <summary>هفته‌ها و تنظیمات برنامهٔ ۱۲ هفته‌ای</summary>
    <div class="wp-nav">
      <label>هفته <select id="wp-week"></select></label>
      <label>شروع برنامه <input type="date" id="wp-start"></label>
    </div>
    <p class="wp-muted" id="wp-phase"></p>
    <p class="wp-muted">استراحتِ ثبت‌شده در برنامه: مهارت ۹۰ تا ۱۲۰ ثانیه، حرکت سنگین ۲ تا ۳ دقیقه، حرکت تک‌عضله‌ای ۶۰ تا ۹۰ ثانیه، میان‌تنه ۴۵ تا ۶۰ ثانیه.</p>
  </details>
</section>
<script>
(() => {
  const DAYS=__WORKOUT_DATA__, PHASES=__WORKOUT_PHASES__, ids=[0,1,3,5];
  const labels={0:['شنبه','سینه و پشت بازو'],1:['یکشنبه','پشت و جلو بازو'],3:['سه‌شنبه','پا و شکم'],5:['پنجشنبه','مهارت و بالاتنه']};
  const pane=document.getElementById('wp-plan');
  const get=id=>document.getElementById(id);
  const el=(tag,txt,cls)=>{const a=document.createElement(tag);if(txt!==undefined)a.textContent=txt;if(cls)a.className=cls;return a;};
  const fmt=new Intl.DateTimeFormat('fa-IR',{day:'numeric', month:'long'});
  const nf=new Intl.NumberFormat('fa-IR');
  const add=(d,delta)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+delta,12);
  const stamp=d=>[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');
  const parse=s=>typeof s==='string' && /^\d{4}-\d{2}-\d{2}$/.test(s)?new Date(s+'T12:00:00'):null;
  const ix=d=>(d.getDay()+1)%7;
  const utc=d=>Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/86400000;
  const sat=d=>add(d,-ix(d));
  const later=d=>stamp(d)>stamp(new Date());
  let start=sat(new Date()), selection=start, persisted=false, loading=false, saving=false, error=false, token=0, checks=new Set(), manual=false;
  const weekFor=date=>Math.floor((utc(date)-utc(start))/7)+1;
  function nextDate(){
    const today=new Date();
    if(weekFor(today)<1)return start;
    if(weekFor(today)>12)return add(start,82);
    for(let i=0;i<7;i++){
      const d=add(today,i);
      if(weekFor(d)>12)break;
      if(ids.includes(ix(d)))return d;
    }
    return add(start,82);
  }
  selection=nextDate();
  const box=get('wp-week'), startInput=get('wp-start');
  for(let n=1;n<=12;n++){const opt=el('option','هفتهٔ '+nf.format(n));opt.value=n;box.append(opt);}
  const status=t=>{get('wp-status').textContent=t;};
  async function req(date,body){
    const res=await fetch('/api/workout-plan/'+stamp(date),body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{cache:'no-store'});
    const obj=await res.json();
    if(!res.ok || obj.ok===false)throw Error(obj.message||'خواندن یا ذخیره ممکن نشد.');
    return obj;
  }
  function draw(focusIndex){
    const week=weekFor(selection), saturday=sat(selection), index=ix(selection), now=new Date(), isFuture=later(selection);
    box.value=String(week);box.disabled=saving;startInput.value=stamp(start);startInput.disabled=saving;get('wp-today').disabled=saving;
    get('wp-days').replaceChildren(...ids.map(i=>{
      const date=add(saturday,i);
      const b=el('button',undefined,'wp-day');
      b.type='button'; b.dataset.index=i;b.disabled=saving;
      b.setAttribute('aria-pressed',String(i===index));
      b.append(el('strong',labels[i][1]),el('small',labels[i][0]+' · '+fmt.format(date)));
      b.onclick=()=>{manual=true;load(date,i);};
      return b;
    }));
    if(focusIndex!==undefined) [...get('wp-days').children].find(b=>b.dataset.index===String(focusIndex))?.focus();
    const [day,label]=labels[index], current=DAYS[index];
    get('wp-session').textContent=label;
    get('wp-context').textContent=isFuture
      ? (!manual && !ids.includes(ix(now))?'امروز تمرین اصلی نداری. ':'')+'پیش‌نمایش '+day+' '+fmt.format(selection)+'؛ تیک از همان تاریخ فعال می‌شود.'
      : (stamp(selection)===stamp(now)?'جلسهٔ امروز':day+' · '+fmt.format(selection));
    const phase=PHASES.find(p=>p.from<=week && p.to>=week);
    get('wp-phase').textContent=(phase?.title||'')+([4,8,12].includes(week)?' · هفتهٔ سبک؛ طبق برنامه حدود ۳۰ تا ۴۰٪ حجم کمتر.':'');
    const count=current.groups.reduce((n,g)=>n+g.moves.length,0);
    get('wp-count').textContent=loading?'در حال خواندن…':nf.format(checks.size)+' از '+nf.format(count)+' حرکت';
    get('wp-retry').hidden=!error;
    get('wp-movements').replaceChildren(...current.groups.map(g=>{
      const group=el('div',undefined,'wp-group');group.append(el('h3',g.name));
      for(const [id,name,sets] of g.moves){
        const row=el('label',undefined,'wp-move'), c=el('input');c.type='checkbox';c.dataset.move=id;
        c.checked=checks.has(id);c.disabled=loading||error||saving||isFuture;
        c.setAttribute('aria-label',name+'، '+sets.replace(/s$/,' ثانیه'));
        c.onchange=()=>toggle(id,c.checked);
        row.append(c,el('bdi',name),el('bdi',sets.replace(/s$/,' ثانیه')));group.append(row);
      }
      return group;
    }));
  }
  async function load(date,focusIndex,sync=false){
    if(saving)return;
    const seq=++token;
    selection=date;loading=true;error=false;checks=new Set();status('');draw(focusIndex);
    try{
      const data=await req(date);
      if(seq!==token)return;
      const saved=parse(data.start_date);
      if(saved && (sync||!persisted) && stamp(saved)!==stamp(start)){
        start=sat(saved);persisted=true;manual=false;return load(nextDate());
      }
      if(saved)persisted=true;
      checks=new Set(data.checks||[]);
    }catch(e){if(seq===token){error=true;status(e.message);}}
    finally{if(seq===token){const focus=document.activeElement?.dataset?.index;loading=false;draw(focus);}}
  }
  async function toggle(id,checked){
    if(saving||loading||error||later(selection))return;
    saving=true;draw();status('در حال ذخیره…');
    try{
      if(!persisted){await req(selection,{start_date:stamp(start)});persisted=true;}
      await req(selection,{id,checked});
      if(checked)checks.add(id);else checks.delete(id);
      status('ذخیره شد.');
    }catch(e){status(e.message);}
    finally{saving=false;draw();pane.querySelector('[data-move="'+id+'"]')?.focus();}
  }
  get('wp-today').onclick=()=>{manual=false;load(nextDate());};
  get('wp-retry').onclick=()=>load(selection,undefined,true);
  box.onchange=()=>{manual=true;load(add(start,(Number(box.value)-1)*7+ix(selection)));};
  startInput.onchange=async()=>{
    const desired=parse(startInput.value);
    if(!desired||saving){draw();return;}
    const newStart=sat(desired);saving=true;++token;draw();
    try{
      await req(selection,{start_date:stamp(newStart)});
      start=newStart;persisted=true;manual=false;
    }catch(e){saving=false;loading=false;draw();status(e.message);return;}
    saving=false;load(nextDate());
  };
  document.addEventListener('daily:habit-kind',e=>{
    pane.hidden=e.detail!=='exercise';
    if(!pane.hidden&&!saving)load(manual?selection:nextDate(),undefined,true);
  });
  draw();
})();
</script>
""".replace("__WORKOUT_DATA__", json.dumps(WORKOUT_DAYS, ensure_ascii=False).replace("<", "\\u003c")).replace(
    "__WORKOUT_PHASES__", json.dumps(PHASES, ensure_ascii=False).replace("<", "\\u003c")
)
