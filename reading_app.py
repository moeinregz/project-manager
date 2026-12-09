"""Private, app-style reading tracker embedded in the daily habits view."""

READING_HTML = r"""
<style>
#reading-app[hidden],#reading-app [hidden]{display:none!important}
#reading-app{--bk-gap:clamp(10px,2.4vw,16px);text-align:right}
#reading-app h1,#reading-app h2,#reading-app h3,#reading-app p{margin:0}
#reading-app .bk-hero,#reading-app .bk-card,#reading-app .bk-item{min-width:0;background:var(--panel);border:1px solid var(--stroke2);border-radius:16px;padding:clamp(12px,3vw,20px)}
#reading-app .bk-hero{margin-bottom:var(--bk-gap);background:linear-gradient(125deg,var(--accent-soft),var(--panel) 70%);border-color:var(--accent-line)}
#reading-app .bk-hero h1{font-size:clamp(20px,4.7vw,32px);line-height:1.4;margin-bottom:4px}
#reading-app .bk-grid{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:var(--bk-gap);align-items:start}
#reading-app .bk-card+.bk-card{margin-top:var(--bk-gap)}
#reading-app .bk-muted,#reading-app small{color:var(--dim)}
#reading-app .bk-item{padding:9px 11px;margin-top:8px;overflow-wrap:anywhere}
#reading-app .bk-item p{white-space:pre-wrap}
#reading-app .bk-row,#reading-app .bk-actions{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:7px}
#reading-app .bk-actions{justify-content:flex-start;margin-top:9px}
#reading-app .bk-row h2,#reading-app .bk-row h3{min-width:0;overflow-wrap:anywhere}
#reading-app .bk-space{margin-top:9px}
#reading-app label{display:grid;gap:3px;margin-top:8px}
#reading-app .bk-fields{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px}
#reading-app input,#reading-app textarea{width:100%;min-width:0;padding:7px 8px;border:1px solid var(--stroke2);border-radius:8px;background:var(--bg);color:var(--ink)}
#reading-app textarea{resize:vertical;min-height:65px}
#reading-app progress{width:100%;accent-color:var(--accent);height:10px}
#reading-app .bk-meter{margin:9px 0}
#reading-app .bk-primary{background:var(--ink);border-color:var(--ink);color:var(--bg)}
#reading-app .bk-primary:hover{background:var(--ink);color:var(--bg);opacity:.85}
#reading-app .bk-live{min-height:1.5em;margin-top:7px}
#reading-app .bk-live[data-error=true]{padding-inline-start:8px;border-inline-start:2px solid #e06060;font-weight:bold}
#reading-app summary{cursor:pointer}
@media(max-width:720px){#reading-app .bk-grid{grid-template-columns:1fr}}
@media(max-width:360px){#reading-app .bk-fields{grid-template-columns:1fr}}
</style>
<section id="reading-app" dir="rtl" aria-labelledby="book-tracker-title" hidden>
  <div class="bk-hero">
    <small>عادت روزانهٔ مطالعه</small>
    <h1 id="book-tracker-title">کتاب‌خوانی</h1>
    <p id="book-today-caption">هدف امروز: ۵ صفحه</p>
    <div class="bk-meter">
      <progress id="book-day-progress" max="5" value="0" aria-label="پیشرفت مطالعهٔ امروز"></progress>
    </div>
    <p class="bk-muted" id="book-today-status">در حال بارگذاری…</p>
  </div>
  <div class="bk-grid">
    <div>
      <article class="bk-card">
        <div class="bk-row"><h2>کتاب فعلی</h2><button class="btn" type="button" id="book-refresh">به‌روزرسانی</button></div>
        <div id="book-current" class="bk-space"></div>
        <form id="book-read-form" hidden>
          <div class="bk-fields">
            <label>تا آخر کدوم صفحه خوندی؟<input id="book-read-page" type="number" inputmode="numeric" min="1" max="100000" step="1" required></label>
            <label>تاریخ مطالعه<input id="book-read-day" type="date" required></label>
          </div>
          <label>چی از این بخش یاد گرفتی؟ <small>اختیاری</small><textarea id="book-read-notes" maxlength="2000" placeholder="نکته‌ای که می‌خوای یادت بمونه"></textarea></label>
          <div class="bk-actions">
            <button type="submit" class="btn bk-primary" id="book-save-log">ثبت مطالعه</button>
            <button type="button" class="btn" id="book-fill-target">وارد کردن صفحهٔ هدف امروز</button>
          </div>
        </form>
        <p id="book-status" class="bk-live" role="status"></p>
      </article>
      <article class="bk-card">
        <div class="bk-row"><h2>سابقهٔ مطالعه</h2><small id="book-log-count"></small></div>
        <div id="book-history"></div>
        <button type="button" class="btn bk-space" id="book-more" hidden>مشاهدهٔ سابقهٔ بیشتر</button>
      </article>
    </div>
    <div>
      <article class="bk-card">
        <h2>کتابخانهٔ من</h2>
        <div id="book-library" class="bk-space"></div>
      </article>
      <article class="bk-card">
        <h2>اضافه کردن کتاب</h2>
        <form id="book-add-form">
          <label>اسم کتاب<input id="book-title" maxlength="160" placeholder="مثلاً نام کتاب بعدی" required></label>
          <div class="bk-fields">
            <label>آخرین صفحه‌ای که قبلاً خوندی<input id="book-start-page" type="number" inputmode="numeric" min="0" max="100000" step="1" value="0" required></label>
            <label>تعداد صفحات کتاب <small>اختیاری</small><input id="book-total-pages" type="number" inputmode="numeric" min="1" max="100000" step="1" placeholder="اگر می‌دونی"></label>
          </div>
          <p class="bk-muted bk-space">صفحهٔ شروع جزو مطالعهٔ امروز حساب نمی‌شه. اگر کتابی در حال مطالعه باشه، کتاب جدید توی صف می‌ره.</p>
          <div class="bk-actions"><button type="submit" id="book-add" class="btn bk-primary">اضافه کردن کتاب</button></div>
        </form>
      </article>
    </div>
  </div>
</section>
<script>
(() => {
  'use strict';
  const pane = document.getElementById('reading-app');
  const get = id => pane.querySelector('#' + id);
  const el = (tag, text, cls) => {
    const n = document.createElement(tag);
    if (text !== undefined) n.textContent = text;
    if (cls) n.className = cls;
    return n;
  };
  const button = (label, action) => {
    const b = el('button', label, 'btn');
    b.type = 'button';
    b.addEventListener('click', action);
    return b;
  };
  const fa = new Intl.NumberFormat('fa-IR');
  const shortDate = new Intl.DateTimeFormat('fa-IR', {year:'numeric', month:'long', day:'numeric'});
  const fmt = n => fa.format(n);
  const nowDay = () => {
    const date = new Date();
    return [date.getFullYear(), date.getMonth() + 1, date.getDate()].map(n => String(n).padStart(2, '0')).join('-');
  };
  const dateLabel = day => {
    const d = new Date(day + 'T12:00:00');
    return Number.isNaN(d.getTime()) ? day : shortDate.format(d);
  };
  const url = '/api/book-tracker';
  const readForm = get('book-read-form');
  const readDay = get('book-read-day');
  const readPage = get('book-read-page');
  const readNotes = get('book-read-notes');
  const addForm = get('book-add-form');
  let books = [];
  let sessions = [];
  let goal = 5;
  let active;
  let activeRendered;
  let targetPage;
  let historyLimit = 8;
  let loaded = false;
  let busy = false;
  let requestNo = 0;
  let defaultDay = nowDay();
  readDay.value = defaultDay;
  readDay.max = defaultDay;

  function status(msg, error = false) {
    const n = get('book-status');
    n.textContent = msg;
    n.dataset.error = String(error);
  }
  async function request(data) {
    const res = await fetch(url, data ? {
      method:'POST', credentials:'same-origin',
      headers:{Accept:'application/json','Content-Type':'application/json'},
      body:JSON.stringify(data)
    } : {credentials:'same-origin',headers:{Accept:'application/json'}});
    let result;
    try { result = await res.json(); } catch (_) { result = null; }
    if (!res.ok) {
      if (res.status === 401 || res.status === 403) throw new Error('اول دوباره وارد برنامه شو و بعد امتحان کن.');
      throw new Error(result && typeof result.error === 'string' ? result.error : 'ارتباط با برنامه برقرار نشد.');
    }
    return result;
  }

  function render() {
    active = books.find(b => b.state === 'active');
    const today = nowDay();
    readDay.max = today;
    const pages = sessions.filter(s => s.day === today).reduce((total, s) =>
      total + Math.max(0, Number(s.to_page) - Number(s.from_page)), 0);
    const remaining = Math.max(0, goal - pages);
    const progress = get('book-day-progress');
    progress.max = goal;
    progress.value = Math.min(goal, pages);
    get('book-today-caption').textContent = 'امروز: ' + fmt(pages) + ' از ' + fmt(goal) + ' صفحه';
    get('book-today-status').textContent = !loaded ? 'در حال بارگذاری…' : remaining ?
      fmt(remaining) + ' صفحه تا هدف امروز مونده.' : 'هدف امروز رو انجام دادی.';
    const current = get('book-current');
    targetPage = undefined;
    if (!active) {
      current.replaceChildren(el('p', loaded ? 'کتاب فعالی نداری. از صف یکی رو شروع کن یا کتاب جدید اضافه کن.' : 'در حال بارگذاری کتاب فعلی…', 'bk-muted'));
    } else {
      const currentPage = Number(active.current_page);
      const totalPages = active.total_pages == null ? null : Number(active.total_pages);
      const needsPages = remaining > 0 && (totalPages == null || currentPage < totalPages);
      targetPage = needsPages && currentPage < 100000 ? Math.min(totalPages ?? 100000, currentPage + remaining) : undefined;
      const titleRow = el('div', undefined, 'bk-row');
      titleRow.append(el('h3', active.title), el('small', 'در حال مطالعه'));
      const label = currentPage ? 'آخرین صفحهٔ خوانده‌شده: ' + fmt(currentPage) : 'هنوز صفحه‌ای نخوندی.';
      const position = el('p', label + (totalPages == null ? '' : ' / ' + fmt(totalPages)), 'bk-space');
      const detail = targetPage !== undefined ? 'برای امروز تا صفحهٔ ' + fmt(targetPage) + ' بخون.' :
        totalPages != null && currentPage >= totalPages ? 'به آخر کتاب رسیدی؛ می‌تونی کتاب رو تمام‌شده ثبت کنی.' : 'می‌تونی نتیجهٔ مطالعهٔ امروز رو در سابقه ببینی.';
      const finish = el('div', undefined, 'bk-actions');
      finish.append(button('ثبت پایان کتاب', () => {
        if (busy) return;
        const message = totalPages != null && currentPage < totalPages ?
          'هنوز ' + fmt(totalPages - currentPage) + ' صفحه تا پایانِ ثبت‌شده مونده. این کتاب رو تمام‌شده ثبت کنم؟' :
          'این کتاب رو تمام‌شده ثبت کنم؟';
        if (window.confirm(message)) mutate({action:'finish', id:active.id}, 'کتاب تمام‌شده ثبت شد. می‌تونی کتاب بعدی رو شروع کنی.');
      }));
      const blocks = [titleRow, position];
      if (totalPages != null) {
        const meter = el('progress', undefined, 'bk-meter');
        meter.max = totalPages;
        meter.value = currentPage;
        meter.setAttribute('aria-label', 'پیشرفت در کتاب فعلی');
        blocks.push(meter);
      }
      current.replaceChildren(...blocks, el('p', detail, 'bk-muted'), finish);
      readPage.min = currentPage + 1;
      readPage.max = totalPages ?? 100000;
    }
    if (activeRendered !== (active && active.id)) {
      readPage.value = '';
      readNotes.value = '';
      activeRendered = active && active.id;
    }
    readForm.hidden = !active || (active.total_pages != null && active.current_page >= active.total_pages);
    get('book-fill-target').hidden = targetPage === undefined;
    renderLibrary();
    renderHistory();
  }

  function renderLibrary() {
    const library = get('book-library');
    if (!books.length) {
      library.replaceChildren(el('p', loaded ? 'کتابی اینجا ثبت نشده.' : 'در حال بارگذاری…', 'bk-muted'));
      return;
    }
    const labels = {active:'در حال مطالعه',queued:'در صف',done:'تمام‌شده'};
    const order = {active:0,queued:1,done:2};
    library.replaceChildren(...books.slice().sort((a,b) => order[a.state] - order[b.state]).map(book => {
      const item = el('div', undefined, 'bk-item');
      const row = el('div', undefined, 'bk-row');
      row.append(el('strong', book.title), el('small', labels[book.state] || ''));
      item.append(row);
      const caption = book.current_page > 0 ? 'صفحهٔ ' + fmt(book.current_page) : 'هنوز مطالعه ثبت نشده';
      item.append(el('p', caption + (book.total_pages == null ? '' : ' از ' + fmt(book.total_pages)), 'bk-muted'));
      if (!active && ['queued','done'].includes(book.state)) {
        const actions = el('div', undefined, 'bk-actions');
        const reopen = book.state === 'done';
        actions.append(button(reopen ? 'ادامهٔ همین کتاب' : 'شروع این کتاب',
          () => mutate({action:reopen ? 'reopen' : 'start', id:book.id}, 'کتاب فعال شد.')));
        item.append(actions);
      }
      return item;
    }));
  }

  function renderHistory() {
    const history = get('book-history');
    const logCount = get('book-log-count');
    logCount.textContent = loaded ? fmt(sessions.length) + ' ثبت' : '';
    get('book-more').hidden = sessions.length <= historyLimit;
    if (!sessions.length) {
      history.replaceChildren(el('p', loaded ? 'هنوز مطالعه‌ای ثبت نکردی.' : 'در حال بارگذاری…', 'bk-muted bk-space'));
      return;
    }
    const bookMap = new Map(books.map(b => [b.id,b]));
    const newest = new Map();
    for (const log of sessions) if (!newest.has(log.book_id) || Number(log.id) > Number(newest.get(log.book_id))) newest.set(log.book_id, log.id);
    const rows = [...sessions].sort((a,b) => b.day.localeCompare(a.day) || Number(b.id)-Number(a.id)).slice(0,historyLimit);
    history.replaceChildren(...rows.map(log => {
      const book = bookMap.get(log.book_id);
      const row = el('div', undefined, 'bk-item');
      const header = el('div', undefined, 'bk-row');
      header.append(el('strong', book ? book.title : 'کتاب'), el('small', dateLabel(log.day)));
      const from = Number(log.from_page), to = Number(log.to_page);
      row.append(header, el('p', 'صفحهٔ ' + fmt(from + 1) + ' تا ' + fmt(to) + ' · ' + fmt(to - from) + ' صفحه'));
      if (log.notes) row.append(el('p', log.notes, 'bk-muted'));
      if (newest.get(log.book_id) === log.id && book && book.state === 'active') {
        const actions = el('div', undefined, 'bk-actions');
        actions.append(button('حذف آخرین ثبت', () => {
          if (busy) return;
          if (window.confirm('این ثبت حذف بشه و شمارهٔ صفحه به قبل از این جلسه برگرده؟')) {
            mutate({action:'remove_log', id:log.id}, 'ثبت حذف شد و شمارهٔ صفحه برگشت.');
          }
        }));
        row.append(actions);
      }
      return row;
    }));
  }

  async function load() {
    const id = ++requestNo;
    try {
      const data = await request();
      if (id !== requestNo) return;
      if (!data || !Array.isArray(data.books) || !Array.isArray(data.sessions)) throw new Error('اطلاعات کتاب‌ها بارگذاری نشد.');
      books = data.books;
      sessions = data.sessions;
      if (Number.isInteger(data.goal) && data.goal > 0) goal = data.goal;
      loaded = true;
      if (get('book-status').dataset.error === 'true') status('');
      render();
    } catch (e) {
      if (id === requestNo) {
        status(e.message, true);
        if (!loaded) get('book-today-status').textContent = 'اطلاعات بارگذاری نشد.';
      }
    }
  }

  async function mutate(data, success, after) {
    if (busy) return;
    busy = true;
    get('book-save-log').disabled = true;
    get('book-add').disabled = true;
    try {
      const result = await request(data);
      if (!result || !result.ok) throw new Error('تغییر ثبت نشد. دوباره امتحان کن.');
      if (after) after();
      status(success);
      await load();
    } catch (e) {
      status(e.message, true);
    } finally {
      busy = false;
      get('book-save-log').disabled = false;
      get('book-add').disabled = false;
    }
  }

  addForm.addEventListener('submit', e => {
    e.preventDefault();
    const title = get('book-title').value.trim();
    const startPage = Number(get('book-start-page').value);
    const total = get('book-total-pages').value;
    const totalPages = total === '' ? null : Number(total);
    if (!title) return status('اسم کتاب رو بنویس.', true);
    if (totalPages !== null && startPage >= totalPages) return status('صفحهٔ شروع باید کمتر از تعداد صفحات کتاب باشه.', true);
    mutate({action:'add', title, start_page:startPage, total_pages:totalPages}, 'کتاب اضافه شد.', () => addForm.reset());
  });
  readForm.addEventListener('submit', e => {
    e.preventDefault();
    if (!active) return;
    const page = Number(readPage.value);
    mutate({action:'log', id:active.id, day:readDay.value, page, notes:readNotes.value.trim()},
      fmt(page - Number(active.current_page)) + ' صفحه ثبت شد.', () => {readPage.value = ''; readNotes.value = '';});
  });
  get('book-fill-target').addEventListener('click', () => {
    if (targetPage === undefined) return;
    readPage.value = targetPage;
    defaultDay = nowDay();
    readDay.value = defaultDay;
    readNotes.focus();
  });
  get('book-refresh').addEventListener('click', () => load());
  get('book-more').addEventListener('click', () => {historyLimit += 8; renderHistory();});
  document.addEventListener('daily:habit-kind', e => {
    pane.hidden = e.detail !== 'reading';
    if (!pane.hidden) {
      if (!readDay.value || readDay.value === defaultDay) {
        defaultDay = nowDay();
        readDay.value = defaultDay;
      }
      load();
    }
  });
  render();
})();
</script>
"""
