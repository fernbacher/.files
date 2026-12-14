(() => {
  const items = [
    ['Collection','Collections','/library/collections','M3 4h7v7H3zM14 4h7v7h-7zM3 15h7v6H3zM14 15h7v6h-7z'],
    ['Market','Market','https://steamcommunity.com/market/','M3 10l2-6h14l2 6M5 10v10h14V10M3 10q3 5 6 0 3 5 6 0 3 5 6 0M9 20v-5h6v5'],
    ['Activity','Activity','https://steamcommunity.com/my/home/','M2 12h5l3-8 4 16 3-8h5'],
    ['News','News','https://store.steampowered.com/news/','M5 4h16v16H4q-2 0-2-2V8h3v10M9 8h8M9 12h8M9 16h5'],
    ['Calendar','Calendar','https://store.steampowered.com/personalcalendar/','M3 5h18v16H3zM3 10h18M8 3v4M16 3v4M8 15h2M14 15h2'],
    ['Downloads','Downloads','steam://open/downloads','M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5'],
    ['Friends','Friends','steam://open/friends','M5 8a4 4 0 1 0 8 0 4 4 0 1 0-8 0M2 20q0-6 7-6t7 6M16 5q6 3 0 6M18 14q4 1 4 6'],
    ['Settings','Settings','steam://open/settings','M3 6h6m4 0h8M3 12h12m4 0h2M3 18h3m4 0h11M9 4h4v4H9zM15 10h4v4h-4zM6 16h4v4H6z']
  ];
  function install(nav) {
    if(document.getElementById('fern-links')) return;
    const root=window.opener || window;
    const links=document.createElement('div');
    links.id='fern-links';
    for (const [id,label,target,path] of items) {
      const b=document.createElement('button');
      b.title=label;b.id='fern-'+id.toLowerCase();b.type='button';
      b.setAttribute('aria-label',label);
      const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');
      const glyph=document.createElementNS(svg.namespaceURI,'path');
      svg.setAttribute('viewBox','0 0 24 24');glyph.setAttribute('d',path);svg.append(glyph);
      const caption=document.createElement('span');caption.textContent=label;b.append(svg,caption);
      b.onclick=()=>{
        if(target.startsWith('steam:')) {location.href=target;return}
        const router=root.SteamUIStore || window.SteamUIStore;
        const browser=root.MainWindowBrowserManager || window.MainWindowBrowserManager;
        if(target.startsWith('/')) {
          if(router) router.Navigate(target);else location.href='steam://open/library/collections';
        } else if(router && browser) {
          router.Navigate('/browser');browser.ShowURL(target);
        } else location.href='steam://openurl/'+target;
      };
      links.append(b);
    }
    nav.append(links);
    const status=document.querySelector('.ip-YZhijAMZcuRoXBGiye');
    if(status){
      const update=()=>{
        const b=links.querySelector('#fern-downloads');
        b.title=status.innerText.trim()||'Downloads';
        b.classList.toggle('busy',/\d\s*%|\/s\b/.test(b.title));
      };
      update();new MutationObserver(update).observe(status,{subtree:true,characterData:true,childList:true});
    }
    const history=root.MainWindowBrowserManager?.m_history;
    if(history?.listen) {
      const off=history.listen(()=>{
        const url=history.location?.pathname||'';
        links.querySelector('#fern-collection').toggleAttribute('aria-current',url.startsWith('/library/collections'));
      });
      if(typeof off==='function')window.addEventListener('pagehide',off,{once:true});
    }
    function filter(){
      const q=document.querySelector('._12vo5L1hsNGdao6_ssuirS input')?.value.trim().toLowerCase();
      for(const tile of document.querySelectorAll('._3vHkmRShhzwd67_MtEq8-n ._1pwP4eeP1zQD7PEgmsep0W')){
        const title=tile.querySelector('img[alt]')?.alt||tile.innerText;
        tile.classList.toggle('fern-filtered',!!(q && title && !title.toLowerCase().includes(q)));
      }
    }
    document.addEventListener('input',e=>{if(e.target.matches('._12vo5L1hsNGdao6_ssuirS input'))filter()},true);
    document.addEventListener('click',e=>{if(e.target.closest('.DialogInput_ClearAction'))requestAnimationFrame(filter)},true);
  }
  const ready=()=>{
    const nav=document.querySelector('._2D64jIEK7wpUR_NlObDW76');
    if(nav){install(nav);return true}
  };
  ready();
  const observer=new MutationObserver(()=>{if(!document.getElementById('fern-links'))ready()});
  observer.observe(document,{subtree:true,childList:true});
  setTimeout(()=>observer.disconnect(),30000);
})();
