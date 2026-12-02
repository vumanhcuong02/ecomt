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
    filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/' + f
    if not os.path.exists(filepath):
        print('NOT FOUND: ' + f)
        continue
    
    with open(filepath, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    original = content
    
    # 1. Update footer - add third address after existing two
    old_footer = '<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Duong so 20, Khu do thi My Gia, Phuong Nam Nha Trang, Nha Trang, Khanh Hoa</span></li>'
    new_footer = old_footer + '\n            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Thon Gia My, Xa Bac Ninh Hoa, Nha Trang, Khanh Hoa</span></li>'
    content = content.replace(old_footer, new_footer)
    
    # 2. Update Schema.org LocalBusiness location array
    old_schema = '          }\n      ]'
    new_schema = '          },\n        {\n          "@type": "Place",\n          "name": "ECO MT - Chi nhanh Bac Ninh Hoa",\n          "address": {\n            "@type": "PostalAddress",\n            "streetAddress": "Thon Gia My",\n            "addressLocality": "Nha Trang",\n            "addressRegion": "Khanh Hoa",\n            "addressCountry": "VN"\n          }\n        }\n      ]'
    content = content.replace(old_schema, new_schema)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as fp:
            fp.write(content)
        print('UPDATED: ' + f)
    else:
        print('NO CHANGE: ' + f)

print('Done!')
"