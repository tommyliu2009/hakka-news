#!/usr/bin/env python3
"""由 news_db.json 產生 data.js。只輸出已有合格摘要（summary_ok 且 50～200 字）的項目。示例／範例／示範稿一律不上線。"""
import json
import sys

CATS = ['客家文化', '客庄新聞', '客語推廣', '節慶活動', '產業與觀光', '全球客家', '政策與補助']
db = json.load(open('news_db.json'))
import sys as _s; _s.path.insert(0, '/workspace/shared-data'); import news_filter  # 共用過濾：刪檔名／網址／行政公告等，修正標題
db = news_filter.clean_db(db, 'news_db.json', site='hakka-news')
st = json.load(open('source_status.json'))
items = []
skipped = 0
for key, v in db.items():
    if not v.get('summary_ok'):
        skipped += 1
        continue
    summary = v.get('summary', '')
    if not 50 <= len(summary) <= 200:
        print('略過字數不符', v.get('title'), len(summary))
        skipped += 1
        continue
    if v.get('category') not in CATS:
        sys.exit('欄目不在網站分類：' + v.get('title', key))
    if news_filter.is_sample_item(v):
        skipped += 1
        continue
    id_ = v.get('id') or key
    item = {
        'id': id_,
        'title': v['title'],
        'date': v['date'],
        'category': v['category'],
        'unit': v['unit'],
        'summary': summary,
        'url': v.get('url') or ('index.html#' + v['category']),
    }
    if v.get('topic'):
        item['topic'] = v['topic']
    items.append(item)
items.sort(key=lambda v: (v['date'], v['id']), reverse=True)
open('data.js', 'w').write(
    'window.NEWS=' + json.dumps(items, ensure_ascii=False) + ';\n'
    'window.UPDATED=' + json.dumps(st['updated'], ensure_ascii=False) + ';\n'
)
print('網站資料', len(items), '則；未上線', skipped, '則')
