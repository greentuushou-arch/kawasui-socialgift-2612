// うなぎ屋かわすい ソーシャルギフト特集
(function () {
  'use strict';

  var ITEM_BASE = 'https://item.rakuten.co.jp/kawasui/';
  var GIFT_QUERY = '/?gift=social';

  // 楽天ソーシャルギフト デビューキャンペーン。期間が変わったら自動で切り替え、終わったら帯ごと隠す
  var PERIODS = [
    { end: new Date('2027-01-06T09:59:00+09:00'), label: '2027年1月6日（水）9:59まで' },
    { end: new Date('2027-02-01T09:59:00+09:00'), label: '2027年2月1日（月）9:59まで' }
  ];
  var AFTER_CTA = { href: '#items', text: '予算からうなぎを選ぶ' };

/*ITEMS*/
  var CHATS = [
    { to: 'お母さん', say: '今年は帰れなくてごめんね<br>お正月にみんなで食べて', img: '10000130', reply: 'ありがとう！楽しみにしてるね' },
    { to: '佐藤部長', say: '今年もお世話になりました<br>ささやかですが', img: '10000113', reply: 'うなぎ大好きなんだ、ありがとう' },
    { to: 'ゆうた', say: '誕生日おめでとう！<br>好きだったよね', img: '10002524', reply: 'うなぎ！最高！' }
  ];

  var TIMING = { typing: 900, gift: 900, reply: 1100, hold: 2800 };
  var DAY_MS = 86400000;
  var HOUR_MS = 3600000;
  var MINUTE_MS = 60000;
  var SECOND_MS = 1000;

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');

  function el(tag, cls, html) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (html) node.innerHTML = html;
    return node;
  }

  function yen(n) { return n.toLocaleString('ja-JP'); }

  function card(item) {
    var a = el('a', 'card reveal');
    a.href = ITEM_BASE + item.id + GIFT_QUERY;
    a.innerHTML =
      '<div class="card__img"><img src="images/items/' + item.id + '.jpg" alt="' + item.name + '" width="600" height="600" loading="lazy"></div>' +
      '<p class="card__who">' + item.who + '</p>' +
      '<p class="card__name">' + item.name + '</p>' +
      '<p class="card__price"><b class="en">' + yen(item.price) + '</b>円' + (item.from ? '〜' : '') + '</p>';
    return a;
  }

  function renderItems() {
    Object.keys(ITEMS).forEach(function (key) {
      var grid = document.querySelector('[data-tier="' + key + '"]');
      if (!grid) return;
      var items = ITEMS[key] || [];
      if (!items.length) { grid.closest('.tier').hidden = true; return; }
      items.forEach(function (item) { grid.appendChild(card(item)); });
    });
  }

  function giftBubble(c) {
    return el('div', 'msg-gift',
      '<img src="images/items/' + c.img + '.jpg" alt="">' +
      '<p>ギフトが届きました</p><span>ギフトを受け取る</span>');
  }

  function startChat() {
    var chat = document.getElementById('chat');
    var name = document.getElementById('chatName');
    if (!chat) return;
    var index = 0;

    if (reduceMotion) {
      chat.appendChild(el('div', 'msg msg-me', CHATS[0].say));
      chat.appendChild(giftBubble(CHATS[0]));
      chat.appendChild(el('div', 'msg msg-you', CHATS[0].reply));
      return;
    }

    function play() {
      var c = CHATS[index];
      index = (index + 1) % CHATS.length;
      chat.innerHTML = '';
      name.textContent = c.to;
      var typing = el('div', 'typing', '<i></i><i></i><i></i>');
      chat.appendChild(typing);
      setTimeout(function () {
        chat.removeChild(typing);
        chat.appendChild(el('div', 'msg msg-me', c.say));
      }, TIMING.typing);
      setTimeout(function () { chat.appendChild(giftBubble(c)); }, TIMING.typing + TIMING.gift);
      setTimeout(function () { chat.appendChild(el('div', 'msg msg-you', c.reply)); },
        TIMING.typing + TIMING.gift + TIMING.reply);
      setTimeout(play, TIMING.typing + TIMING.gift + TIMING.reply + TIMING.hold);
    }
    play();
  }

  function pad(n) { return (n < 10 ? '0' : '') + n; }

  function countdownHtml(remain) {
    var days = Math.floor(remain / DAY_MS);
    var hours = Math.floor((remain % DAY_MS) / HOUR_MS);
    var minutes = Math.floor((remain % HOUR_MS) / MINUTE_MS);
    var seconds = Math.floor((remain % MINUTE_MS) / SECOND_MS);
    return '<span class="cd-label">終了まで</span>' +
      (days > 0 ? '<b>' + days + '</b>日' : '') +
      '<b>' + pad(hours) + '</b>時間<b>' + pad(minutes) + '</b>分<b>' + pad(seconds) + '</b>秒';
  }

  function currentPeriod(now) {
    for (var i = 0; i < PERIODS.length; i++) {
      if (now < PERIODS[i].end) return PERIODS[i];
    }
    return null;
  }

  // キャンペーンが終わったら 500ポイント関連を隠し、追従ボタンを商品一覧へ
  function endCampaign() {
    document.querySelectorAll('[data-campaign]').forEach(function (n) {
      if (n.id === 'floatCta') {
        n.href = AFTER_CTA.href;
        n.textContent = AFTER_CTA.text;
        n.removeAttribute('target');
        return;
      }
      n.hidden = true;
    });
  }

  function startCountdown() {
    var nodes = document.querySelectorAll('[data-cd]');
    var labels = document.querySelectorAll('[data-period]');
    var timer;
    function tick() {
      var now = new Date();
      var period = currentPeriod(now);
      if (!period) {
        clearInterval(timer);
        endCampaign();
        return;
      }
      labels.forEach(function (n) { n.textContent = period.label; });
      var html = countdownHtml(period.end - now);
      nodes.forEach(function (n) { n.innerHTML = html; });
    }
    tick();
    timer = setInterval(tick, SECOND_MS);
  }

  function startReveal() {
    var nodes = document.querySelectorAll('.reveal');
    if (!('IntersectionObserver' in window)) {
      nodes.forEach(function (n) { n.classList.add('in'); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('in');
        io.unobserve(e.target);
      });
    }, { threshold: 0.12 });
    nodes.forEach(function (n) { io.observe(n); });
  }

  function startFloatCta() {
    var cta = document.getElementById('floatCta');
    var fv = document.querySelector('.fv');
    var foot = document.querySelector('.foot');
    function update() {
      var pastFv = window.scrollY > fv.offsetTop + fv.offsetHeight * 0.5;
      var atFoot = foot.getBoundingClientRect().top < window.innerHeight;
      cta.classList.toggle('show', pastFv && !atFoot);
    }
    window.addEventListener('scroll', update, { passive: true });
    update();
  }

  // 楽天の計測タグは楽天GOLD上でだけ読み込む(確認用ページで余計な通信をしない)
  function loadRat() {
    if (!/\.rakuten\.ne\.jp$/.test(location.hostname)) return;
    var tags = { ratAccountId: '1', ratServiceId: '5', ratSiteSection: 'gold', ratAdobeSiteSection: 'shop', ratPageType: 'gold' };
    Object.keys(tags).forEach(function (id) {
      var t = document.createElement('script');
      t.type = 'text/template'; t.setAttribute('name', 'rat'); t.id = id; t.setAttribute('value', tags[id]);
      document.body.appendChild(t);
    });
    ['https://r.r10s.jp/com/rat/js/rat-cdn.js', 'https://r.r10s.jp/com/js/d/pa/pa3.min.js'].forEach(function (src) {
      var s = document.createElement('script');
      s.src = src; s.async = true;
      document.body.appendChild(s);
    });
  }

  renderItems();
  startChat();
  startCountdown();
  startReveal();
  startFloatCta();
  loadRat();
})();
