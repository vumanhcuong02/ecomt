import os

filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/lien-he.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

original = content

# The exact malformed HTML to find
old_html = '<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span><li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Đường số 20, Khu đô thị Mỹ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa</span></li></span></li>'

# The clean replacement
new_html = '<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Đường số 20, Khu đô thị Mỹ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa</span></li>'

if old_html in content:
    content = content.replace(old_html, new_html)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print('UPDATED: lien-he.html - footer contact section fixed')
else:
    print('Pattern not found exactly, trying with Vietnamese diacritics...')
    # Try finding with simpler search
    if '<span><li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i>' in content:
        idx = content.find('<span><li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i>')
        print('Found at index:', idx)
        print('Context:', content[idx:idx+500])
    else:
        print('Could not find nested li pattern')
        # Show footer section
        idx = content.find('Liên Hệ')
        if idx > 0:
            idx2 = content.find('<ul class="space-y-3 text-sm">', idx)
            if idx2 > 0:
                idx3 = content.find('</ul>', idx2)
                if idx3 > 0:
                    print('Footer contact section:')
                    print(content[idx2:idx3+5])
"