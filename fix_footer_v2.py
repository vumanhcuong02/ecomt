import os
import re

filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/lien-he.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

original = content

# Use regex with DOTALL to match across newlines
pattern = r'(<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>)(<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>2 Tr[^<]*</span></li>\s*<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>[^<]*</span></li></span></li>)'

replacement = r'<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Đường số 20, Khu đô thị Mỹ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa</span></li>'

content = re.sub(pattern, replacement, content, flags=re.DOTALL)

if content != original:
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print('UPDATED: lien-he.html - footer contact section fixed')
else:
    print('NO CHANGE: pattern not matched')
    # Debug: find footer
    idx = content.find('<ul class="space-y-3 text-sm">')
    if idx > 0:
        idx2 = content.find('</ul>', idx)
        print('Footer section:')
        print(content[idx:idx2+5])
"