/* Lazy archive pointers, deep links and page behavior. */

if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('../sw.js', { updateViaCache: 'none' }).then(registration => {
      registration.update();
    }).catch(() => {});
  });
}


(function(){
  async function checkForFreshPage(){
    try{
      const response=await fetch(location.href,{cache:'no-store'});
      if(!response.ok)return;
      const fresh=await response.text();
      const freshDoc=new DOMParser().parseFromString(fresh,'text/html');
      const stamp=d=>d.querySelector('.updated')?.textContent?.replace(/\s+/g,' ').trim()||'';
      const currentStamp=stamp(document);
      const freshStamp=stamp(freshDoc);
      if(currentStamp && freshStamp && currentStamp!==freshStamp && !document.getElementById('page-update-notice')){
        const notice=document.createElement('p');
        notice.id='page-update-notice';notice.className='page-update-notice';
        notice.innerHTML='This page has been updated. <a href="'+location.href+'">Reload to see the latest version</a>.';
        document.querySelector('main').prepend(notice);
      }
    }catch(e){}
  }
  document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')checkForFreshPage()});
  window.addEventListener('pageshow',checkForFreshPage);
})();

(function(){
 var cache={};
 function loadIndex(file){if(!cache[file])cache[file]=fetch(file).then(function(r){if(!r.ok)throw new Error('Archive index unavailable');return r.json();});return cache[file];}
 function makePointer(item){var article=document.createElement('article');article.id=item.id;article.className='archive-pointer';var body=document.createElement('div');body.className='entry-body';var p=document.createElement('p'),a=document.createElement('a');a.href=item.href;a.innerHTML=item.title_html;p.appendChild(a);body.appendChild(p);article.appendChild(body);return article;}
 function populate(details){if(details.dataset.loaded==='true')return Promise.resolve();if(details._loading)return details._loading;details._loading=loadIndex(details.dataset.archiveIndex).then(function(data){var items=data[details.dataset.archiveDay]||[],fragment=document.createDocumentFragment();items.forEach(function(item){fragment.appendChild(makePointer(item));});details.appendChild(fragment);details.dataset.loaded='true';var summary=details.querySelector(':scope > summary');if(summary)summary.textContent=items.length+' entr'+(items.length===1?'y':'ies');}).catch(function(){details.dataset.loadError='true';});return details._loading;}
 document.querySelectorAll('h2.day-heading[data-archive-day]').forEach(function(heading){var details=document.createElement('details');details.className='archive-day archive-pointers';details.dataset.archiveDay=heading.dataset.archiveDay;details.dataset.archiveIndex=heading.dataset.archiveIndex;var summary=document.createElement('summary');summary.textContent=heading.dataset.archiveCount+' entries';details.appendChild(summary);var after=heading.nextElementSibling;if(after&&after.classList.contains('day-summary'))after.after(details);else heading.after(details);details.addEventListener('toggle',function(){if(details.open)populate(details);});});
 window.__loadChronologyArchivePointer=function(id){return Promise.all(['critical-infrastructure-archive-index-2026-10.json','critical-infrastructure-archive-index-2026-11.json','critical-infrastructure-archive-index-2026-12.json'].map(loadIndex)).then(function(data){for(var i=0;i<data.length;i++){var found=null;Object.keys(data[i]).some(function(day){var item=(data[i][day]||[]).find(function(x){return x.id===id;});if(item)found=item;return !!found;});if(found)return found;}return null;});};
 var movedNov25Ids=["2026-11-26-kyiv-ballistic-attack-desniansky","2026-11-25-bylbasivka-post-office-strike","2026-11-26-zaporizhia-region-attacks","2026-11-25-mykolaiv-energy-outage","2026-11-25-kharkiv-slobidsky-strikes","2026-11-25-zlatopil-strike","2026-11-25-odesa-city-attack","2026-11-25-maslii-road-drone-attack","2026-11-25-dtek-thermal-power-plant-attack","2026-11-25-kherson-region-25-26-roundup","2026-11-25-dnipropetrovsk-power-schedule","2026-11-25-dnipropetrovsk-three-district-drone-attacks","2026-11-25-sloviansk-airstrike-one-killed","2026-11-25-zhytomyr-malyn-attacks","2026-11-25-kharkiv-bus-drone-attack","2026-11-25-kyivvodokanal-water-conservation","2026-11-25-sloviansk-early-fab500","2026-11-25-zaporizhia-npp-external-power-loss","2026-11-25-naftogaz-poltava-gas-facility","2026-11-25-sloviansk-overnight-drone","2026-11-25-bila-tserkva-district-drone-attack","2026-11-25-kharkiv-dovzhyk-two-killed","2026-11-25-sumy-drone-attacks","2026-11-25-kyiv-metro-bridges"];
 function openParents(node){var parent=node.parentElement;while(parent){if(parent.tagName==='DETAILS')parent.open=true;parent=parent.parentElement;}node.scrollIntoView({block:'start'});}
 function revealHashTarget(){if(!location.hash)return;var id;try{id=decodeURIComponent(location.hash.slice(1));}catch(e){id=location.hash.slice(1);}var target=document.getElementById(id);if(target){openParents(target);return;}if(movedNov25Ids.indexOf(id)!==-1){location.replace('critical-infrastructure-archive-2026-11.html#'+encodeURIComponent(id));return;}window.__loadChronologyArchivePointer(id).then(function(item){if(!item)return;var heading=document.querySelector('h2.day-heading[data-archive-day="'+item.day+'"]');if(!heading)return;var details=heading.nextElementSibling;while(details&&!(details.matches&&details.matches('details.archive-pointers')))details=details.nextElementSibling;if(!details)return;details.open=true;populate(details).then(function(){var node=document.getElementById(id);if(node)openParents(node);});}).catch(function(){});}
 window.addEventListener('hashchange',revealHashTarget);if(location.hash)requestAnimationFrame(revealHashTarget);
})();

