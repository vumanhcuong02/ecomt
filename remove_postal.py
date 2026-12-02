import os
import re

html_files = [
    'index.html',
    'gioi-thieu.html',
    'dich-vu.html',
    'thue-xe.html',
    'bang-gia.html',
    'tin-tuc.html',
    'lien-he.html',
    '404.html',
    'bai-viet-an-ngon-ninh-hoa.html',
    'bai-viet-bai-bien-dep.html',
    'bai-viet-cho-thue-xe-tu-lai.html',
    'bai-viet-dat-xe-doan.html',
    'bai-viet-di-da-lat.html',
    'bai-viet-kham-pha-ninh-hoa.html',
    'bai-viet-seo-map-taxi-ninh-hoa.html',
    'bai-viet-taxi-ninh-hoa.html',
    'bai-viet-thue-xe-tu-lai-ninh-hoa.html',
    'bai-viet-xe-dich-vu-ninh-hoa.html',
    'bai-viet-xe-hop-dong-ninh-hoa.html'
]

for f in html_files:
    filepath = f'C:/Users/Admin/Desktop/test/ecomtsite/{f}'
    if not os.path.exists(filepath):
        print(f'NOT FOUND: {f}')
        continue
    with open(filepath, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    original = content
    
    # Remove ', 57136, Vietnam' and ', 57136, Việt Nam' from visible text (but not from JSON-LD)
    content = content.replace(
        'Đường số 20, Khu đô thị Mỹ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa 57136, Vietnam',
        'Đường số 20, Khu đô thị Mỹ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa'
    )
    content = content.replace(
        'Đường số 20, Khu đô thị Mỹ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa 57136, Việt Nam',
        'Đường số 20, Khu đô thị Mỹ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa'
    )
    
    content = content.replace(
        'Phường Nam Nha Trang, Nha Trang, Khánh Hòa 57136, Việt Nam',
        'Phường Nam Nha Trang, Nha Trang, Khánh Hòa'
    )
    content = content.replace(
        'Phường Nam Nha Trang, Nha Trang, Khánh Hòa 57136, Vietnam',
        'Phường Nam Nha Trang, Nha Trang, Khánh Hòa'
    )
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as fp:
            fp.write(content)
        print(f'UPDATED: {f}')
    else:
        print(f'NO CHANGE: {f}')

print('Done!')