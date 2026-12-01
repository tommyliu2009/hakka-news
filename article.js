const esc = s => (s || '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const root = document.getElementById('article');

function missing() {
  document.title = '稿件說明｜客家全球新聞網';
  if (!root) return;
  root.innerHTML = `<header class="page"><h1>稿件說明</h1>
    <p class="lede">本站新聞都連回原始出處，已不再提供範例稿或示範稿。</p>
    <p><a href="index.html">回到首頁閱讀新聞</a></p></header>`;
}
function render() {
  const id = decodeURIComponent((location.hash || '').replace(/^#/, ''));
  const n = (window.NEWS || []).find(x => x && x.id === id && !x.sample && x.url);
  if (!n) { missing(); return; }
  document.title = n.title + '｜客家全球新聞網';
  root.innerHTML = `<article class="article-body">
    <div class="meta"><span class="tag" data-cat="${esc(n.category)}">${esc(n.category)}</span><span class="unit">${esc(n.unit)}</span><time datetime="${esc(n.date)}">${esc(n.date)}</time></div>
    <h1>${esc(n.title)}</h1>
    <p class="lede">${esc(n.summary)}</p>
    <p><a href="${esc(n.url)}" target="_blank" rel="noopener noreferrer">閱讀原始連結</a>　<a href="index.html">回到首頁</a></p>
  </article>`;
}
addEventListener('hashchange', render);
render();
