(() => {
  if(window.bSupportsGamepadUI || !['store.steampowered.com','steamcommunity.com','help.steampowered.com'].includes(location.hostname))return;
  function decorate(){
    document.documentElement.classList.add('fern-web');
    const tabs=document.querySelector('.community_home_tabs .apphub_sectionTabs');
    if(tabs&&!tabs.querySelector('a[href*="/market/"]')){
      const link=document.createElement('a');
      link.href='https://steamcommunity.com/market/';link.className='apphub_sectionTab';link.textContent='Market';tabs.append(link);
    }
    if(!location.pathname.startsWith('/app/'))return;
    for(const row of document.querySelectorAll('.user_reviews_summary_row[data-tooltip-html]')){
      const score=row.dataset.tooltipHtml.match(/(?:^|\s)(100|\d{1,2})\s*%/);
      if(!score||row.querySelector('meter'))continue;
      const bar=document.createElement('meter');
      bar.max=100;bar.value=Number(score[1]);bar.title=score[1]+'%';bar.setAttribute('aria-label','Positive reviews');
      row.append(bar);
    }
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',decorate,{once:true});else decorate();
})();
