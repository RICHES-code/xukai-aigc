(function(){
  var CASES = window.CASES || [];
  var CATS = ["全部","游戏买量","汽车 · 品牌","二手车 · 车况","电商 · 带货","剧情 · 短片"];

  var filterBox = document.getElementById('filters');
  var grid = document.getElementById('grid');
  var marquee = document.getElementById('marquee');

  function mmss(s){
    s = Math.round(s||0);
    return Math.floor(s/60) + ":" + ("0" + (s%60)).slice(-2);
  }

  /* ---------- 筛选条 ---------- */
  var counts = {};
  CASES.forEach(function(c){ counts[c.cat] = (counts[c.cat]||0) + 1; });
  CATS.forEach(function(cat, i){
    var n = cat === "全部" ? CASES.length : (counts[cat]||0);
    if (!n) return;
    var b = document.createElement('button');
    b.className = 'filter' + (i === 0 ? ' active' : '');
    b.type = 'button';
    b.dataset.cat = cat;
    b.innerHTML = cat + '<i>' + n + '</i>';
    b.addEventListener('click', function(){
      Array.prototype.forEach.call(filterBox.children, function(x){ x.classList.remove('active'); });
      b.classList.add('active');
      applyFilter(cat);
    });
    filterBox.appendChild(b);
  });

  function applyFilter(cat){
    Array.prototype.forEach.call(grid.children, function(card){
      card.hidden = !(cat === "全部" || card.dataset.cat === cat);
    });
  }

  /* ---------- 案例卡 ---------- */
  CASES.forEach(function(c, i){
    var card = document.createElement('article');
    card.className = 'card';
    card.dataset.cat = c.cat;
    card.dataset.i = i;
    card.setAttribute('role','button');
    card.setAttribute('tabindex','0');
    card.innerHTML =
      '<div class="thumb">' +
        '<img src="' + c.cover + '" alt="' + c.title + '"' + (i < 3 ? '' : ' loading="lazy"') + ' decoding="async">' +
        (c.portrait ? '<span class="badge v">竖版</span>' : '') +
        '<span class="time">' + mmss(c.dur) + '</span>' +
        '<span class="play"></span>' +
      '</div>' +
      '<span class="cat">' + c.cat + '</span>' +
      '<h3>' + c.title + '</h3>' +
      '<p>' + c.desc + '</p>';
    card.addEventListener('click', function(){ open(i); });
    card.addEventListener('keydown', function(e){
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(i); }
    });
    grid.appendChild(card);
  });

  /* ---------- 代表案例 ---------- */
  (function(){
    var feat = document.getElementById('feature');
    if (!feat || !CASES.length) return;
    var idx = CASES.findIndex(function(c){ return c.id === 'story05'; });
    if (idx < 0) idx = 0;
    var c = CASES[idx];
    feat.dataset.i = idx;
    feat.querySelector('.feature-thumb').insertAdjacentHTML('afterbegin',
      '<img src="' + c.cover + '" alt="' + c.title + '">');
    document.getElementById('featureTitle').textContent = c.title;
    feat.addEventListener('click', function(){ open(idx); });
    feat.addEventListener('keydown', function(e){
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(idx); }
    });
  })();

  /* ---------- 首屏走马廊 ---------- */
  (function(){
    var pick = CASES.slice(0, 12);
    var html = pick.concat(pick).map(function(c){
      return '<div class="mq"><img src="' + c.cover + '" alt="" loading="lazy" decoding="async"></div>';
    }).join('');
    marquee.innerHTML = html;
  })();

  /* ---------- 弹层播放 ---------- */
  var modal = document.getElementById('modal');
  var box = document.getElementById('box');
  var player = document.getElementById('player');
  var boxTitle = document.getElementById('boxTitle');

  function open(i){
    var c = CASES[i];
    if (!c) return;
    box.classList.toggle('portrait', !!c.portrait);
    boxTitle.textContent = c.title;
    player.src = c.file;
    player.poster = c.cover;
    modal.classList.add('open');
    modal.setAttribute('aria-hidden','false');
    document.documentElement.style.overflow = 'hidden';
    var p = player.play();
    if (p && p.catch) p.catch(function(){});
  }
  function close(){
    modal.classList.remove('open');
    modal.setAttribute('aria-hidden','true');
    document.documentElement.style.overflow = '';
    player.pause();
    player.removeAttribute('src');
    player.load();
  }
  modal.addEventListener('click', function(e){
    if (e.target.hasAttribute('data-close')) close();
  });
  document.addEventListener('keydown', function(e){
    if (e.key === 'Escape' && modal.classList.contains('open')) close();
  });

  /* ---------- 导航 ---------- */
  var nav = document.getElementById('nav');
  var links = nav.querySelector('.links');
  var menuBtn = nav.querySelector('.menu-btn');
  var navLinks = Array.prototype.slice.call(links.querySelectorAll('a'));

  menuBtn.addEventListener('click', function(){
    var openState = links.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', openState ? 'true' : 'false');
  });

  function jumpTo(y){
    var html = document.documentElement, prev = html.style.scrollBehavior;
    html.style.scrollBehavior = 'auto';
    window.scrollTo(0, y);
    if (y === 0) { html.scrollTop = 0; if (document.body) document.body.scrollTop = 0; }
    html.style.scrollBehavior = prev;
  }
  if ('scrollRestoration' in history) { try { history.scrollRestoration = 'manual'; } catch(e){} }
  window.addEventListener('load', function(){
    jumpTo(0);
    if (location.hash) { try { history.replaceState(null,'',location.pathname+location.search); } catch(e){} }
  });

  document.addEventListener('click', function(e){
    var a = e.target.closest ? e.target.closest('a[href^="#"]') : null;
    if (!a) return;
    var id = a.getAttribute('href');
    if (id === '#' || id === '#home') { e.preventDefault(); jumpTo(0); closeMenu(); return; }
    var el = document.querySelector(id);
    if (!el) return;
    e.preventDefault();
    var off = Math.max(24, nav.offsetHeight - 8);
    jumpTo(el.getBoundingClientRect().top + window.pageYOffset - off);
    closeMenu();
    try { history.replaceState(null,'',location.pathname+location.search); } catch(err){}
  });
  function closeMenu(){ links.classList.remove('open'); menuBtn.setAttribute('aria-expanded','false'); }

  window.addEventListener('scroll', function(){
    nav.classList.toggle('scrolled', window.pageYOffset > 24);
    var y = window.pageYOffset + nav.offsetHeight + 80;
    var current = navLinks[0];
    navLinks.forEach(function(a){
      var el = document.querySelector(a.getAttribute('href'));
      if (el && el.offsetTop <= y) current = a;
    });
    navLinks.forEach(function(a){ a.classList.toggle('active', a === current); });
  }, { passive: true });
})();
