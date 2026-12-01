import sys

with open('commercialchillers/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

start = html.find('const products = {')
end = html.find('// ── BASKET', start)
if end == -1: end = html.find('let basket =', start)

with open('debug_products_list.txt', 'w', encoding='utf-8') as f:
    f.write(html[start:end])
