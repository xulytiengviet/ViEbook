import json, re, pathlib
r=pathlib.Path(__file__).resolve().parents[1]
b=json.loads((r/'catalog.vi.json').read_text(encoding='utf-8'))
h=(r/'index.html').read_text(encoding='utf-8')
embedded=json.loads(re.search(r'<script id="catalog" type="application/json">(.*?)</script>',h,re.S).group(1))
assert b==embedded and len(b)==91 and len({x['path'] for x in b})==91
assert all(x['application'] and x['domains'] and x['yearNote'] for x in b)
assert all(x['year'] is None or isinstance(x['year'],int) for x in b)
assert len({x['category'] for x in b})==8
print('Danh mục hợp lệ:',len(b),'tệp;',sum(x['year'] is not None for x in b),'có năm tham khảo')
