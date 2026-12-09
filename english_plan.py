"""Weekly study plan displayed within the English dashboard."""

WEEK_HTML = r"""
<style>
#week-plan {margin:0 0 16px}
#week-plan .w-head,#week-plan .w-days,#week-plan .w-options{display:flex;flex-wrap:wrap;gap:7px;align-items:center}
#week-plan .w-head{justify-content:space-between}
#week-plan .w-days{margin:12px 0}
#week-plan .w-days button{flex:1;white-space:normal;min-inline-size:96px;font-size:13px}
#week-plan [aria-pressed=true]{border-color:var(--accent);outline:1px solid var(--accent)}
#week-plan .w-topics{margin-top:12px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
#week-plan details{border:1px solid var(--stroke2);border-radius:11px;padding:8px;min-width:0}
#week-plan summary{cursor:pointer;font-weight:800}
#week-plan p{margin-block:5px}
#week-plan ul{padding-inline-start:20px;margin-block:6px;overflow-wrap:anywhere}
#week-plan li{margin-block:5px}
#week-plan progress{width:100%;margin:7px 0 0}
#week-plan .w-vocab{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
#week-plan .w-check{display:flex;gap:7px;align-items:center;margin-top:8px;padding:4px 0}
#week-plan .w-check input{width:auto;accent-color:var(--accent)}
#week-plan .w-sub{margin:12px 0}
#week-plan [hidden]{display:none!important}
@media(max-width:550px){#week-plan .w-topics{grid-template-columns:minmax(0,1fr)}}
</style>
<article class="en-card" id="week-plan" dir="rtl" aria-labelledby="w-heading">
  <div class="w-head">
    <div><h2 id="w-heading">برنامهٔ هفتگی ۶۰ دقیقه‌ای</h2><p id="w-dates" class="en-muted"></p></div>
    <div class="w-options">
      <button class="btn" type="button" id="w-prev">هفتهٔ قبل</button>
      <button class="btn" type="button" id="w-now">شروع درس امروز</button>
      <button class="btn" type="button" id="w-next">هفتهٔ بعد</button>
    </div>
  </div>
  <p class="en-muted">۱۵ دقیقه واژگان، ۱۰ هم‌آیی‌ها، ۱۰ افعال چندکلمه‌ای و اصطلاح، ۱۰ گرامر، ۱۰ مهارت عملی، ۵ مرور. تیک‌ها انجام فعالیت را نشان می‌دهند؛ زمان واقعی را در فرم «ثبت مطالعه» وارد کن.</p>
  <div id="w-total" aria-live="polite"></div>
  <progress id="w-progress" value="0" max="42" aria-label="پیشرفت هفتگی"></progress>
  <div class="w-days" id="w-days" role="group" aria-label="روزهای هفته"></div>
  <p class="en-muted" id="w-message" role="status"></p>
  <h3 id="w-day-title"></h3>
  <p id="w-description" class="en-muted"></p>
  <div id="w-topics" class="w-topics"></div>
  <details class="w-sub" id="w-review"><summary id="w-review-title">مرور فاصله‌دار</summary><div id="w-review-cards"></div></details>
  <p class="en-muted">محتوای این بخش یک بستهٔ شروع است. چک‌لیست در هفته‌های بعد جداگانه ذخیره می‌شود؛ درس‌های بیشتر در بانک پایین صفحه‌اند.</p>
</article>
<script>
(() => {
  const panel = document.getElementById('week-plan');
  const get = id => document.getElementById(id);
  const dataset = __WEEK_DATA__;
  const titles = dataset.map(row => row.slice(0,3)).concat([['جمعه','Weekly Review & Assessment','مرور و ارزیابی']]);
  const slotNames = ['واژگان','هم‌آیی‌ها (Collocations)','افعال چندکلمه‌ای و اصطلاح‌ها','گرامر','مهارت عملی','مرور'];
  const mins = [15,10,10,10,10,5];
  const nf = new Intl.NumberFormat('fa-IR');
  const df = new Intl.DateTimeFormat('fa-IR',{day:'numeric', month:'long'});
  const el = (t,s) => {const a=document.createElement(t);if(s!==undefined)a.textContent=s;return a;};
  const bdi = s => {const a=el('bdi',s);a.dir='ltr';a.lang='en';return a;};
  const local = d => [d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');
  const move = (d,n) => new Date(d.getFullYear(),d.getMonth(),d.getDate()+n,12);
  const saturday = d => move(d,-((d.getDay()+1)%7));
  const pair = s => s.split('|').map(v => {const i=v.indexOf(':');return [v.slice(0,i),v.slice(i+1)];});
  const vocabulary = dataset.flatMap(day => pair(day[3]));
  let week = saturday(new Date()), day = (new Date().getDay()+1)%7, state = null, loading = 0, pending = false;
  function button(label, fn) { const b=el('button',label); b.type='button'; b.className='btn'; b.onclick=fn; return b; }
  function msg(text) { get('w-message').textContent=text; }
  async function api(url,data) {
    const resp=await fetch(url,data ? {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)} : {});
    const payload=await resp.json();
    if(!resp.ok || payload.ok===false) throw Error(payload.message || 'ذخیره انجام نشد.');
    return payload;
  }
  function path() { return '/api/english-plan/'+local(week); }
  async function load() {
    const mark=++loading;
    try {
      const result=await api(path());
      if(mark!==loading)return;
      state=result;
      render();
    } catch (e) { if(mark===loading)msg(e.message || 'برنامه بارگذاری نشد.'); }
  }
  async function update(data) {
    if(pending || !state)return;
    pending=true;
    const url=path();
    msg('در حال ذخیره…');
    panel.querySelectorAll('button,input').forEach(x=>x.disabled=true);
    try { await api(url,data); msg('ذخیره شد.'); }
    catch (e) { msg(e.message || 'ذخیره نشد.'); }
    finally {
      pending=false;
      panel.querySelectorAll('button').forEach(x=>x.disabled=false);
      if(path()===url) { render(); await load(); }
    }
  }
  function list(terms, withReview, start) {
    const ul=el('ul');
    terms.forEach(([term,meaning],i) => {
      const li=el('li');
      const line=el('div');line.className='w-vocab';line.append(bdi(term),el('span','– '+meaning));
      if(withReview) {
        const wordId=start+i;
        const saved=state && state.reviews.some(x=>x.word_id===wordId);
        if ('speechSynthesis' in window) {
          line.append(button('تلفظ',() => {
            const utterance = new SpeechSynthesisUtterance(term);utterance.lang='en-GB';speechSynthesis.cancel();speechSynthesis.speak(utterance);
          }));
        }
        const add=button(saved?'در صف مرور':'افزودن به مرور',() => update({action:'add',id:wordId,day:local(new Date())}));
        add.disabled=!state || saved;
        line.append(add);
      }
      li.append(line);ul.append(li);
    });
    return ul;
  }
  const friday = [
    'از واژه‌های شش روز گذشته ۱۲ مورد را بدون نگاه کردن به معنی به یاد بیاور. در پایان مواردی که اشتباه کردی دوباره علامت بزن.',
    'با ۵ هم‌آیی از حداقل سه موضوع مختلف، جمله بساز. بررسی کن که فعل هر عبارت را درست انتخاب کرده باشی.',
    'چهار عبارت یا اصطلاح را بدون دیدن فارسی در یک دیالوگ کوتاه به کار ببر.',
    'یک شرطی وارونه، یک جمله با might have و یک جمله با whereas بنویس.',
    '۹۰ ثانیه دربارهٔ یک موضوع هفته صحبت کن. ضبط را گوش بده و سه اصلاح بنویس: یکی واژه، یکی دستور، یکی وضوح استدلال.',
    'صف مرور را بررسی کن و سه مورد دشوار را در فرم ثبت مطالعه یادداشت کن.'
  ];
  const mini=[
    ['برای آزمودن یک فرضیه چه هم‌آیی‌ای مناسب است؟','test a hypothesis'],
    ['این جمله را وارونه کن: If we had checked the figures, we would have noticed the problem.','Had we checked the figures, we would have noticed the problem.'],
    ['معادل «هنوز نتیجهٔ قطعی نداریم» چیست؟','The jury is still out.']
  ];
  function context(index) {
    if(day===6) {
      const area=el('div');area.append(el('p',friday[index]));
      if (index===3 || index===5) for(const [prompt,answer] of mini.slice(index===3?1:0,index===3?2:3)) {
        const box=el('details');box.append(el('summary',prompt),bdi(answer));area.append(box);
      }
      return area;
    }
    const row=dataset[day];
    if(index<3)return list(pair(row[index+3]),index===0,day*10);
    if(index===3) {
      const d=el('div');d.append(bdi(row[6]),el('p',row[7]),el('p',row[8]));return d;
    }
    if(index===4) {
      const area=el('div');area.append(el('p',row[9]));
      if(day===4) {
        const sample='In a small study, students who slept longer tended to perform better on a focus test. The results appear to suggest a link, but they do not establish causality. For example, stress might have affected both sleep and test performance.';
        if('speechSynthesis' in window) area.append(button('تمرین شنیداری: پخش متن',()=>{
          const voice=new SpeechSynthesisUtterance(sample);voice.lang='en-GB';voice.rate=0.9;
          speechSynthesis.cancel();speechSynthesis.speak(voice);
        }));
        area.append(el('p','بعد از شنیدن: نتیجه چه بود؟ آیا علیت ثابت شد؟ کدام عامل ممکن است هر دو متغیر را تغییر داده باشد؟'));
        const details=el('details');details.append(el('summary','متن و پاسخ شنیداری'),bdi(sample),el('p','همبستگی بین خواب و تمرکز، نه اثبات علیت؛ استرس می‌تواند بر هر دو اثر بگذارد.'));area.append(details);
      }
      return area;
    }
    const d=el('div');d.append(el('p','معنی ۳ واژهٔ جلسهٔ قبل را بدون نگاه کردن به پاسخ بگو. بعد مرورهای موعدرسیده را باز کن.'),button('برو به مرور فاصله‌دار',()=>{
      get('w-review').open=true;get('w-review').scrollIntoView({block:'nearest'});
    }));return d;
  }
  function renderReview() {
    const today=local(new Date());
    const all=state ? state.reviews : [];
    const due=all.filter(x=>x.due && x.due<=today);
    get('w-review-title').textContent='مرور فاصله‌دار · '+nf.format(due.length)+' واژه برای امروز';
    const dest=get('w-review-cards');
    const frag=document.createDocumentFragment();
    frag.append(el('p','روز یادگیری واژه را اضافه کن. مرورهای موفق برای روزهای ۱، ۳، ۷، ۱۴ و ۳۰ برنامه‌ریزی می‌شوند. اگر یادت نیامد، از فردا دوباره شروع می‌شود.'));
    if(!due.length) frag.append(el('p',all.some(x=>x.due)?'امروز مرور سررسیدشده نداری.':'واژه‌ای برای مرور امروز نداری.'));
    due.forEach(x=>{
      const v=vocabulary[x.word_id];if(!v)return;
      const d=el('details');d.append(el('summary',v[0]),el('p',v[1]));
      const controls=el('p');controls.className='w-options';
      controls.append(...[true,false].map(flag=>button(flag?'یادم بود':'یادم نبود',()=>update({action:'recall',id:x.word_id,remembered:flag,day:today}))));
      d.append(controls);frag.append(d);
    });
    dest.replaceChildren(frag);
  }
  function render() {
    const checks=new Set(state?state.checks:[]);
    get('w-dates').textContent=df.format(week)+' تا '+df.format(move(week,6));
    get('w-total').textContent=nf.format(checks.size)+' از ۴۲ فعالیت · '+nf.format(Math.round(checks.size*100/42))+'٪';
    get('w-progress').value=checks.size;
    get('w-days').replaceChildren(...titles.map((row,d)=>{
      const count=[0,1,2,3,4,5].filter(n=>checks.has(d*6+n)).length;
      const b=button(row[0]+' · '+nf.format(count)+'/۶',()=>{day=d;render(); get('w-day-title').focus();});
      b.setAttribute('aria-pressed',String(day===d));b.title=row[1];return b;
    }));
    const heading=get('w-day-title');heading.tabIndex=-1;
    heading.replaceChildren(el('span',titles[day][0]+' · '+titles[day][2]+' | '),bdi(titles[day][1]));
    const diff = state?.first_week ? Math.round((Date.parse(local(week))-Date.parse(state.first_week))/604800000) : -1;
    get('w-description').textContent=day===6 && diff>=3 && (diff+1)%4===0
      ? 'ارزیابی چهار‌هفته‌ای: از هر شش موضوع نمونه بگیر، یک متن و یک پاسخ شفاهی بنویس و اشتباه‌های پرتکرار را مقایسه کن.'
      : (day===6 ? 'تمرین ارزیابی هفته؛ تسلط زبانی را فقط از روی این چک‌لیست قضاوت نکن.' : 'هر فعالیت را باز کن و پس از انجام تیک بزن.');
    const expanded=[...get('w-topics').querySelectorAll('details')].filter(x=>x.open).map(x=>x.dataset.slot);
    get('w-topics').replaceChildren(...slotNames.map((name,i)=>{
      const id=day*6+i, d=el('details'); d.dataset.slot=String(id);d.open=expanded.includes(String(id)) || i===0;
      const summary=el('summary',name+' · '+nf.format(mins[i])+' دقیقه'+(checks.has(id)?' ✓':''));
      const label=el('label');label.className='w-check';const c=el('input');c.type='checkbox';c.checked=checks.has(id);c.disabled=!state || pending;
      c.onchange=()=>update({action:'check',id,checked:c.checked});
      label.append(c,el('span','انجام دادم: '+name));d.append(summary,context(i),label);return d;
    }));
    renderReview();
  }
  function setWeek(shift) {
    if(pending)return;
    week=shift ? move(week,shift*7) : saturday(new Date());
    if(!shift)day=(new Date().getDay()+1)%7;
    state=null;msg('');render();load();
  }
  get('w-prev').onclick=()=>setWeek(-1);
  get('w-now').onclick=()=>setWeek(0);
  get('w-next').onclick=()=>setWeek(1);
  document.addEventListener('daily:view',e=>{if(e.detail==='english' && !pending)load();});
  render();
})();
</script>
""".replace("__WEEK_DATA__", r'''[["شنبه","Business & Career","کسب‌وکار و مسیر شغلی","revenue:درآمد فروش|overhead:هزینه‌های سربار|retention:حفظ مشتری یا نیرو|stakeholder:ذی‌نفع|feasibility:امکان‌پذیری|benchmark:معیار مقایسه|turnover:نرخ جابه‌جایی نیروی کار یا گردش مالی|viable:قابل اجرا و دوام‌پذیر|streamline:ساده و کارآمد کردن|outsource:برون‌سپاری کردن","meet a deadline:کار را تا موعد تمام کردن|raise capital:جذب سرمایه|conduct market research:تحقیق بازار انجام دادن|retain customers:مشتری‌ها را حفظ کردن|reach a consensus:به توافق رسیدن","follow up:پیگیری کردن|take on:به عهده گرفتن|scale up:گسترش دادن|get the ball rolling:کار را راه انداختن|get a foot in the door:اولین فرصت ورود به یک حوزه را گرفتن","Advanced conditionals","Inversion: Had we checked the budget, we would have avoided the delay. Mixed conditional: If I had taken that course, I would be more confident now.","یک جملهٔ شرطی وارونه و یک شرطی ترکیبی دربارهٔ یک پروژه بنویس.","دو دقیقه از مسیر شغلی‌ات بگو؛ یک تصمیم، یک هزینه و یک نتیجه را توضیح بده. حداقل سه عبارت امروز را به کار ببر."],["یکشنبه","Technology & AI","فناوری و هوش مصنوعی","deployment:استقرار|inference:استنتاج مدل|latency:تأخیر پاسخ|throughput:حجم پردازش در واحد زمان|bias:سوگیری|robust:مقاوم و پایدار|interpretability:تفسیرپذیری|synthetic:مصنوعی|redundancy:افزونگی یا وجود نسخهٔ پشتیبان|mitigate:کاهش دادن اثر منفی","process data:پردازش داده‌ها|reduce latency:کاهش تأخیر|detect anomalies:تشخیص موارد نامعمول|validate assumptions:اعتبارسنجی پیش‌فرض‌ها|train a model:آموزش مدل","roll out:عرضهٔ تدریجی کردن|phase out:به‌تدریج کنار گذاشتن|opt in:داوطلبانه انتخاب کردن|under the hood:پشت صحنهٔ فنی|a double-edged sword:شمشیر دولبه","Modal perfects","The system might have misread the input. The team should have tested more edge cases.","دربارهٔ یک خطای فرضی، یک احتمال و یک انتقاد با might have و should have بنویس.","یک قابلیت هوشمند انتخاب کن. خلاصهٔ ۱۲۰ کلمه‌ای دربارهٔ مزیت، ضعف و معیار موفقیتش بنویس."],["دوشنبه","Psychology & Human Behavior","روان‌شناسی و رفتار","cognition:شناخت|reinforcement:تقویت رفتار|impulse:میل ناگهانی|resilience:تاب‌آوری|perception:ادراک|conformity:هم‌رنگی با جمع|avoidance:اجتناب|counterintuitive:خلاف شهود|intrinsic:ذاتی یا درونی|distort:تحریف کردن","form a habit:عادت شکل دادن|resist temptation:در برابر وسوسه مقاومت کردن|challenge a belief:یک باور را به چالش کشیدن|exert pressure:فشار وارد کردن|regulate emotions:هیجان‌ها را تنظیم کردن","give in:تسلیم شدن|act on:بر اساس چیزی عمل کردن|bottle up:احساسات را سرکوب کردن|go against the grain:خلاف رویهٔ معمول عمل کردن|second nature:کاری که کاملاً طبیعی و عادتی شده","Cleft sentences","What keeps me consistent is a clear routine. It was social pressure that changed his decision.","یک باور را با What… is… و یک علت را با It was… that… برجسته کن.","یک دقیقه دربارهٔ عادتی که تغییرش سخت بوده صحبت کن. بعد ضبط را گوش بده و یک جمله را دقیق‌تر بازگو کن."],["سه‌شنبه","Economics & Finance","اقتصاد و امور مالی","liquidity:نقدشوندگی|yield:بازده|volatility:نوسان|subsidy:یارانه|deficit:کسری|leverage:اهرم مالی یا بهره‌گیری|appreciation:افزایش ارزش|downturn:رکود یا افت|disposable:قابل خرج پس از کسورات در disposable income|allocate:تخصیص دادن","curb inflation:مهار تورم|allocate resources:منابع را تخصیص دادن|raise interest rates:نرخ بهره را بالا بردن|run a deficit:دچار کسری بودن|diversify a portfolio:سبد را متنوع کردن","cut back:کاهش دادن|bail out:نجات مالی دادن|write off:از حساب حذف کردن|in the red:در وضعیت زیان|tighten your belt:کمربند را سفت کردن و کمتر خرج کردن","Participle clauses","Facing rising costs, the firm cut back on advertising. Driven by demand, prices increased.","دو جملهٔ علت‌دار را به جملهٔ فشرده با participle تبدیل کن؛ فاعل را یکسان نگه دار.","با یک مثال فرضی توضیح بده چرا یک کسب‌وکار فروش بیشتر دارد ولی کمبود نقدینگی دارد. سه عبارت امروز را به کار ببر."],["چهارشنبه","Science & Society","علم و جامعه","hypothesis:فرضیه|causality:علیت|replicate:تکرارپذیر کردن یا تکرار آزمون|consensus:اجماع|confounding:مخدوش‌کننده|rigorous:دقیق و سخت‌گیرانه|disseminate:منتشر کردن|inconclusive:بی‌نتیجهٔ قطعی|empirical:تجربی و مبتنی بر مشاهده|implication:پیامد یا دلالت","test a hypothesis:فرضیه را آزمودن|draw a conclusion:نتیجه‌گیری کردن|establish causality:رابطهٔ علّی را اثبات کردن|peer-reviewed research:پژوهش داوری‌شده|present evidence:شواهد ارائه دادن","rule out:یک احتمال را رد کردن|carry out:انجام دادن|build on:بر یافته‌ای بنا کردن|take it with a grain of salt:با احتیاط پذیرفتن|the jury is still out:هنوز نتیجهٔ قطعی نداریم","Hedging for evidence","The results appear to suggest a link. The study does not necessarily establish causality.","ادعای «این یافته ثابت می‌کند…» را با دو عبارت احتیاطی بازنویسی کن.","یک مطالعهٔ فرضی دربارهٔ خواب و تمرکز مثال بزن. فرق همبستگی و علیت و یک عامل مخدوش‌کننده را توضیح بده."],["پنجشنبه","Communication & Critical Thinking","ارتباط و تفکر انتقادی","premise:مقدمهٔ استدلال|fallacy:مغالطه|nuance:ظرافت معنایی|coherent:منسجم|rebuttal:رد مستدل|credible:معتبر و باورپذیر|ambiguous:مبهم یا چندپهلو|concession:پذیرش بخشی از نظر مقابل|rhetoric:شیوهٔ بیان اقناعی|substantiate:با مدرک تقویت کردن","make a concession:بخشی از حرف طرف مقابل را پذیرفتن|identify a fallacy:مغالطه را تشخیص دادن|substantiate a claim:برای ادعا شاهد آوردن|draw a distinction:تفاوت روشن قائل شدن|reach an agreement:به توافق رسیدن","bring up:موضوعی را مطرح کردن|spell out:واضح و با جزئیات گفتن|back up:با شاهد پشتیبانی کردن|read between the lines:معنای ضمنی را فهمیدن|play devil’s advocate:برای امتحان استدلال نقش مخالف را گرفتن","Concession and contrast","Admittedly, costs are high. Nevertheless, the change could pay off. Whereas X focuses on speed, Y values accuracy.","یک اعتراض را بپذیر و با nevertheless پاسخ بده؛ بعد دو دیدگاه را با whereas مقایسه کن.","متنی کوتاه بنویس: ادعا، یک شاهد، بهترین اعتراض طرف مقابل و پاسخ خودت. بدون اغراق نتیجه‌گیری کن."]]''')
