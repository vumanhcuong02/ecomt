import os
import re

html_files = [
    'gioi-thieu.html',
    'dich-vu.html',
    'thue-xe.html',
    'bang-gia.html',
    'tin-tuc.html',
    'lien-he.html',
    '404.html',
    'bai-viet-an-ngon-ninh-hoa.html',
    'bai-viet-bai-bien-dep.html',
    'bai-viet-cho-thue-xe-tu_lai.html',
    'bai-viet-dat-xe-doan.html',
    'bai-viet-di-da-lat.html',
    'bai-viet-kham-pha-ninh-hoa.html',
    'bai-viet-seo-map-taxi-ninh-hoa.html',
    'bai-viet-taxi-ninh-hoa.html',
    'bai-viet-thue-xe-tu_lai-ninh-hoa.html',
    'bai-viet-xe-dich-vu-ninh-hoa.html',
    'bai-viet-xe-hop-dong-ninh-hoa.html'
]

# Build GA4 code without escaping issues
ga4_lines = []
ga4_lines.append('  <!-- Google Analytics 4 -->')
ga4_lines.append('  <script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>')
ga4_lines.append('  <script>')
ga4_lines.append('    window.dataLayer = window.dataLayer || [];')
ga4_lines.append('    function gtag(){dataLayer.push(arguments);}')
ga4_lines.append("    gtag('js', new Date());")
ga4_lines.append("    gtag('config', 'G-XXXXXXXXXX');")
ga4_lines.append('  </script>')

ga4_code = '\n'.join(ga4_lines)

for f in html_files:
    filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/' + f
    if not os.path.exists(filepath):
        print('NOT FOUND: ' + f)
        continue
    
    with open(filepath, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    if 'googletagmanager.com/gtag/js' in content:
        print('ALREADY HAS GA4: ' + f)
        continue
    
    # Find position after theme-color meta tag
    match = re.search(r'(<meta name="theme-color" content="#[^"]*">)', content)
    if not match:
        match = re.search(r'(<meta name="twitter:card"[^>]*>)', content)
    
    if not match:
        print('COULD NOT FIND INSERT POINT: ' + f)
        continue
    
    insert_pos = match.end()
    content = content[:insert_pos] + '\n' + ga4_code + content[insert_pos:]
    
    with open(filepath, 'w', encoding='utf-8') as fp:
        fp.write(content)
    print('ADDED GA4: ' + f)

print('Done!')
"