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

# GA4 code as separate lines to avoid escaping issues
line1 = '  <!-- Google Analytics 4 -->'
line2 = '  <script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>'
line3 = '  <script>'
line4 = '    window.dataLayer = window.dataLayer || [];'
line5 = '    function gtag(){dataLayer.push(arguments);}'
line6 = '    gtag('js', new Date());'
line7 = '    gtag('config', 'G-XXXXXXXXXX');'
line8 = '  </script>'

ga4_lines = [line1, line2, line3, line4, line5, line6, line7, line8]

def add_ga4_to_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if GA4 already exists
    if 'googletagmanager.com/gtag/js' in content:
        return False, 'Already has GA4'
    
    # Find position after theme-color meta tag
    match = re.search(r'(<meta name="theme-color" content="#[^"]*">)', content)
    if not match:
        # Try alternative
        match = re.search(r'(<meta name="twitter:card"[^>]*>)', content)
    
    if not match:
        return False, 'Could not find insert point'
    
    insert_pos = match.end()
    # Build the insertion string
    insert_str = '\n' + '\n'.join(ga4_lines)
    content = content[:insert_pos] + insert_str + content[insert_pos:]
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    return True, 'Added'

for f in html_files:
    filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/' + f
    if not os.path.exists(filepath):
        print('NOT FOUND: ' + f)
        continue
    
    success, msg = add_ga4_to_file(filepath)
    if success:
        print('ADDED GA4: ' + f)
    else:
        print('SKIPPED ' + f + ': ' + msg)

print('Done!')
"