"""Private workout record log, stored with the existing SQLite backup."""
WORKOUT_METRICS_HTML = r"""
<details class="en-card private-plan-cards" id="workout-metrics" hidden style="margin:12px 0;padding:12px;border:1px solid var(--stroke2);border-radius:11px">
  <summary>ثبت وزن و رکوردهای واقعی</summary>
  <p class="hb-muted">در یک روز، ثبت دوبارهٔ یک مورد همان مقدار را به‌روز می‌کند.</p>
  <form id="workout-metrics-form" style="display:flex;flex-wrap:wrap;gap:8px;align-items:end">
    <label>نوع رکورد <select name="metric">
      <option value="weight">وزن (کیلو)</option><option value="pushups">شنا (تکرار)</option>
      <option value="pullups">بارفیکس (تکرار)</option><option value="handstand">Handstand (ثانیه)</option>
      <option value="lsit">L-sit (ثانیه)</option><option value="planche">Tuck Planche (ثانیه)</option>
    </select></label>
    <label>تاریخ <input type="date" name="day" required></label>
    <label>مقدار <input type="number" min="0.1" max="1000" step="0.1" name="value" required inputmode="decimal" style="width:7em"></label>
    <button class="btn" type="submit">ذخیرهٔ رکورد</button>
  </form>
  <p role="status" id="workout-metric-status"></p>
  <ul id="workout-metric-records"></ul>
</details>
<script>
(() => {
  const panel=document.getElementById('workout-metrics'),form=document.getElementById('workout-metrics-form');
  const status=document.getElementById('workout-metric-status'), list=document.getElementById('workout-metric-records');
  const fd=name=>form.elements.namedItem(name);
  const localDay=()=>{const d=new Date();return [d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');};
  const nf=new Intl.NumberFormat('fa-IR');
  const df=new Intl.DateTimeFormat('fa-IR',{day:'numeric',month:'long',year:'numeric'});
  async function send(data){
    const res=await fetch('/api/workout-metrics',data ? {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)} : {});
    const payload=await res.json();
    if(!res.ok || payload.ok===false)throw Error(payload.message || 'ارتباط با دفتر رکورد برقرار نشد.');
    return payload;
  }
  async function load(){
    try{
      const data=await send();
      list.replaceChildren(...data.records.map(item=>{
        const row=document.createElement('li');const option=[...fd('metric').options].find(o=>o.value===item.metric);
        row.textContent=df.format(new Date(item.day+'T12:00:00'))+' : '+(option?.textContent || item.metric)+'، '+nf.format(item.value);
        return row;
      }));
      if(!data.records.length){const li=document.createElement('li');li.textContent='هنوز رکوردی در پنل ثبت نشده.';list.append(li);}
    }catch(e){status.textContent=e.message;}
  }
  fd('metric').onchange=()=>{
    const weight=fd('metric').value==='weight';
    fd('value').step=weight?'0.1':'1';
    fd('value').min=weight?'0.1':'1';
    fd('value').max=weight?'1000':['pushups','pullups'].includes(fd('metric').value)?'10000':'3600';
  };
  form.addEventListener('submit',async e=>{
    e.preventDefault();const button=form.querySelector('button');button.disabled=true;
    try{
      await send({metric:fd('metric').value,day:fd('day').value,value:Number(fd('value').value)});
      fd('value').value='';status.textContent='رکورد ذخیره شد.';await load();
    }catch(err){status.textContent=err.message;}finally{button.disabled=false;}
  });
  document.addEventListener('daily:habit-kind',e=>{panel.hidden=e.detail!=='exercise';if(!panel.hidden){if(!fd('day').value)fd('day').value=localDay();load();}});
})();
</script>
"""
