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
#wp-plan{background:var(--panel);border:1px solid var(--stroke);border-radius:18px;padding:clamp(12px,3vw,23px);margin-bottom:14px;min-width:0}
#wp-plan .wp-top,#wp-plan .wp-row,#wp-plan .wp-nav{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
#wp-plan .wp-head h2{font-size:clamp(17px,3vw,22px)}
#wp-plan .wp-muted{color:var(--dim);font-size:12px}
#wp-plan .wp-nav{justify-content:flex-start;margin:12px 0}
#wp-plan .wp-field{font:inherit;background:var(--bg);color:var(--ink);border:1px solid var(--stroke);border-radius:9px;padding:7px;min-height:40px}
#wp-plan .wp-nav label{display:flex;align-items:center;gap:5px}
#wp-plan .wp-days{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px;margin:10px 0}
#wp-plan .wp-day{display:grid;justify-items:center;align-content:center;box-sizing:border-box;min-width:0;min-height:60px;padding:3px 1px;font-size:12px;line-height:1.55}
#wp-plan .wp-day[aria-current="date"]{border-bottom:3px solid var(--accent)}
#wp-plan .wp-day[data-training="true"] span:last-child{font-weight:bold}
#wp-plan .wp-phase{background:var(--bg2);border-inline-start:3px solid var(--accent);border-radius:9px;padding:7px 10px;margin-bottom:10px}
#wp-plan .wp-movements{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:8px}
#wp-plan .wp-group{min-width:0;border:1px solid var(--stroke);background:var(--bg2);border-radius:11px;padding:8px}
#wp-plan .wp-group h4{font-size:13px;margin:0 0 4px}
#wp-plan .wp-group ul{list-style:none;padding:0;margin:0}
#wp-plan .wp-move{display:grid;grid-template-columns:20px minmax(0,1fr) max-content;gap:7px;align-items:center;padding:6px 3px;min-height:42px}
#wp-plan .wp-move + .wp-move{border-top:1px solid var(--stroke)}
#wp-plan .wp-move input{width:18px;height:18px;padding:0;accent-color:var(--accent)}
#wp-plan .wp-move bdi{overflow-wrap:anywhere}
#wp-plan .wp-sets{font-weight:bold;font-size:12px;white-space:nowrap}
#wp-plan .wp-status{margin:8px 0 0!important;overflow-wrap:anywhere;min-height:1.6em}
#wp-plan .wp-rest{padding:10px 0}
#wp-plan .wp-count{font-weight:bold;font-size:13px}
#wp-plan .wp-note{margin-top:9px!important}
#wp-plan details{margin-top:10px;border-top:1px solid var(--stroke);padding-top:8px}
#wp-plan summary{cursor:pointer;font-weight:700}
#wp-plan details ul{padding-inline-start:24px;margin:6px 0}
@media(max-width:620px){#wp-plan .wp-movements{grid-template-columns:minmax(0,1fr)}}
@media(max-width:370px){#wp-plan .wp-day{font-size:10px}#wp-plan .wp-days{gap:2px}}
</style>
<section id="wp-plan" aria-labelledby="wp-heading" hidden>
  <div class="wp-top">
    <div class="wp-head">
      <h2 id="wp-heading">برنامهٔ ۱۲ هفته‌ای ورزش</h2>
      <p class="wp-muted">جلسهٔ هر روز را ببین و حرکت‌هایی را که انجام دادی علامت بزن.</p>
    </div>
    <button type="button" id="wp-today">امروز</button>
  </div>
  <div class="wp-nav">
    <label>هفته <select class="wp-field" id="wp-week"></select></label>
    <label>شروع برنامه <input class="wp-field" type="date" id="wp-start" aria-describedby="wp-start-note"></label>
  </div>
  <p class="wp-muted" id="wp-start-note">شروع برنامه روی شنبه تنظیم و در سایت ذخیره می‌شود. تا قبل از ذخیره، شنبهٔ همین هفته مبناست.</p>
  <div class="wp-days" id="wp-days" role="group" aria-label="روزهای هفته"></div>
  <div class="wp-phase" id="wp-phase" hidden></div>
  <div class="wp-row">
    <h3 id="wp-session"></h3>
    <span id="wp-count" class="wp-count" aria-live="polite"></span>
  </div>
  <div id="wp-movements" class="wp-movements"></div>
  <p class="wp-rest" id="wp-rest" hidden></p>
  <p class="wp-status" id="wp-status" role="status" aria-live="polite"></p>
  <button type="button" id="wp-retry" hidden>تلاش دوباره</button>
  <p class="wp-muted wp-note">اگر حرکتی درد ایجاد کرد، ادامه نده. اگر درد باقی ماند یا تکرار شد، با پزشک یا فیزیوتراپیست مشورت کن.</p>
  <p class="wp-muted">تیک‌ها اجرای حرکت‌ها را ثبت می‌کنند؛ زمان و جزئیات جلسه را در قسمت «ثبت تمرین» بنویس.</p>
  <details>
    <summary>ترتیب تمرین و زمان استراحت</summary>
    <ul class="wp-muted">
      <li>اگر فقط سه روز وقت داری، سه جلسهٔ اول را در اولویت بگذار.</li>
      <li>۵ تا ۸ دقیقه گرم‌کردن؛ بعد حرکت‌های مهارتی و سپس تمرین اصلی. هدف هر جلسه ۶۰ تا ۸۰ دقیقه است.</li>
      <li>استراحت: مهارتی ۹۰ تا ۱۲۰ ثانیه؛ حرکت ترکیبی سنگین ۲ تا ۳ دقیقه؛ تک‌مفصلی ۶۰ تا ۹۰ ثانیه؛ میان‌تنه ۴۵ تا ۶۰ ثانیه.</li>
    </ul>
  </details>
</section>
<script>
(() => {
  'use strict';
  const DAYS = __WORKOUT_DATA__;
  const PHASES = __WORKOUT_PHASES__;
  const pane = document.getElementById('wp-plan');
  if (!pane) return;
  const $ = id => pane.querySelector('#' + id);
  const el = (tag, text, cls) => {
    const n = document.createElement(tag);
    if (text !== undefined) n.textContent = text;
    if (cls) n.className = cls;
    return n;
  };
  const names = ['شنبه','یکشنبه','دوشنبه','سه‌شنبه','چهارشنبه','پنجشنبه','جمعه'];
  const num = new Intl.NumberFormat('fa-IR');
  const short = new Intl.DateTimeFormat('fa-IR', {month:'numeric',day:'numeric'});
  const long = new Intl.DateTimeFormat('fa-IR', {month:'long',day:'numeric'});
  const restDay = {2:['موبیلیتی','برای دوشنبه، موبیلیتی در برنامه است. جلسهٔ اصلی نداری.'],4:['ریکاوری','چهارشنبه روز ریکاوری است.'],6:['ریکاوری','جمعه روز ریکاوری است.']};
  const asDate = (y,m,d) => new Date(y,m,d,12);
  const copyAdd = (date, offset) => asDate(date.getFullYear(),date.getMonth(),date.getDate()+offset);
  const stamp = date => [date.getFullYear(), String(date.getMonth()+1).padStart(2,'0'), String(date.getDate()).padStart(2,'0')].join('-');
  const parse = day => {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(day)) return null;
    const [y,m,d] = day.split('-').map(Number);
    const date = asDate(y,m-1,d);
    return stamp(date) === day ? date : null;
  };
  const weekday = date => (date.getDay()+1)%7;
  const utcDay = date => Date.UTC(date.getFullYear(), date.getMonth(), date.getDate())/86400000;
  const saturday = date => copyAdd(date,-weekday(date));
  let start = saturday(new Date());
  let persisted = false;
  let selected = start;
  const thisWeek = () => Math.floor((utcDay(new Date())-utcDay(start))/7)+1;
  const validWeek = n => Math.max(1,Math.min(12,n));
  let week = validWeek(thisWeek());
  if (week === thisWeek()) selected = new Date();
  else selected = copyAdd(start,(week-1)*7);
  let entries = new Set(), loading = false, fault = false, version = 0;
  let saving = false;
  function showMessage(message) { $('wp-status').textContent=message; }
  for (let n=1;n<=12;n++) {
    const opt = el('option','هفتهٔ '+num.format(n));
    opt.value = n;
    $('wp-week').append(opt);
  }
  $('wp-start').value = stamp(start);
  $('wp-week').value = week;
  function stopNavigation(stop) {
    for (const id of ['wp-today','wp-start','wp-week','wp-retry']) $(id).disabled=stop;
    for (const button of $('wp-days').children) button.disabled=stop;
  }
  async function getChecks(date, data) {
    const options = {credentials:'same-origin',cache:'no-store'};
    if (data !== undefined) {
      options.method='POST';
      options.headers={'Content-Type':'application/json'};
      options.body=JSON.stringify(data);
    }
    const result = await fetch('/api/workout-plan/'+stamp(date),options);
    if (!result.ok) throw new Error('HTTP '+result.status);
    return result.json();
  }
  function draw(focusIndex) {
    const first = copyAdd(start,(week-1)*7);
    const today = stamp(new Date()), focus = stamp(selected), idx = weekday(selected);
    $('wp-days').replaceChildren(...Array.from({length:7},(_,i) => {
      const current = copyAdd(first,i), day = stamp(current);
      const b = el('button',undefined,'wp-day');
      b.type='button';
      b.dataset.training=String(!!DAYS[i]);
      b.setAttribute('aria-pressed',String(day===focus));
      b.setAttribute('aria-label', names[i]+' '+long.format(current)+(DAYS[i] ? '، '+DAYS[i].title : '، '+restDay[i][0]));
      if (day===today) b.setAttribute('aria-current','date');
      b.append(el('span',names[i]),el('span',short.format(current)),el('span',DAYS[i] ? 'تمرین' : restDay[i][0]));
      b.addEventListener('click',()=>selectDay(current,i));
      return b;
    }));
    if (Number.isInteger(focusIndex)) $('wp-days').children[focusIndex].focus();
    const phase = PHASES.find(p=>p.from<=week && p.to>=week);
    $('wp-phase').hidden=!phase;
    if (phase) {
      const deload = [4,8,12].includes(week);
      $('wp-phase').replaceChildren(el('strong',phase.title),el('span',deload ? ' · هفتهٔ سبک: طبق برنامه، حجم تمرین حدود ۳۰ تا ۴۰٪ کمتر است.' : ''));
    }
    const data = DAYS[idx];
    $('wp-session').textContent=(data?data.title:restDay[idx][0])+' · '+long.format(selected);
    $('wp-rest').hidden=!!data;
    if (!data) $('wp-rest').textContent=restDay[idx][1];
    $('wp-movements').hidden=!data;
    $('wp-retry').hidden=!fault;
    $('wp-start-note').textContent=persisted ? 'تاریخ شروع ذخیره شده است. هر هفته از شنبه آغاز می‌شود.' : 'شروع برنامه روی شنبه تنظیم و در سایت ذخیره می‌شود. تا قبل از ذخیره، شنبهٔ همین هفته مبناست.';
    if (!data) {
      $('wp-movements').replaceChildren();
      $('wp-count').textContent='';
      return;
    }
    const scheduled = data.groups.flatMap(group=>group.moves);
    const count = scheduled.filter(m=>entries.has(m[0])).length;
    $('wp-count').textContent=loading?'در حال خواندن…':fault?'وضعیت نامشخص':num.format(count)+' از '+num.format(scheduled.length)+' حرکت';
    $('wp-movements').replaceChildren(...data.groups.map(group => {
      const box = el('div',undefined,'wp-group');
      box.append(el('h4',group.name));
      const list = el('ul');
      for (const [id,name,sets] of group.moves) {
        const input = el('input');
        input.type='checkbox';
        input.checked=entries.has(id);
        input.disabled=loading || fault || saving;
        input.setAttribute('aria-label',name+'، '+sets);
        input.addEventListener('change',()=>toggle(id,input));
        const label = el('label',undefined,'wp-move');
        label.append(input,el('bdi',name),el('bdi',sets,'wp-sets'));
        const li = el('li');
        li.append(label);
        list.append(li);
      }
      box.append(list);
      return box;
    }));
  }
  function syncCount() {
    const data = DAYS[weekday(selected)];
    if (!data) return;
    const scheduled = data.groups.flatMap(group=>group.moves);
    const count = scheduled.filter(m=>entries.has(m[0])).length;
    $('wp-count').textContent=num.format(count)+' از '+num.format(scheduled.length)+' حرکت';
  }
  async function toggle(id, input) {
    if (saving || loading || fault) { input.checked=entries.has(id); return; }
    const checked=input.checked;
    saving=true;
    const onDay=selected;
    const hadFocus=document.activeElement===input;
    stopNavigation(true);
    pane.querySelectorAll('.wp-move input').forEach(x=>{ x.disabled=true; });
    showMessage('در حال ذخیره…');
    try {
      if (!persisted) {
        await getChecks(onDay,{start_date:stamp(start)});
        persisted=true;
        $('wp-start-note').textContent='تاریخ شروع ذخیره شده است. هر هفته از شنبه آغاز می‌شود.';
      }
      await getChecks(onDay,{id,checked});
      if(checked) entries.add(id); else entries.delete(id);
      syncCount();
      showMessage('ذخیره شد.');
    } catch (e) {
      input.checked = entries.has(id);
      showMessage('ذخیره نشد. دوباره تلاش کن.');
    } finally {
      saving=false;
      stopNavigation(false);
      pane.querySelectorAll('.wp-move input').forEach(x=>x.disabled=false);
      if(hadFocus && !pane.hidden && pane.closest('#habits-pane') && !pane.closest('#habits-pane').hidden) input.focus();
    }
  }
  async function selectDay(date, focusIndex, syncStart=false) {
    if(saving) return;
    selected=date;
    const ticket=++version;
    entries=new Set();
    loading=true;
    fault=false;
    showMessage('');
    draw(focusIndex);
    try {
      const result=await getChecks(date);
      if(ticket!==version) return;
      if(!Array.isArray(result.checks)) throw new Error('Bad response');
      const saved=parse(result.start_date || '');
      if (saved && (syncStart || !persisted) && stamp(saved)!==stamp(start)) {
        start=saturday(saved);
        persisted=true;
        $('wp-start').value=stamp(start);
        const current=thisWeek();
        goWeek(current, current>=1 && current<=12 ? weekday(new Date()) : 0);
        return;
      }
      if (saved) persisted=true;
      entries=new Set(result.checks);
    } catch (e) {
      if(ticket!==version) return;
      fault=true;
      showMessage('دریافت وضعیت تمرین ممکن نشد.');
    } finally {
      if(ticket===version) {
        loading=false;
        const oldFocus=document.activeElement;
        const index=[...$('wp-days').children].indexOf(oldFocus);
        draw(index===-1?undefined:index);
      }
    }
  }
  function goWeek(next, offset) {
    week=validWeek(next);
    $('wp-week').value=week;
    selectDay(copyAdd(start,(week-1)*7+offset));
  }
  $('wp-week').addEventListener('change',()=>goWeek(Number($('wp-week').value),weekday(selected)));
  $('wp-retry').addEventListener('click',()=>selectDay(selected,undefined,true));
  $('wp-today').addEventListener('click',()=>{
    const current=thisWeek();
    if(current<1 || current>12) {
      showMessage('امروز خارج از بازهٔ این برنامه است. در صورت نیاز تاریخ شروع را عوض کن.');
      return;
    }
    goWeek(current,weekday(new Date()));
  });
  $('wp-start').addEventListener('change',async()=>{
    if(saving) return;
    const value=parse($('wp-start').value);
    if(!value) {
      $('wp-start').value=stamp(start);
      showMessage('یک تاریخ معتبر برای شروع انتخاب کن.');
      return;
    }
    const proposed=saturday(value);
    ++version;
    saving=true;
    stopNavigation(true);
    pane.querySelectorAll('.wp-move input').forEach(x=>x.disabled=true);
    showMessage('در حال ذخیرهٔ تاریخ شروع…');
    try {
      await getChecks(selected,{start_date:stamp(proposed)});
      start=proposed;
      persisted=true;
    } catch (e) {
      $('wp-start').value=stamp(start);
      saving=false;
      stopNavigation(false);
      await selectDay(selected);
      showMessage('تاریخ شروع ذخیره نشد. دوباره تلاش کن.');
      return;
    }
    $('wp-start').value=stamp(start);
    saving=false;
    stopNavigation(false);
    const current=thisWeek();
    goWeek(current, current>=1 && current<=12 ? weekday(new Date()) : 0);
  });
  document.addEventListener('daily:habit-kind',event=>{
    pane.hidden=event.detail!=='exercise';
    if(!pane.hidden && !saving) selectDay(selected, undefined, true);
  });
})();
</script>
""".replace("__WORKOUT_DATA__", json.dumps(WORKOUT_DAYS, ensure_ascii=False).replace("<", "\\u003c")).replace(
    "__WORKOUT_PHASES__", json.dumps(PHASES, ensure_ascii=False).replace("<", "\\u003c")
)