(function(){
  function sizeLandscapeImage(img){
    if(img.naturalWidth > img.naturalHeight) img.classList.add('landscape-evidence');
  }
  document.querySelectorAll('#chronology .entry-body img').forEach(function(img){
    if(img.complete) sizeLandscapeImage(img);
    else img.addEventListener('load',function(){sizeLandscapeImage(img)},{once:true});
  });
})();


(function(){
  document.querySelectorAll('[data-dashboard-ref]').forEach(function(note){
    var measure=note.getAttribute('data-dashboard-ref');
    var value=document.querySelector('[data-measure="'+measure+'"] .dashboard-value');
    if(!value) return;
    var text=value.textContent.trim();
    if(measure==='civilian-deaths') text=text.replace(/^≈\s*/, 'approximately ');
    note.textContent=text;
  });
})();

(function(){
 var nav=document.querySelector('.day-jump');
 if(!nav)return;
 var parts=new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Kyiv',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date());
 var p={};parts.forEach(function(x){p[x.type]=x.value;});
 var monthIndex={jan:0,january:0,feb:1,february:1,mar:2,march:2,apr:3,april:3,may:4,jun:5,june:5,jul:6,july:6,aug:7,august:7,sep:8,sept:8,september:8,oct:9,october:9,nov:10,november:10,dec:11,december:11};
 var monthNames=['January','February','March','April','May','June','July','August','September','October','November','December'];
 var monthSlugs=['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'];
 var monthLabel=nav.querySelector('.month-label');
 if(monthLabel){
  var stripMonths=[];
  Array.from(nav.querySelectorAll('a[data-date]')).forEach(function(link){
   var dateMatch=(link.getAttribute('data-date')||'').match(/^\d{4}-(\d{2})-\d{2}$/);
   if(!dateMatch)return;
   var month=Number(dateMatch[1])-1;
   if(month<0||month>11)return;
   var label=monthNames[month].slice(0,3);
   if(stripMonths.indexOf(label)===-1)stripMonths.push(label);
  });
  if(stripMonths.length)monthLabel.textContent=stripMonths.join(' / ');
 }
 var currentYear=Number(p.year),currentMonth=Number(p.month)-1,currentDay=Number(p.day);
 var today=Date.UTC(currentYear,currentMonth,currentDay);
 Array.from(nav.querySelectorAll('a, .day-jump-inactive')).forEach(function(item){
  var rawDate=item.getAttribute('data-date')||'';
  var dateParts=rawDate.match(/^(\d{4})-(\d{2})-(\d{2})$/);
  var href=item.getAttribute('href')||'';
  var label=item.getAttribute('aria-label')||'';
  var m=href.match(/^#day-([a-z]+)-(\d+)$/i)||label.match(/^([A-Za-z]+)\s+(\d+)/);
  var year,month,day;
  if(dateParts){
   year=Number(dateParts[1]);month=Number(dateParts[2])-1;day=Number(dateParts[3]);
  }else{
   if(!m)return;
   month=monthIndex[m[1].toLowerCase()];
   day=Number(m[2]);
   if(month===undefined||!day)return;
   year=month>currentMonth?currentYear-1:currentYear;
  }
  if(month<0||month>11||!day)return;
  var itemDate=Date.UTC(year,month,day);
  var dateISO=String(year).padStart(4,'0')+'-'+String(month+1).padStart(2,'0')+'-'+String(day).padStart(2,'0');
  if(itemDate>today){
   if(!item.classList.contains('day-jump-inactive')){
    var span=document.createElement('span');span.className='day-jump-inactive';span.setAttribute('aria-disabled','true');span.setAttribute('aria-label',monthNames[month]+' '+day+', future date');span.setAttribute('data-date',dateISO);span.textContent=day;item.replaceWith(span);
   }
  }else if(item.classList.contains('day-jump-inactive')){
   var a=document.createElement('a');a.href='#day-'+monthSlugs[month]+'-'+day;a.textContent=day;a.setAttribute('data-date',dateISO);item.replaceWith(a);item=a;
  }
  if(item.tagName==='A'){
   if(itemDate===today)item.setAttribute('aria-current','location');else item.removeAttribute('aria-current');
  }
 });
 nav.querySelectorAll('a').forEach(function(link){link.addEventListener('click',function(){var target=document.getElementById(link.getAttribute('href').slice(1));if(!target)return;var group=target.matches('h2.day-heading')?target.nextElementSibling:target.closest('details.chronology-day');while(group&&!group.matches('details.chronology-day')&&!group.matches('h2.day-heading'))group=group.nextElementSibling;if(group&&group.matches('details.chronology-day'))group.open=true;target.scrollIntoView({behavior:'smooth',block:'start'});});});
})();

document.querySelectorAll(".chronology-day").forEach(function(day){var summary=day.querySelector(":scope > summary");if(!summary)return;var count=day.querySelectorAll(":scope > article").length;summary.textContent=count+" entr"+(count===1?"y":"ies");});

(function(){const links=Array.from(document.querySelectorAll('.day-jump a[href^="#day-"]'));const headings=links.map(a=>document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);if(!('IntersectionObserver'in window)||!headings.length)return;const visible=new Set();function update(){const candidates=headings.filter(x=>visible.has(x));if(!candidates.length)return;candidates.sort((a,b)=>Math.abs(a.getBoundingClientRect().top-120)-Math.abs(b.getBoundingClientRect().top-120));links.forEach(a=>a.removeAttribute('aria-current'));const active=links.find(a=>a.getAttribute('href')==='#'+candidates[0].id);if(active)active.setAttribute('aria-current','location');}const observer=new IntersectionObserver(entries=>{entries.forEach(e=>e.isIntersecting?visible.add(e.target):visible.delete(e.target));update();},{rootMargin:'-12% 0px -72% 0px',threshold:0});headings.forEach(x=>observer.observe(x));})();

(function(){
  var button=document.querySelector('.fun-fact-image-toggle');
  var image=button&&button.querySelector('img');
  var caption=document.getElementById('fun-fact-caption');
  var hint=document.getElementById('fun-fact-toggle-hint');
  if(!button||!image||!caption||!hint)return;
  var map={
    src:'../evidence/drainage.png',
    alt:'Map of Rusaniv and Peremoha showing the bridge over the Trubizh River',
    caption:'The bridge over the Trubizh River between Rusaniv and Peremoha was blown up in the first days of March 2022 to prevent Russian troops from advancing on Kyiv.',
    hint:'Click the map to reveal the photograph of the Trubizh River.',
    next:'Show photograph of the Trubizh River'
  };
  var photo={
    src:'../evidence/drainage_trubizh.jpg',
    alt:'Photograph of the Trubizh River taken from the new bridge on October 18, 2026',
    caption:'Photograph by <a href="https://abdymok.github.io/">ukraine<span style="color:#a51f35">@</span>war</a>, October 18, 2026, taken while standing on the new bridge over the river.',
    hint:'Click the photograph to return to the map.',
    next:'Show map of Rusaniv and Peremoha'
  };
  var showingMap=true;
  button.addEventListener('click',function(){
    var next=showingMap?photo:map;
    image.src=next.src;
    image.alt=next.alt;
    caption.innerHTML=next.caption;
    hint.textContent=next.hint;
    button.setAttribute('aria-label',next.next);
    button.setAttribute('aria-pressed',String(!showingMap));
    showingMap=!showingMap;
  });
})();


(function(){
  var key='ukraine-at-war-theme';
  var root=document.documentElement;
  var body=document.body;
  var buttons=document.querySelectorAll('[data-theme-choice]');
  var media=window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  var choice='auto';
  try{
    var saved=localStorage.getItem(key);
    if(saved==='white'||saved==='black')choice=saved;
  }catch(e){}
  function apply(){
    var dark=choice==='black'||(choice==='auto'&&media&&media.matches);
    root.classList.toggle('chrono-dark',!!dark);
    body.classList.toggle('chrono-dark',!!dark);
    buttons.forEach(function(button){
      button.setAttribute('aria-pressed',String(button.getAttribute('data-theme-choice')===choice));
    });
    document.querySelectorAll('meta[name="theme-color"]').forEach(function(meta){
      meta.setAttribute('content',dark?'#111111':'#ffffff');
      meta.removeAttribute('media');
    });
  }
  buttons.forEach(function(button){
    button.addEventListener('click',function(){
      choice=button.getAttribute('data-theme-choice');
      try{
        if(choice==='auto')localStorage.removeItem(key);
        else localStorage.setItem(key,choice);
      }catch(e){}
      apply();
    });
  });
  if(media&&media.addEventListener)media.addEventListener('change',function(){if(choice==='auto')apply();});
  apply();
})();


(function(){
  var list=document.querySelector('#chronology');
  var controls=Array.from(document.querySelectorAll('[data-scope-filter]'));
  if(!list||!controls.length)return;
  var entries=Array.from(list.querySelectorAll('.chronology-entry'));
  entries.forEach(function(entry){
    var location=entry.querySelector('.meta-location');
    var value=location?location.textContent.trim():'';
    var isKyiv=value==='Kyiv'||/, Kyiv$/.test(value);
    entry.setAttribute('data-geo-scope',entry.hasAttribute('data-national-scope')?'national':(isKyiv?'kyiv':'regions'));
    entry.setAttribute('data-context-scope',String(!!entry.querySelector('.meta-context')));
  });
  function apply(scope){
    entries.forEach(function(entry){
      var geo=entry.getAttribute('data-geo-scope');
      var isContext=entry.getAttribute('data-context-scope')==='true';
      var visible=scope==='all'||
        (scope==='context'&&isContext)||
        (scope==='national'&&geo==='national')||
        (scope==='kyiv'&&geo==='kyiv')||
        (scope==='regions'&&geo==='regions');
      entry.hidden=!visible;
    });
    var headings=Array.from(list.querySelectorAll('.day-heading'));
    headings.forEach(function(heading){
      var node=heading.nextElementSibling,hasEntry=false,hasArchive=false;
      while(node&&!node.classList.contains('day-heading')){
        if(node.classList.contains('chronology-entry')&&!node.hidden)hasEntry=true;
        if(node.classList.contains('day-summary')||node.classList.contains('archive-pointer')||(node.matches&&node.matches('details.archive-pointers')))hasArchive=true;
        node=node.nextElementSibling;
      }
      var keepHeading=hasEntry||hasArchive;
      heading.hidden=!keepHeading;
      var link=Array.from(document.querySelectorAll('.day-jump a')).find(function(item){return (item.getAttribute('href')||'').split('#').pop()===heading.id;});
      if(link)link.hidden=!keepHeading;
    });
    controls.forEach(function(button){button.setAttribute('aria-pressed',String(button.getAttribute('data-scope-filter')===scope));});
  }
  controls.forEach(function(button){button.addEventListener('click',function(){apply(button.getAttribute('data-scope-filter'));});});
  apply('all');
})();

