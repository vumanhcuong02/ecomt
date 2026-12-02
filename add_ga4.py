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

ga4_code = '''  <!-- Google Analytics 4 -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-XXXXXXXXXX');
  </script>'''

for f in html_files:
    filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/' + f
    if not os.path.exists(filepath):
        print('NOT FOUND: ' + f)
        continue
    
    with open(filepath, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    # Check if GA4 already exists
    if 'googletagmanager.com/gtag/js' in content:
        print('ALREADY HAS GA4: ' + f)
        continue
    
    # Find the position after theme-color meta tag
    # Pattern: <meta name="theme-color" content="#16a34a">
    pattern = r'(<meta name="theme-color" content="#[^"]*">)'
    match = re.search(pattern, content)
    
    if match:
        insert_pos = match.end()
        content = content[:insert_pos] + '\n' + ga4_code + content[insert_pos:]
        
        with open(filepath, 'w', encoding='utf-8') as fp:
            fp.write(content)
        print('ADDED GA4: ' + f)
    else:
        # Try alternative pattern
        pattern2 = r'(<meta name="twitter:card"[^>]*>)'
        match2 = re.search(pattern2, content)
        if match2:
            insert_pos = match2.end()
            content = content[:insert_pos] + '\n' + ga4_code + content[insert_pos:]
            
            with open(filepath, 'w', encoding='utf-8') as fp:
                fp.write(content)
            print('ADDED GA4 (alt): ' + f)
        else:
            print('COULD NOT FIND INSERT POINT: ' + f)

print('Done!')
"