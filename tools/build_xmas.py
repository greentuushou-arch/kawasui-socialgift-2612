"""index.html からクリスマス版 xmas.html を作る。本文を直したら再実行する。"""
import random, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
t = (ROOT / 'index.html').read_text(encoding='utf-8')


def rep(a, b, count=1):
    global t
    assert a in t, a[:50]
    t = t.replace(a, b, count)


random.seed(25)
snow = ''.join(
    f'<i style="left:{random.randint(2, 97)}%;animation-delay:{round(i * 0.37, 2)}s;'
    f'animation-duration:{random.choice([9, 11, 13])}s;--dx:{random.choice([-24, -12, 10, 22])}px"></i>'
    for i in range(30))

rep('<title>その「ありがとう」にうなぎを添えて｜', '<title>クリスマスにうなぎ♪ 当日でも贈れるソーシャルギフト｜')
rep('<meta name="description" content="住所を聞かなくても、LINEやメールで贈れる楽天ソーシャルギフト。お年賀や帰省のかわりに、誕生日やお世話になった方へ。',
    '<meta name="description" content="クリスマス当日でも、LINEやメールで贈れる楽天ソーシャルギフト。住所を聞かずに、家族や大切な人へ国産うなぎを。')
rep('<link rel="stylesheet" href="style.css?v=', '<link rel="stylesheet" href="xmas.css?v=20261221x">\n<link rel="stylesheet" href="style.css?v=')
# xmas.css は style.css の後で効かせたいので順番を入れ替える
t = re.sub(r'(<link rel="stylesheet" href="xmas.css\?v=\w+">)\n(<link rel="stylesheet" href="style.css\?v=\w+">)', r'\2\n\1', t)
rep('<body>', '<body class="xmas">')
rep('<p class="rail__t">LINEで贈る<em>ソーシャルギフト</em></p>', '<p class="rail__t">クリスマスに贈る<em>ソーシャルギフト</em></p>')

fv_s = t.index('  <header class="fv">'); fv_e = t.index('  </header>') + len('  </header>')
t = t[:fv_s] + '''  <header class="fv">
    <div class="snow" aria-hidden="true">''' + snow + '''</div>
    <p class="fv__status" id="xmasStatus">LINEやメールで贈れるソーシャルギフト</p>
    <p class="fv__bubble">クリスマス当日でも贈れる</p>
    <h1 class="fv__h">クリスマスに<span class="nw">うなぎ♪</span></h1>
    <p class="fv__sub">住所を聞かずに、LINEやメールで贈れます</p>
    <div class="fv__don"><img src="images/fv-don.png" width="700" height="520" alt="国産うなぎのうな丼"></div>
  </header>''' + t[fv_e:]

rep('<p class="fv__lead"><span class="nw">住所を聞かなくても、</span><span class="nw">LINEやメールで贈れます</span></p>',
    '<p class="fv__lead"><span class="nw">12月25日の夜でも、</span><span class="nw">メッセージに添えて贈れます</span></p>')
rep('<p class="pre">住所、聞きにくくないですか？</p>\n    <h2>お礼をしたいのに<br>住所がわからない</h2>',
    '<p class="pre">クリスマス当日でも間に合います</p>\n    <h2>届くのはあとから<br>贈るのは今日</h2>')
rep('<li class="reveal">今年もお世話になりました</li>\n      <li class="reveal">お誕生日おめでとう！</li>\n      <li class="reveal">今年は帰れなくてごめんね</li>',
    '<li class="reveal">メリークリスマス！</li>\n      <li class="reveal">今年もありがとう</li>\n      <li class="reveal">ごちそうにどうぞ</li>')
rep('ソーシャルギフトなら、届け先は受け取る方がご自身で入力します。リンクを送るだけで、うなぎがお家に届きます。',
    'ソーシャルギフトは、リンクを送った日が「贈った日」。届け先は受け取る方が入力し、そのあとに発送します。お届けはあとからでも、気持ちはクリスマス当日に届きます。')
rep('<h2>「ありがとう」を<br>うなぎにのせて</h2>', '<h2>メリークリスマスを<br>うなぎにのせて</h2>')
rep('<li>受け取り期限までに', '<li>クリスマス当日のお届けではありません。受け取る方が住所を入力したあと、商品ごとの発送日に出荷します。</li>\n      <li>受け取り期限までに')

chats = '''<script>
window.SG_CHATS = [
  { to: 'お母さん', say: 'メリークリスマス！<br>年末にみんなで食べてね', img: '10000130', reply: 'うなぎ！お父さんも喜ぶわ' },
  { to: 'みさき', say: 'メリークリスマス<br>今年はうなぎにしてみた', img: '10002524', reply: 'まさかのうなぎ！うれしい' },
  { to: '田中さん', say: '今年もありがとうございました<br>よいクリスマスを', img: '10000113', reply: 'ありがとう！家族でいただきます' }
];
(function () {
  var el = document.getElementById('xmasStatus');
  if (!el) return;
  var now = new Date(Date.now() + 9 * 3600000);
  var m = now.getUTCMonth() + 1, d = now.getUTCDate();
  if (m === 12 && d < 24) el.textContent = 'クリスマスまで あと' + (25 - d) + '日';
  else if (m === 12 && d === 24) el.textContent = '今夜はクリスマスイブ';
  else if (m === 12 && d === 25) el.textContent = '今日はクリスマス';
  else el.textContent = '年末年始のごあいさつにも';
})();
</script>
<script src="main.js'''
rep('<script src="main.js', chats)
(ROOT / 'xmas.html').write_text(t, encoding='utf-8', newline='\n')
print('xmas.html written')
