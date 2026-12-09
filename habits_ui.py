"""Embedded daily exercise and reading tracker."""
from workout_plan import WORKOUT_HTML
from workout_metrics import WORKOUT_METRICS_HTML

HABITS_HTML = r"""
<style>
#habits-pane[hidden],#habits-pane [hidden]{display:none!important}
#habits-pane{max-width:1260px;margin:0 auto;padding:24px clamp(14px,4vw,36px) 48px;text-align:right}
#habits-pane .hb-hero,#habits-pane .hb-card{min-width:0;background:var(--panel);border:1px solid var(--stroke);border-radius:18px;padding:clamp(14px,3vw,23px)}
#habits-pane .hb-hero{margin-bottom:16px;border-inline-start:4px solid var(--accent)}
#habits-pane h1,#habits-pane h2,#habits-pane h3,#habits-pane p{margin:0}
#habits-pane .hb-hero h1{font-size:clamp(23px,4vw,34px);line-height:1.35}
#habits-pane .hb-card h2{font-size:17px}
#habits-pane .hb-muted{color:var(--dim);font-size:13px}
#habits-pane .hb-header,#habits-pane .hb-row,#habits-pane .hb-actions{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
#habits-pane .hb-actions{justify-content:flex-start}
#habits-pane .hb-tabs{display:flex;gap:8px;margin:0 0 16px}
#habits-pane .hb-tabs button{min-width:90px}
#habits-pane button{border:1px solid var(--stroke);border-radius:10px;padding:7px 12px;color:var(--ink);background:var(--bg2);font:inherit;cursor:pointer;min-height:40px}
#habits-pane button:hover{border-color:var(--accent)}
#habits-pane button:disabled{opacity:.55;cursor:not-allowed}
#habits-pane button[aria-pressed="true"],#habits-pane button.hb-primary{background:var(--ink);color:var(--bg);border-color:var(--ink);font-weight:800}
#habits-pane button:focus-visible,#habits-pane input:focus-visible,#habits-pane textarea:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
#habits-pane .hb-grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:14px}
#habits-pane .hb-progress{margin-bottom:14px}
#habits-pane .hb-metrics{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px;margin:12px 0}
#habits-pane .hb-metric{background:var(--bg2);border:1px solid var(--stroke);border-radius:11px;padding:8px}
#habits-pane .hb-days{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:5px}
#habits-pane .hb-day{padding:5px 1px;display:grid;justify-items:center;min-height:56px;font-size:12px}
#habits-pane .hb-day[data-state="logged"]{border-bottom:3px solid var(--accent)}
#habits-pane .hb-day[data-state="skip"]{border-style:dashed}
#habits-pane .hb-day .hb-marker{font-weight:bold;font-size:11px}
#habits-pane form{display:grid;gap:11px;margin-top:12px}
#habits-pane label{display:grid;gap:3px;min-width:0}
#habits-pane .hb-form-cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
#habits-pane input,#habits-pane textarea{min-width:0;width:100%;border-radius:10px;border:1px solid var(--stroke);color:var(--ink);background:var(--bg);padding:8px 10px;font:inherit}
#habits-pane input[type=date]{direction:ltr;text-align:left}
#habits-pane textarea{resize:vertical;min-height:82px}
#habits-pane .hb-history{margin-top:11px;display:grid;gap:9px}
#habits-pane .hb-entry{border:1px solid var(--stroke);border-radius:12px;background:var(--bg2);padding:10px;overflow-wrap:anywhere}
#habits-pane .hb-entry h3{font-size:14px}
#habits-pane .hb-entry p:not(.hb-muted){white-space:pre-wrap;margin:6px 0}
#habits-pane .hb-entry .hb-actions{margin-top:7px}
#habits-pane .hb-entry button{min-height:34px;padding:3px 9px;font-size:12px}
#habits-pane .hb-books{margin-top:14px}
#habits-pane .hb-books ul{padding-inline-start:20px;margin-top:8px;margin-bottom:0}
#habits-pane .hb-message{margin:10px 0;overflow-wrap:anywhere}
#habits-pane .hb-message[data-error="true"]{font-weight:700}
@media(max-width:680px){#habits-pane .hb-grid{grid-template-columns:minmax(0,1fr)}}
@media(max-width:370px){#habits-pane .hb-metrics{grid-template-columns:1fr}#habits-pane .hb-days{gap:2px}#habits-pane .hb-day{font-size:10px}#habits-pane .hb-form-cols{grid-template-columns:1fr}}
</style>
<section id="habits-pane" dir="rtl" aria-labelledby="hb-heading" hidden>
  <h1 id="hb-heading" style="position:absolute;width:1px;height:1px;overflow:hidden">ورزش</h1>
  __WORKOUT_PLAN__
  <details class="hb-extra">
    <summary>رکوردها، یادداشت‌ها و جزئیات بیشتر</summary>
    <div id="workout-private-notes" class="private-plan-cards" hidden></div>
    __WORKOUT_METRICS__
  <div role="group" aria-label="نوع فعالیت" class="hb-tabs">
    <button type="button" data-kind="exercise" aria-pressed="true">ورزش</button>
    <button type="button" data-kind="reading" aria-pressed="false">یادداشت‌های قدیمی مطالعه</button>
  </div>
  <p id="hb-message" class="hb-message" role="status" aria-live="polite" hidden></p>
  <div class="hb-card hb-progress">
    <div class="hb-header">
      <h2>هفت روز اخیر</h2>
      <span class="hb-muted" id="hb-units"></span>
    </div>
    <div class="hb-metrics" id="hb-metrics"></div>
    <div class="hb-days" id="hb-days" aria-label="وضعیت روزها"></div>
    <p class="hb-muted">✓ انجام شد · × انجام نشد · – ثبت نشده. روزها را برای دیدن سابقه انتخاب کن.</p>
  </div>
  <div class="hb-grid">
    <div class="hb-card">
      <h2 id="hb-form-title"></h2>
      <p class="hb-muted" id="hb-form-help"></p>
      <form id="hb-form">
        <label><span id="hb-title-label"></span><input name="title" type="text" maxlength="160" required></label>
        <div class="hb-form-cols">
          <label>تاریخ <input name="day" type="date" required></label>
          <label><span id="hb-amount-label"></span><input name="amount" type="number" step="1" min="1" max="1440" inputmode="numeric" required></label>
        </div>
        <label><span id="hb-note-label"></span><textarea name="notes" rows="3" maxlength="2000"></textarea></label>
        <div class="hb-actions">
          <button type="submit" class="hb-primary" id="hb-save">ثبت فعالیت</button>
          <button type="button" id="hb-skip">انجام نشد</button>
          <button type="button" id="hb-cancel" hidden>انصراف از ویرایش</button>
        </div>
      </form>
    </div>
    <div class="hb-card">
      <div class="hb-header">
        <h2 id="hb-history-title">سابقه</h2>
        <button type="button" id="hb-all" hidden>نمایش همهٔ روزها</button>
      </div>
      <div class="hb-history" id="hb-history"></div>
    </div>
  </div>
  <div class="hb-card hb-books" id="hb-books" hidden>
    <h2>مجموع صفحات هر کتاب</h2>
    <p class="hb-muted">مجموع صفحاتی که برای هر عنوان در این برنامه ثبت کرده‌ای.</p>
    <ul id="hb-book-totals"></ul>
  </div>
  </details>
</section>
<script>
(() => {
  'use strict';
  const pane = document.getElementById('habits-pane');
  if (!pane) return;
  const $ = id => pane.querySelector('#' + id);
  const form = $('hb-form');
  const field = name => form.elements.namedItem(name);
  const getConfig = type => type === 'reading' ? {
    title: 'ثبت مطالعه', hint: 'اسم کتاب و تعداد صفحاتی را که در همین نوبت خواندی وارد کن.',
    name: 'نام کتاب', unit: 'صفحه', amount: 'صفحهٔ خوانده‌شده در این نوبت', notes: 'یادداشت یا نکته‌ای که یاد گرفتی',
    placeholder: 'مثلاً: عادت‌های اتمی', notePlaceholder: 'مثلاً: خلاصهٔ ایده یا نکتهٔ جالب فصل', skip: 'مطالعه نکردم', max: 10000,
  } : {
    title: 'ثبت تمرین', hint: 'هر حرکت یا یک جلسهٔ کامل را جدا ثبت کن. جزئیات را در یادداشت بنویس.',
    name: 'نام تمرین یا جلسه', unit: 'دقیقه', amount: 'مدت تمرین (دقیقه)', notes: 'حرکت‌ها، ست‌، تکرار یا یادداشت',
    placeholder: 'مثلاً: تمرین بالاتنه', notePlaceholder: 'مثلاً: بارفیکس ۳×۶، شنا ۳×۱۲', skip: 'ورزش نکردم', max: 1440,
  };
  const n = new Intl.NumberFormat('fa-IR');
  const fullDate = new Intl.DateTimeFormat('fa-IR', {year:'numeric', month:'long', day:'numeric'});
  const shortDay = new Intl.DateTimeFormat('fa-IR', {weekday:'short'});
  const shortDate = new Intl.DateTimeFormat('fa-IR', {month:'numeric',day:'numeric'});
  function localStamp(date = new Date()) {
    return [date.getFullYear(), String(date.getMonth()+1).padStart(2,'0'), String(date.getDate()).padStart(2,'0')].join('-');
  }
  function parseDate(stamp) {
    const [y,m,d] = String(stamp).split('-').map(Number);
    return new Date(y,m-1,d,12);
  }
  function pretty(stamp) {
    const date = parseDate(stamp);
    return Number.isNaN(date.getTime()) ? String(stamp) : fullDate.format(date);
  }
  function node(tag, name, value) {
    const item = document.createElement(tag);
    if (name) item.className = name;
    if (value !== undefined) item.textContent = value;
    return item;
  }
  function button(label, fn) {
    const b = node('button', '', label);
    b.type = 'button';
    b.addEventListener('click', fn);
    return b;
  }
  const byType = {exercise:null, reading:null};
  let kind = 'exercise', editing = null, dayFilter = '', busy = false, request = 0, loadProblem = false;
  function msg(text, error = false) {
    const status = $('hb-message');
    status.hidden = !text;
    status.textContent = text;
    status.dataset.error = String(error);
  }
  async function api(type, method = 'GET', id = null, data = undefined) {
    const path = '/api/daily/' + type + (id === null ? '' : '/' + encodeURIComponent(id));
    const init = {method, credentials:'same-origin', cache:'no-store'};
    if (data !== undefined) {
      init.headers = {'Content-Type':'application/json'};
      init.body = JSON.stringify(data);
    }
    const result = await fetch(path, init);
    if (!result.ok) throw new Error('HTTP ' + result.status);
    return result.status === 204 ? {} : result.json();
  }
  function resetForm(day = localStamp()) {
    editing = null;
    form.reset();
    field('day').value = day;
    $('hb-form-title').textContent = getConfig(kind).title;
    $('hb-save').textContent = 'ثبت فعالیت';
    $('hb-cancel').hidden = true;
    $('hb-skip').hidden = false;
  }
  function controls() {
    const c = getConfig(kind);
    pane.querySelectorAll('.hb-tabs button').forEach(el => el.setAttribute('aria-pressed',String(el.dataset.kind === kind)));
    $('hb-form-title').textContent = c.title;
    $('hb-form-help').textContent = c.hint;
    $('hb-title-label').textContent = c.name;
    $('hb-amount-label').textContent = c.amount;
    $('hb-note-label').textContent = c.notes;
    $('hb-skip').textContent = c.skip;
    $('hb-units').textContent = 'واحد ثبت: ' + c.unit;
    field('title').placeholder = c.placeholder;
    field('notes').placeholder = c.notePlaceholder;
    field('amount').max = c.max;
    $('hb-books').hidden = kind !== 'reading';
  }
  function setBusy(state) {
    busy = state;
    pane.querySelectorAll('.hb-tabs button,#hb-save,#hb-skip,#hb-cancel,.hb-entry button').forEach(el => el.disabled = state);
  }
  function rowsOn(rows, date) { return rows.filter(x => x.day === date); }
  function completed(rows) { return rows.filter(x => x.ref !== 'skip' && Number(x.amount) > 0); }
  function statusOf(rows) {
    if (completed(rows).length) return 'logged';
    if (rows.some(x => x.ref === 'skip')) return 'skip';
    return 'none';
  }
  function render() {
    const rows = byType[kind];
    const c = getConfig(kind), now = new Date();
    const start = new Date(now.getFullYear(),now.getMonth(),now.getDate()-6,12);
    const today = localStamp(now);
    const windowRows = rows ? rows.filter(x => x.day >= localStamp(start) && x.day <= today) : [];
    const sessions = completed(windowRows);
    const total = sessions.reduce((sum,x)=>sum+Number(x.amount),0);
    const daysDone = new Set(sessions.map(x=>x.day)).size;
    const todayState = rows ? statusOf(rowsOn(rows,today)) : null;
    const todayLabel = todayState === 'logged' ? 'انجام شد' : todayState === 'skip' ? 'انجام نشد' : todayState ? 'ثبت نشده' : 'نامشخص';
    $('hb-metrics').replaceChildren(...[
      ['مجموع این هفته', rows ? n.format(total) + ' ' + c.unit : '—'],
      ['روزهای فعال', rows ? n.format(daysDone) + ' از ۷' : '—'],
      ['وضعیت امروز', todayLabel],
    ].map(([label,value]) => {
      const t = node('div','hb-metric');
      t.append(node('p','hb-muted',label),node('strong','',value));
      return t;
    }));
    $('hb-days').replaceChildren(...Array.from({length:7},(_,i) => {
      const date = new Date(now.getFullYear(),now.getMonth(),now.getDate()-i,12);
      const stamp = localStamp(date), dayState = rows ? statusOf(rowsOn(rows,stamp)) : null;
      const b = button('',() => {
        dayFilter = dayFilter === stamp ? '' : stamp;
        if (!editing) field('day').value = dayFilter || today;
        render();
        const target = Array.from($('hb-days').children).find(el=>el.dataset.day === stamp);
        if (target) target.focus();
      });
      b.className = 'hb-day';
      b.dataset.day = stamp;
      b.dataset.state = dayState || 'none';
      b.setAttribute('aria-pressed',String(stamp === dayFilter));
      b.setAttribute('aria-label', pretty(stamp) + '، ' + (dayState === 'logged' ? 'انجام شد' : dayState === 'skip' ? 'انجام نشد' : dayState ? 'ثبت نشده' : 'نامشخص'));
      if (stamp === today) b.setAttribute('aria-current','date');
      b.append(node('span','',i === 0 ? 'امروز' : shortDay.format(date)),node('span','hb-marker',dayState === 'logged' ? '✓' : dayState === 'skip' ? '×' : '–'),node('span','',shortDate.format(date)));
      return b;
    }));
    $('hb-all').hidden = !dayFilter;
    $('hb-history-title').textContent = dayFilter ? 'سابقهٔ ' + pretty(dayFilter) : 'سابقه';
    const filtered = rows ? (dayFilter ? rowsOn(rows,dayFilter) : rows) : [];
    const history = $('hb-history');
    if (!filtered.length) {
      history.replaceChildren(node('p','hb-muted',rows ? 'هنوز فعالیتی برای این بازه ثبت نشده.' : loadProblem ? 'سابقه در دسترس نیست.' : 'در حال خواندن سابقه…'));
    } else {
      history.replaceChildren(...filtered.map(x => {
        const card = node('article','hb-entry');
        const head = node('div','hb-row');
        const meta = pretty(x.day) + (x.ref === 'skip' ? ' · انجام نشد' : ' · ' + n.format(x.amount) + ' ' + c.unit);
        head.append(node('h3','',x.title),node('span','hb-muted',meta));
        card.append(head);
        if (x.notes) card.append(node('p','',x.notes));
        const actions = node('div','hb-actions');
        const remove = button('حذف',() => removeRow(x));
        remove.setAttribute('aria-label','حذف ثبت ' + x.title);
        actions.append(remove);
        if (x.ref !== 'skip') {
          const edit = button('ویرایش',() => editRow(x));
          edit.setAttribute('aria-label','ویرایش ثبت ' + x.title);
          actions.prepend(edit);
        }
        card.append(actions);
        return card;
      }));
    }
    if (kind === 'reading') {
      const books = new Map();
      for (const x of completed(rows || [])) {
        const title = String(x.title).trim().replace(/\s+/g,' ');
        books.set(title,(books.get(title)||0)+Number(x.amount));
      }
      $('hb-book-totals').replaceChildren(...(books.size ? [...books.entries()]
        .sort((a,b)=>a[0].localeCompare(b[0],'fa')).map(([name,value])=>node('li','',name+'، '+n.format(value)+' صفحه'))
        : [node('li','hb-muted',rows ? 'هنوز کتابی ثبت نشده.' : 'سابقه در دسترس نیست.')]));
    }
    setBusy(busy);
  }
  async function load(type, clear = true) {
    const seq = ++request;
    loadProblem = false;
    if (clear) msg('');
    render();
    try {
      const data = await api(type);
      if (seq !== request || kind !== type) return false;
      if (!Array.isArray(data.entries)) throw new Error('Invalid entries');
      byType[type] = data.entries;
      render();
      return true;
    } catch (e) {
      if (seq !== request || kind !== type) return false;
      loadProblem = true;
      msg('سابقه به‌روز نشد. دوباره این بخش را باز کن.',true);
      render();
      return false;
    }
  }
  function editRow(row) {
    editing = row;
    field('day').value = row.day;
    field('title').value = row.title;
    field('notes').value = row.notes || '';
    field('amount').value = row.amount;
    $('hb-form-title').textContent = 'ویرایش فعالیت';
    $('hb-save').textContent = 'ذخیرهٔ تغییرات';
    $('hb-cancel').hidden = false;
    $('hb-skip').hidden = true;
    field('title').focus();
  }
  async function mutate(method, id, data, message) {
    if (busy) return;
    const type = kind;
    setBusy(true);
    msg('');
    try {
      await api(type,method,id,data);
      resetForm(dayFilter || (data && data.day) || localStamp());
      if (await load(type,false)) msg(message);
      else if (kind === type) msg(message +' اما سابقه به‌روز نشد. دوباره این بخش را باز کن.',true);
    } catch (e) {
      msg('ذخیره نشد. اتصال را بررسی کن و دوباره تلاش کن.',true);
    } finally { setBusy(false); }
  }
  function removeRow(row) {
    if (window.confirm('این ثبت حذف شود؟')) mutate('DELETE',row.id,undefined,'ثبت حذف شد.');
  }
  form.addEventListener('submit', ev => {
    ev.preventDefault();
    const title = field('title').value.trim();
    if (!title) {msg('نام فعالیت را وارد کن.',true); field('title').focus(); return;}
    const data = {day:field('day').value,title,amount:Number(field('amount').value),notes:field('notes').value.trim(),ref:editing ? editing.ref || '' : ''};
    mutate(editing ? 'PUT' : 'POST',editing ? editing.id : null,data,editing ? 'تغییرات ذخیره شد.' : 'فعالیت ثبت شد.');
  });
  $('hb-skip').addEventListener('click',async () => {
    if (busy) return;
    if (!field('day').reportValidity()) return;
    const type = kind, day = field('day').value, c = getConfig(type);
    if (!byType[type] || loadProblem) {
      if (!await load(type,false) || kind !== type || busy) return;
    }
    const state = statusOf(rowsOn(byType[type],day));
    if (state === 'logged') {msg('برای این تاریخ فعالیت ثبت شده. برای تغییر وضعیت، اول آن ثبت را ویرایش یا حذف کن.',true); return;}
    if (state === 'skip') {msg('برای این تاریخ قبلاً «انجام نشد» ثبت شده.'); return;}
    mutate('POST',null,{day,title:c.skip,amount:0,notes:'',ref:'skip'},'وضعیت «انجام نشد» ثبت شد.');
  });
  $('hb-cancel').addEventListener('click',() => {resetForm(dayFilter || localStamp()); msg('');});
  $('hb-all').addEventListener('click',() => {
    dayFilter = '';
    if (!editing) field('day').value = localStamp();
    render();
  });
  pane.querySelectorAll('.hb-tabs button').forEach(b=>b.addEventListener('click',() => {
    if (busy) return;
    kind = b.dataset.kind;
    document.dispatchEvent(new CustomEvent('daily:habit-kind',{detail:kind}));
    dayFilter = '';
    controls();
    resetForm();
    load(kind);
  }));
  document.addEventListener('daily:view',ev => {
    if (ev.detail !== 'habits' || busy) return;
    if(kind!=='exercise'){kind='exercise';dayFilter='';controls();resetForm();}
    document.dispatchEvent(new CustomEvent('daily:habit-kind',{detail:'exercise'}));
    if (!editing && !dayFilter) field('day').value = localStamp();
    load(kind);
  });
  controls();
  resetForm();
  render();
})();
</script>
""".replace("__WORKOUT_PLAN__", WORKOUT_HTML).replace("__WORKOUT_METRICS__", WORKOUT_METRICS_HTML)
