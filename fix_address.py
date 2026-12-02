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

# The incorrect and correct addresses
wrong_addresses = [
    'Thôn Gia Mỹ, Xã Bắc Ninh Hòa, Nha Trang, Khánh Hòa',
    'Thon Gia My, Xa Bac Ninh Hoa, Nha Trang, Khanh Hoa',
    'Thôn Gia Mỹ, Xã Bắc Ninh Hòa, Nha Trang, Khánh Hòa',
]

correct_address = 'Thôn Gia Mỹ, Xã Bắc Ninh Hòa, Khánh Hòa'

for f in html_files:
    filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/' + f
    if not os.path.exists(filepath):
        print('NOT FOUND: ' + f)
        continue
    
    with open(filepath, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    original = content
    
    # Replace all variations
    for wrong in wrong_addresses:
        content = content.replace(wrong, correct_address)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as fp:
            fp.write(content)
        print('UPDATED: ' + f)
    else:
        print('NO CHANGE: ' + f)

print('Done!')
"