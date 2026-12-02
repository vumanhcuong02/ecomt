import os
import re
import json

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

# Third branch data
third_branch = {
    "@type": "Place",
    "name": "ECO MT - Chi nhánh Bắc Ninh Hòa",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Thôn Gia Mỹ",
        "addressLocality": "Nha Trang",
        "addressRegion": "Khánh Hòa",
        "addressCountry": "VN"
    }
}

# Footer third address
footer_third = '<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Thôn Gia Mỹ, Xã Bắc Ninh Hòa, Nha Trang, Khánh Hòa</span></li>'

for f in html_files:
    filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/' + f
    if not os.path.exists(filepath):
        print('NOT FOUND: ' + f)
        continue
    
    with open(filepath, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    original = content
    
    # 1. Update footer - add third address after existing two
    # Find the last map-marker-alt li in footer
    old_footer = '<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Duong so 20, Khu do thi My Gia, Phuong Nam Nha Trang, Nha Trang, Khanh Hoa</span></li>'
    new_footer = old_footer + '\n            ' + footer_third
    content = content.replace(old_footer, new_footer)
    
    # 2. Update Schema.org LocalBusiness location array
    # Find the LocalBusiness schema and add third location
    # Pattern: find the closing of location array
    pattern = r'("location":\s*\[\s*(?:\{.*?\}\s*,\s*)\{.*?\}\s*)\]'
    
    def replace_location(match):
        before = match.group(1)
        return before + ',\n        ' + json.dumps(third_branch, ensure_ascii=False, indent=10).replace('\n', '\n        ') + '\n      ]'
    
    content = re.sub(pattern, replace_location, content, flags=re.DOTALL)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as fp:
            fp.write(content)
        print('UPDATED: ' + f)
    else:
        print('NO CHANGE: ' + f)

print('Done!')
"