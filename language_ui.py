"""Self-contained English study and progress pane for Project Manager."""

from english_plan import WEEK_HTML

LANGUAGE_HTML = r"""
<style>
#english-pane{max-width:1240px;margin:0 auto;padding:24px 20px 70px}
#english-pane[hidden],#english-pane [hidden]{display:none!important}
#english-pane h1,#english-pane h2,#english-pane h3,#english-pane p{margin:0}
#english-pane .en-hero{padding:clamp(16px,4vw,36px);background:linear-gradient(130deg,var(--accent-soft),var(--panel) 72%);border:1px solid var(--accent-line);border-radius:20px;margin-bottom:16px}
#english-pane .en-hero h1{font-size:clamp(24px,5vw,36px);line-height:1.35;margin:5px 0}
#english-pane .en-muted,#english-pane small{color:var(--dim)}
#english-pane .en-disclosure{background:var(--panel);border:1px solid var(--stroke2);border-radius:12px;margin:9px 0;padding:9px 12px}
#english-pane .en-disclosure>summary{cursor:pointer;font-weight:700}
#english-pane .en-disclosure>.en-card{margin-top:8px}
#english-pane .en-grid{display:grid;grid-template-columns:minmax(0,1.65fr) minmax(0,1fr);gap:14px;align-items:start}
#english-pane .en-card{min-width:0;background:var(--panel);border:1px solid var(--stroke2);border-radius:16px;padding:clamp(13px,3vw,20px)}
#english-pane .en-card+.en-card,#english-pane .en-spacing{margin-top:13px}
#english-pane .en-flex{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
#english-pane .en-stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:16px}
#english-pane .en-stat{background:var(--panel);border:1px solid var(--stroke2);border-radius:12px;padding:8px 10px;display:grid}
#english-pane .en-stat strong{font-size:19px}
#english-pane input,#english-pane textarea,#english-pane select{width:100%;min-width:0;border:1px solid var(--stroke2);border-radius:9px;padding:8px;background:var(--bg);color:var(--ink)}
#english-pane textarea{resize:vertical;min-height:75px}
#english-pane label{display:grid;gap:3px;margin-top:8px}
#english-pane .en-form-row{display:grid;grid-template-columns:1fr 1fr;gap:8px}
#english-pane .en-actions{display:flex;gap:7px;flex-wrap:wrap;margin-top:9px}
#english-pane .en-primary{background:var(--ink);color:var(--bg);border-color:var(--ink)}
#english-pane .en-primary:hover{background:var(--ink);color:var(--bg);opacity:.85}
#english-pane .en-words{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}
#english-pane .en-word,#english-pane .en-quiz{background:var(--panel2);border:1px solid var(--stroke2);border-radius:10px;padding:8px 10px;overflow-wrap:anywhere}
#english-pane .en-quiz{margin-top:8px}
#english-pane .en-quiz input[type=radio]{width:auto;margin:0}
#english-pane .en-quiz label{display:flex;align-items:center;justify-content:flex-start;gap:7px;margin:4px 0}
#english-pane [lang=en]{font-family:system-ui,sans-serif}
#english-pane .en-match{color:var(--ink);font-weight:750}
#english-pane .en-feedback:not(:empty){border-inline-start:2px solid var(--accent);padding-inline-start:7px;margin-top:6px}
#english-pane .en-record{padding:8px 0;border-bottom:1px solid var(--stroke2);overflow-wrap:anywhere}
#english-pane .en-record p{white-space:pre-wrap}
#english-pane .en-record .btn{padding:3px 8px}
#english-pane .en-live{min-height:1.5em;margin-top:6px;overflow-wrap:anywhere}
#english-pane .en-live[data-error=true]{color:var(--ink);font-weight:bold;border-inline-start:2px solid #e06060;padding-inline-start:7px}
#english-pane progress{width:100%;height:8px;accent-color:var(--accent)}
@media(max-width:780px){#english-pane .en-grid{grid-template-columns:1fr}}
@media(max-width:470px){#english-pane{padding:12px 12px 44px}#english-pane .en-stats{grid-template-columns:repeat(2,minmax(0,1fr))}#english-pane .en-words{grid-template-columns:1fr}}
</style>
<section id="english-pane" dir="rtl" aria-labelledby="en-title" hidden>
  <h1 id="en-title" style="position:absolute;width:1px;height:1px;overflow:hidden">زبان</h1>
  __ENGLISH_WEEK_PLAN__
  <details class="en-disclosure" id="en-log-panel"><summary>ثبت زمان و یادداشت</summary>
      <article class="en-card">
        <h2 id="en-form-title">ثبت مطالعه</h2>
        <p class="en-muted">درس همین‌جا یا تمرین خارج از سایت؛ چیزی که یاد گرفتی رو کوتاه یادداشت کن.</p>
        <form id="en-form">
          <div class="en-form-row">
            <label>تاریخ<input id="en-day" type="date" required></label>
            <label>مدت (دقیقه)<input id="en-amount" type="number" inputmode="numeric" min="1" max="1440" step="1" placeholder="۶۰" required></label>
          </div>
          <label>موضوع<input id="en-topic" maxlength="160" placeholder="مثلاً واژگان مذاکره" required></label>
          <label>چی یاد گرفتم؟<textarea id="en-notes" maxlength="2000" placeholder="عبارت‌ها، جملهٔ نمونه یا اشتباه‌هایی که اصلاح کردی"></textarea></label>
          <p id="en-linked" class="en-muted"></p>
          <div class="en-actions">
            <button type="submit" class="btn en-primary" id="en-save">ذخیره مطالعه</button>
            <button type="button" class="btn" id="en-clear" hidden>لغو و پاک‌کردن فرم</button>
          </div>
          <p id="en-status" class="en-live" role="status"></p>
        </form>
      </article>
  </details>
  <details class="en-disclosure" id="en-history-panel"><summary>پیشرفت و سابقه</summary>
  <div class="en-hero">
    <small>برنامهٔ واژگان انگلیسی</small>
    <p>شروع از B2، تمرین برای C1 و بعد C2. پیشرفت اینجا یعنی تمرین و درس ثبت‌شده، نه نتیجهٔ آزمون تعیین سطح.</p>
    <div class="en-stats">
      <div class="en-stat"><small>امروز / هدف</small><strong id="en-today">۰ / ۶۰</strong><small>دقیقه</small></div>
      <div class="en-stat"><small>۷ روز اخیر</small><strong id="en-week">۰</strong><small>دقیقه</small></div>
      <div class="en-stat"><small>تداوم مطالعه</small><strong id="en-streak">۰</strong><small>روز پیاپی</small></div>
      <div class="en-stat"><small>درس‌های ثبت‌شده</small><strong id="en-done">۰</strong><small id="en-bank-total"></small></div>
    </div>
    <progress id="en-progress" max="60" value="0" aria-label="پیشرفت تا هدف روزانه"></progress>
  </div>
    <div id="english-private-notes" class="private-plan-cards" hidden></div>
      <article class="en-card">
        <div class="en-flex"><h2>سابقهٔ مطالعه</h2><button type="button" class="btn" id="en-reload">به‌روزرسانی</button></div>
        <div id="en-history"></div>
        <button type="button" class="btn en-spacing" id="en-more" hidden>مشاهدهٔ موارد بیشتر</button>
      </article>
  </details>
  <details class="en-disclosure" id="en-bank-panel"><summary>درس‌های بیشتر و آزمون</summary>
      <article class="en-card">
        <small id="en-recommendation"></small>
        <div class="en-flex"><h2>بانک درس‌ها</h2><button class="btn" type="button" id="en-pick-today">برو به پیشنهاد امروز</button></div>
        <label>انتخاب درس<select id="en-picker"></select></label>
        <div class="en-spacing" id="en-lesson"></div>
        <h3 class="en-spacing">تمرین و بازخورد</h3>
        <div id="en-questions"></div>
        <div class="en-actions"><button class="btn en-primary" type="button" id="en-grade">بررسی جواب‌ها</button><button class="btn" type="button" id="en-use">ثبت این درس</button></div>
        <p id="en-score" class="en-live" role="status"></p>
        <h3 class="en-spacing">تمرین کاربردی</h3>
        <div id="en-production"></div>
      </article>
  </details>
</section>
<script>
(() => {
  'use strict';
  const lessons = [
    {id:'b2-priorities',level:'B2 → C1',name:'اولویت‌بندی کارها',words:[
      ['rule out','رد کردنِ یک احتمال یا گزینه','We can rule out a database outage.'],
      ['set aside','کنار گذاشتن زمان یا منابع برای کاری','I set aside an hour to review the plan.'],
      ['a trade-off','چشم‌پوشی از یک مزیت برای به‌دست‌آوردن مزیتی دیگر','There is a trade-off between speed and accuracy.']],
      quiz:[['We can ___ a network failure: the logs show a healthy connection.',['set aside','rule out','run into'],1,'شواهد یک احتمال را رد می‌کنند، پس rule out.'],['A smaller budget buys less flexibility. This is ___.',['a milestone','a follow-up','a trade-off'],2,'مزیت هزینهٔ کمتر در ازای انعطاف کمتر است.']],
      task:'دربارهٔ پروژه‌ای سه جمله بنویس: یک گزینه را رد کن، برای کاری زمان کنار بگذار و یک بده‌بستان را توضیح بده.',
      model:'We ruled out a full redesign. I set aside an hour for testing. The trade-off is that we can launch sooner, but the interface will stay basic.'},
    {id:'b2-feedback',level:'B2 → C1',name:'گرفتن و دادن بازخورد',words:[
      ['bring up','موضوعی را مطرح کردن','She brought up a concern in the meeting.'],
      ['clarify expectations','انتظارات را روشن کردن','Let’s clarify expectations before we start.'],
      ['take something on board','بازخورد یا پیشنهادی را جدی گرفتن و لحاظ کردن','We took their advice on board.']],
      quiz:[['Can I ___ one concern before we finish?',['bring up','carry out','put off'],0,'برای مطرح‌کردن یک موضوع، bring up طبیعی است.'],['They revised the draft after my feedback; they ___.',['ruled it out','took it on board','set it aside'],1,'پیشنهاد در نسخهٔ بعدی لحاظ شده است.']],
      task:'یک پیام سه‌جمله‌ای بنویس که در آن نگرانی را مطرح کنی و انتظارات را شفاف کنی.',
      model:'I’d like to bring up one concern about the schedule. Could we clarify expectations for the first draft? I’ll take your suggestions on board.'},
    {id:'b2-solving',level:'B2 → C1',name:'پیدا کردن و حل مسئله',words:[
      ['narrow down','تعداد گزینه‌ها یا دامنهٔ بررسی را کم کردن','The logs helped us narrow down the cause.'],
      ['a workaround','راه‌حل موقت یا غیرمستقیم','We used a workaround until the update arrived.'],
      ['address the root cause','علت اصلی را برطرف کردن','The patch addresses the root cause.']],
      quiz:[['Only three options remain. We have ___ the list.',['narrowed down','brought up','put up with'],0,'کم‌شدن گزینه‌ها به narrow down مربوط است.'],['This temporary fix is ___.',['a constraint','a workaround','a milestone'],1,'راه‌حل موقت یا دوربرگردان: a workaround.']],
      task:'یک گزارش کوتاه دربارهٔ یک خطا بنویس: چطور علت را محدود کردی، راه‌حل موقت چی بود، و چطور علت اصلی را رفع می‌کنی.',
      model:'We narrowed down the cause to a faulty setting. Restarting the service was a workaround. We updated the configuration to address the root cause.'},
    {id:'b2-deadlines',level:'B2 → C1',name:'زمان‌بندی و تغییر محدودهٔ پروژه',words:[
      ['meet a deadline','کار را تا موعد تمام کردن','We need another tester to meet the deadline.'],
      ['fall behind schedule','از برنامه عقب افتادن','The team fell behind schedule after a delay.'],
      ['scope creep','بزرگ‌شدن تدریجی محدودهٔ کار بدون برنامهٔ رسمی','Small, unplanned requests led to scope creep.']],
      quiz:[['We delivered on Friday, as promised. We ___.',['fell behind schedule','raised the bar','met the deadline'],2,'تحویل در موعد مقرر: meet a deadline.'],['Several small features were added without approval. This is ___.',['scope creep','a workaround','peer review'],0,'درخواست‌های اضافه بدون تغییر رسمی برنامه: scope creep.']],
      task:'در سه جمله توضیح بده چرا یک پروژه از برنامه عقب افتاده و پیشنهادت برای جلوگیری از تغییر بی‌برنامهٔ کار چیست.',
      model:'We fell behind schedule after several small requests caused scope creep. To meet the deadline, we can freeze the current scope. New requests can go into the next release.'},
    {id:'c1-evidence',level:'C1',name:'استدلال بر اساس شواهد',words:[
      ['substantiate a claim','برای یک ادعا مدرک آوردن','We need more data to substantiate that claim.'],
      ['draw a distinction','مرز یا تفاوت روشنی میان دو مفهوم گذاشتن','The report draws a distinction between interest and demand.'],
      ['fall short of','به مقدار یا سطح مورد انتظار نرسیدن','The available evidence falls short of proof.']],
      quiz:[['The author offers data to ___ her claim.',['set aside','substantiate','draw'],1,'با evidence می‌توان ادعا را substantiate کرد.'],['The results were below the required standard. They ___ it.',['set it apart from','drew a distinction with','fell short of'],2,'fall short of یعنی به معیار نرسیدن.']],
      task:'ادعایی دربارهٔ مشتریان بنویس و بگو چه مدرکی برای اثباتش لازم است. تفاوت علاقه و خرید واقعی را روشن کن.',
      model:'We should draw a distinction between interest and demand. To substantiate our claim, we need completed purchases. Click counts alone fall short of proof.'},
    {id:'c1-risk',level:'C1',name:'بیان ریسک و عدم قطعیت',words:[
      ['mitigate a risk','احتمال یا شدت یک خطر را کم کردن','A pilot launch can mitigate the risk of disruption.'],
      ['contingency plan','برنامهٔ جایگزین برای شرایط پیش‌بینی‌نشده','We need a contingency plan in case delivery slips.'],
      ['far from certain','به‌هیچ‌وجه قطعی نیست','A full recovery is far from certain.']],
      quiz:[['A backup lowers the impact of failure. It helps ___ the risk.',['mitigate','trigger','overstate'],0,'mitigate یعنی کاهش دادن شدت یا احتمال، نه از بین بردن قطعی.'],['The outcome remains highly uncertain. It is ___.',['out of scope','on track','far from certain'],2,'برای دوربودن از قطعیت: far from certain.']],
      task:'دربارهٔ یک تصمیم واقعی سه جمله بنویس: خطر چیست، چه بدیلی داری، و کدام نتیجه هنوز قطعی نیست.',
      model:'The supplier’s arrival date is far from certain. A small initial order could mitigate the risk. Our contingency plan is to use local stock.'},
    {id:'c1-negotiation',level:'C1',name:'مذاکره و رسیدن به توافق',words:[
      ['reach a consensus','به توافق جمعی رسیدن','The group reached a consensus after two rounds of discussion.'],
      ['make a concession','برای رسیدن به توافق از بخشی از خواسته کوتاه آمدن','We made a concession on the delivery date.'],
      ['a sticking point','مانع اصلی رسیدن به توافق','Payment terms are still a sticking point.']],
      quiz:[['Payment terms are the issue holding up the deal: they’re ___.',['a milestone','a sticking point','a workaround'],1,'sticking point همان موضوع گیر کردهٔ مذاکره است.'],['We agreed to accept less money to close the deal. We ___.',['made a concession','raised a concern','met a deadline'],0,'کوتاه‌آمدن از بخشی از خواسته: make a concession.']],
      task:'یک جمع‌بندی سه‌جمله‌ای از یک مذاکره بنویس. مانع، کوتاه‌آمدن طرفین و نتیجه را مشخص کن.',
      model:'The delivery date was a sticking point. We made a concession on timing. In return, the team reached a consensus on the full scope.'},
    {id:'c1-persuasion',level:'C1',name:'نظر دادن و متقاعد کردن',words:[
      ['a compelling case','استدلالی قانع‌کننده','The team made a compelling case for a phased launch.'],
      ['weigh up the options','گزینه‌ها را با توجه به مزایا و معایب سنجیدن','We need to weigh up the options before we commit.'],
      ['take issue with','با نکته یا ادعایی مخالفت کردن','I take issue with the assumption that growth is guaranteed.']],
      quiz:[['Before deciding, we should carefully compare the alternatives: ___ the options.',['rule out','defer to','weigh up'],2,'weigh up یعنی مزایا و معایب را ارزیابی کردن.'],['I disagree with that assumption. I ___ it.',['take issue with','take on board','set aside'],0,'take issue with مخالفت مستدل را بیان می‌کند.']],
      task:'یک پیشنهاد کاری را در سه جمله قانع‌کننده بیان کن و با یکی از فرض‌های مخالف به‌طور مشخص مخالفت کن.',
      model:'We should weigh up both launch dates. A smaller pilot makes a compelling case because it limits rework. I take issue with the assumption that a full launch saves time.'},
    {id:'c1-academic',level:'C1',name:'پیوند دادن ایده‌ها در نوشتار',words:[
      ['give rise to','باعث پدید آمدن چیزی شدن','Uneven access can give rise to distrust.'],
      ['be attributable to','قابل نسبت دادن به علت مشخص بودن','The increase is attributable to higher retention.'],
      ['in light of','با توجه به / در پرتوِ اطلاعات','We revised the estimate in light of new evidence.']],
      quiz:[['With the new results in mind, we adjusted our plan ___ the evidence.',['in light of','on behalf of','in spite'],0,'in light of نشان می‌دهد اطلاعات تازه بر تصمیم اثر گذاشته.'],['The rise can be explained by longer opening hours. It is ___ them.',['subject to','tantamount to','attributable to'],2,'attributable to پیوند با علت را نشان می‌دهد.']],
      task:'سه جمله برای یک گزارش بنویس: یک علت، یک اثر ناخواسته و یک تصمیم بر مبنای یافتهٔ جدید.',
      model:'The increase is attributable to longer opening hours. Higher traffic may give rise to longer waits. In light of that finding, we’ll adjust staffing.'},
    {id:'c2-nuance',level:'C2 · تمرین دقت معنایی',name:'ظرافت معنایی و پرهیز از اغراق',words:[
      ['a qualified endorsement','حمایت همراه با شرط یا تحفظ','Her qualified endorsement depended on a small trial.'],
      ['tantamount to','عملاً معادل یا هم‌سنگ چیزی','A ban without exceptions is tantamount to exclusion.'],
      ['overstate the case','دلایل یا پیامدها را بیش از حد قوی جلوه دادن','Calling this proof would overstate the case.']],
      quiz:[['She supports the plan only if it includes safeguards. She offered ___.',['a blanket rejection','a qualified endorsement','an unconditional guarantee'],1,'qualified در اینجا یعنی مشروط و همراه با تحفظ.'],['Calling a small change a revolution would ___.',['overstate the case','raise a sticking point','fall behind schedule'],0,'revolution بزرگی تغییر را بیش از حد نشان می‌دهد.']],
      task:'دربارهٔ یک راه‌حل جدید یک جملهٔ مشروط و یک جمله علیه اغراق بنویس.',
      model:'I offer a qualified endorsement of the plan: it needs a pilot. Calling the early results conclusive would overstate the case.'},
    {id:'c2-implications',level:'C2 · تمرین دقت معنایی',name:'کنایه، پیش‌فرض و پیام ضمنی',words:[
      ['call into question','اعتبار یا صحت چیزی را زیر سؤال بردن','New records call the original estimate into question.'],
      ['an underlying assumption','پیش‌فرضی که ظاهر استدلال بر آن بنا شده','An underlying assumption is that demand will stay constant.'],
      ['gloss over','موضوع مهم یا ناخوشایند را سطحی رد کردن','The report glosses over the cost of maintenance.']],
      quiz:[['The briefing barely mentions a serious drawback. It ___ the drawback.',['substantiate','follows through on','glosses over'],2,'gloss over یعنی سریع گذشتن و روشن‌نکردن یک نکتهٔ مهم.'],['The argument silently relies on stable demand. That is ___.',['an underlying assumption','a concession','a contingency plan'],0,'پیش‌فرض لازم نیست صریح بیان شده باشد.']],
      task:'یک تبلیغ یا استدلال کوتاه را انتخاب کن. پیش‌فرض ناگفته و چیزی را که کم‌رنگ کرده به انگلیسی توضیح بده.',
      model:'The underlying assumption is that demand will grow. The advert glosses over long-term costs. Independent data could call the return estimate into question.'},
    {id:'c2-register',level:'C2 · تمرین لحن',name:'دقت در پیشنهاد رسمی و نقد',words:[
      ['a measured response','واکنشی سنجیده و بدون افراط','Her measured response kept the meeting productive.'],
      ['defer judgment','قضاوت را تا زمان داشتن شواهد بیش‌تر عقب انداختن','The panel deferred judgment until it saw the figures.'],
      ['a sweeping generalization','تعمیم بسیار گسترده که استثناها را نادیده می‌گیرد','Saying all remote teams struggle is a sweeping generalization.']],
      quiz:[['Let’s wait for the full results before deciding. We should ___.',['make a concession','defer judgment','overstate the case'],1,'در این متن ارزیابی به زمانی پس از دیدن داده‌ها موکول می‌شود.'],['The claim treats every organisation the same. It is ___.',['a measured response','a qualified endorsement','a sweeping generalization'],2,'نادیده‌گرفتن تفاوت‌ها و استثناها: sweeping generalization.']],
      task:'یک نقد تند را به نقد رسمی و دقیق تبدیل کن؛ از تعمیم پرهیز کن و بگو چه شواهدی هنوز لازم است.',
      model:'A measured response is to flag the decline in these two teams. Saying the policy failed everywhere would be a sweeping generalization. We should defer judgment until the full figures are available.'}
  ];
  const pane = document.getElementById('english-pane');
  const get = id => pane.querySelector('#' + id);
  const el = (tag, value, cls) => {
    const n = document.createElement(tag);
    if (value !== undefined) n.textContent = value;
    if (cls) n.className = cls;
    return n;
  };
  const button = (label, action) => {
    const b = el('button', label, 'btn');
    b.type = 'button';
    b.addEventListener('click', action);
    return b;
  };
  const english = (tag, value, cls) => {
    const n = el(tag, value, cls);
    n.dir = 'ltr'; n.lang = 'en';
    return n;
  };
  const picker = get('en-picker');
  const form = get('en-form');
  const dayField = get('en-day');
  const formDate = (offset = 0) => {
    const d = new Date();
    d.setDate(d.getDate() + offset);
    return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map(n => String(n).padStart(2, '0')).join('-');
  };
  const fa = new Intl.NumberFormat('fa-IR');
  const dayFormat = new Intl.DateTimeFormat('fa-IR', {year: 'numeric', month: 'long', day: 'numeric'});
  const dateLabel = day => {
    const d = new Date(day + 'T12:00:00');
    return Number.isNaN(d.getTime()) ? day : dayFormat.format(d);
  };
  const root = '/api/daily/english';
  let entries = [];
  let activeLesson;
  let editId = null;
  let formRef = '';
  let historyLimit = 8;
  let manualPick = false;
  let requestNo = 0;
  let saving = false;
  let ready = false;
  let initialDate = formDate();
  const status = (message, error = false) => {
    const p = get('en-status');
    p.textContent = message;
    p.dataset.error = String(error);
  };

  async function fetchJson(url, method = 'GET', body) {
    const response = await fetch(url, {
      method,
      credentials: 'same-origin',
      headers: body === undefined ? {Accept:'application/json'} : {Accept:'application/json','Content-Type':'application/json'},
      ...(body === undefined ? {} : {body: JSON.stringify(body)})
    });
    let payload;
    try { payload = await response.json(); } catch (_) { payload = null; }
    if (!response.ok) {
      if (response.status === 401 || response.status === 403) throw new Error('اول دوباره وارد برنامه شو و بعد امتحان کن.');
      throw new Error(payload && typeof payload.error === 'string' ? payload.error : 'ارتباط با برنامه برقرار نشد.');
    }
    return payload;
  }

  for (const lesson of lessons) {
    const o = el('option', lesson.level + ' | ' + lesson.name);
    o.value = lesson.id;
    picker.append(o);
  }
  get('en-bank-total').textContent = 'از ' + fa.format(lessons.length) + ' درس';
  dayField.value = initialDate;

  function lessonStats() {
    const today = formDate();
    const counts = new Map();
    const refs = new Set(lessons.map(l => l.id));
    const completed = new Set();
    for (const entry of entries) {
      counts.set(entry.day, (counts.get(entry.day) || 0) + (Number(entry.amount) || 0));
      if (refs.has(entry.ref)) completed.add(entry.ref);
    }
    const amount = counts.get(today) || 0;
    let lastWeek = 0;
    for (let i = 0; i < 7; i++) lastWeek += counts.get(formDate(-i)) || 0;
    let count = 0;
    let offset = counts.has(today) ? 0 : -1;
    while (counts.has(formDate(offset))) { count++; offset--; }
    get('en-today').textContent = fa.format(amount) + ' / ' + fa.format(60);
    get('en-week').textContent = fa.format(lastWeek);
    get('en-streak').textContent = fa.format(count);
    get('en-done').textContent = fa.format(completed.size);
    get('en-progress').value = Math.min(amount, 60);
    return completed;
  }

  function recommended(completed) {
    const todaysLesson = entries.find(e => e.day === formDate() && lessons.some(l => l.id === e.ref));
    if (todaysLesson) return [lessons.find(l => l.id === todaysLesson.ref), 'درس امروز رو ثبت کردی؛ می‌تونی مرورش کنی.'];
    const next = lessons.find(l => !completed.has(l.id));
    if (next) return [next, 'پیشنهاد امروز: اولین درسِ ثبت‌نشده'];
    // After the built-in bank, rotate the least recently practised lesson to the top.
    const lastSeen = new Map();
    for (const e of entries) if (!lastSeen.has(e.ref)) lastSeen.set(e.ref, e.day);
    const review = [...lessons].sort((a,b) => (lastSeen.get(a.id) || '').localeCompare(lastSeen.get(b.id) || ''))[0];
    return [review, 'درس‌های پایه ثبت شده‌ان؛ پیشنهاد امروز برای مرور است.'];
  }

  function showLesson(lesson) {
    if (!lesson || (activeLesson && activeLesson.id === lesson.id)) return;
    activeLesson = lesson;
    picker.value = lesson.id;
    get('en-score').textContent = '';
    const words = el('div', undefined, 'en-words');
    for (const [phrase, meaning, example] of lesson.words) {
      const row = el('div', undefined, 'en-word');
      row.append(english('p', phrase, 'en-match'), el('p', meaning), english('p', example, 'en-muted'));
      words.append(row);
    }
    get('en-lesson').replaceChildren(
      el('h3', lesson.name),
      el('p', 'برنامهٔ ۶۰ دقیقه‌ای: ۱۰ دقیقه مرور، ۱۵ دقیقه واژگان، ۱۵ دقیقه تمرین، ۲۰ دقیقه جمله‌سازی و مرور بازخورد.', 'en-muted'),
      words
    );
    const boxes = lesson.quiz.map(([prompt, choices], i) => {
      const fs = el('fieldset', undefined, 'en-quiz');
      fs.append(english('legend', (i + 1) + '. ' + prompt));
      choices.forEach((choice, n) => {
        const input = el('input');
        input.type = 'radio';
        input.name = 'en-q-' + i;
        input.value = String(n);
        const label = el('label');
        label.dir = 'ltr';
        label.append(input, english('span', choice));
        fs.append(label);
      });
      const feedback = el('p', '', 'en-feedback');
      feedback.id = 'en-feedback-' + i;
      fs.append(feedback);
      return fs;
    });
    get('en-questions').replaceChildren(...boxes);
    const details = el('details');
    details.append(el('summary', 'نمونهٔ پاسخ (اول خودت امتحان کن)'), english('p', lesson.model));
    get('en-production').replaceChildren(el('p', lesson.task), el('p', 'جمله‌هات رو در «چی یاد گرفتم؟» ثبت کن و با نمونه مقایسه کن.', 'en-muted'), details);
  }

  function grade() {
    if (!activeLesson) return;
    let correct = 0;
    activeLesson.quiz.forEach(([, choices, answer, explanation], i) => {
      const input = pane.querySelector('input[name="en-q-' + i + '"]:checked');
      const p = get('en-feedback-' + i);
      if (!input) { p.textContent = 'اول یکی از گزینه‌ها رو انتخاب کن.'; return; }
      const isCorrect = Number(input.value) === answer;
      correct += Number(isCorrect);
      p.replaceChildren(el('strong', isCorrect ? 'درست: ' : 'پاسخ درست: '), english('bdi', choices[answer]), el('span', ' · ' + explanation));
    });
    get('en-score').textContent = fa.format(correct) + ' از ' + fa.format(activeLesson.quiz.length) + ' پاسخ درست';
  }

  function fillLink(ref) {
    formRef = ref || '';
    const lesson = lessons.find(l => l.id === formRef);
    get('en-linked').textContent = lesson ? 'درس مرتبط: ' + lesson.name : '';
    get('en-clear').hidden = !editId && !formRef;
  }

  function resetForm(preserveStatus = false) {
    editId = null;
    form.reset();
    initialDate = formDate();
    dayField.value = initialDate;
    get('en-form-title').textContent = 'ثبت مطالعه';
    fillLink('');
    if (!preserveStatus) status('');
  }

  function renderHistory() {
    const history = get('en-history');
    const more = get('en-more');
    more.hidden = entries.length <= historyLimit;
    if (!entries.length) {
      history.replaceChildren(el('p', ready ? 'هنوز مطالعه‌ای ثبت نشده.' : 'سوابق در حال بارگذاری…', 'en-muted en-spacing'));
      return;
    }
    const cards = entries.slice(0, historyLimit).map(entry => {
      const card = el('article', undefined, 'en-record');
      const top = el('div', undefined, 'en-flex');
      top.append(el('strong', entry.title), el('small', dateLabel(entry.day) + ' · ' + fa.format(Number(entry.amount) || 0) + ' دقیقه'));
      card.append(top);
      if (entry.notes) card.append(el('p', entry.notes));
      const actions = el('div', undefined, 'en-actions');
      actions.append(button('ویرایش', () => {
        if (saving) return;
        editId = entry.id;
        get('en-form-title').textContent = 'ویرایش مطالعه';
        dayField.value = entry.day;
        openLog();
        get('en-amount').value = entry.amount;
        get('en-topic').value = entry.title;
        get('en-notes').value = entry.notes || '';
        fillLink(entry.ref);
        status('');
        get('en-topic').focus();
      }), button('حذف', async () => {
        if (saving || !window.confirm('این ثبت مطالعه حذف بشه؟')) return;
        saving = true;
        try {
          await fetchJson(root + '/' + encodeURIComponent(entry.id), 'DELETE');
          if (editId === entry.id) resetForm(true);
          status('ثبت مطالعه حذف شد.');
          await load();
        } catch(e) { status(e.message, true); } finally { saving = false; }
      }));
      card.append(actions);
      return card;
    });
    history.replaceChildren(...cards);
  }

  async function load() {
    const request = ++requestNo;
    try {
      const payload = await fetchJson(root);
      if (request !== requestNo) return;
      if (!payload || !Array.isArray(payload.entries)) throw new Error('فهرست مطالعه بارگذاری نشد.');
      entries = payload.entries;
      ready = true;
      if (get('en-status').dataset.error === 'true') status('');
      const [todayLesson, reason] = recommended(lessonStats());
      get('en-recommendation').textContent = reason;
      if (!manualPick || !activeLesson) showLesson(todayLesson);
      renderHistory();
    } catch (e) {
      if (request === requestNo) {
        status(e.message, true);
        if (!ready) get('en-history').replaceChildren(el('p', 'سوابق بارگذاری نشد. دوباره امتحان کن.', 'en-muted en-spacing'));
      }
    }
  }

  picker.addEventListener('change', () => {
    manualPick = true;
    showLesson(lessons.find(l => l.id === picker.value));
  });
  get('en-pick-today').addEventListener('click', () => {
    manualPick = false;
    showLesson(recommended(lessonStats())[0]);
  });
  get('en-grade').addEventListener('click', grade);
  function openLog() {
    const panel=get('en-log-panel');panel.open=true;
    panel.scrollIntoView({block:'nearest'});
  }
  document.addEventListener('english:open-log',e=>{
    if(!editId && !get('en-topic').value.trim() && !get('en-amount').value && !get('en-notes').value.trim()){
      const detail=e.detail||{};
      if(detail.title)get('en-topic').value=detail.title;
      if(detail.day)dayField.value=detail.day;
    }
    openLog();get('en-amount').focus();
  });
  get('en-use').addEventListener('click', () => {
    if (saving || !activeLesson) return;
    if (editId && !window.confirm('ویرایش فعلی کنار گذاشته بشه و یک مطالعهٔ جدید بسازیم؟')) return;
    if (editId) resetForm();
    get('en-topic').value = activeLesson.name;
    fillLink(activeLesson.id);
    status('مدت واقعی تمرین و یادداشتت رو وارد کن؛ درس بعد از ذخیره ثبت می‌شه.');
    openLog();get('en-amount').focus();
  });
  get('en-clear').addEventListener('click', () => resetForm());
  get('en-reload').addEventListener('click', () => load());
  get('en-more').addEventListener('click', () => {
    historyLimit += 8;
    renderHistory();
  });
  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (saving) return;
    const title = get('en-topic').value.trim();
    if (!title) { status('موضوع مطالعه رو وارد کن.', true); return; }
    const payload = {
      day: dayField.value,
      title,
      amount: Number(get('en-amount').value),
      notes: get('en-notes').value.trim(),
      ref: formRef
    };
    const previousId = editId;
    saving = true;
    get('en-save').disabled = true;
    try {
      await fetchJson(previousId ? root + '/' + encodeURIComponent(previousId) : root, previousId ? 'PUT' : 'POST', payload);
      resetForm(true);
      status(previousId ? 'تغییرات ذخیره شد.' : 'مطالعه ثبت شد.');
      await load();
    } catch (err) { status(err.message, true); }
    finally { saving = false; get('en-save').disabled = false; }
  });
  document.addEventListener('daily:view', e => {
    if (e.detail !== 'english') return;
    if (!editId && dayField.value === initialDate) {
      initialDate = formDate();
      dayField.value = initialDate;
    }
    load();
  });
  showLesson(lessons[0]);
  renderHistory();
})();
</script>
""".replace("__ENGLISH_WEEK_PLAN__", WEEK_HTML)
