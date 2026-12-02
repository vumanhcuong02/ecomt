import re

filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/index.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Find the malformed section in footer
# The pattern: <li>...<span><li>...<li>...<li>...<li>...</ul></div>
# Should be: <li>...<li>...<li>...</ul></div>

# Find the problematic pattern
old_pattern = r'(<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>)<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>2 Tr\u1ea7n H\u00f9ng, Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li>\s*<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>2 Tr\u1ea7n H\u00f9ng, Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li>\s*<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>\u0110\u01b0\u1eddng s\u1ed1 20, Khu \u0111\u00f4 th\u1ecb M\u1ef3 Gia, Ph\u01b0\u1eddng Nam Nha Trang, Nha Trang, Kh\u00e1nh H\u00f2a</span></li>\s*<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>Th\u00f4n Gia M\u00fd, X\u00e3 B\u1eacc Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li></ul></div>)'

new_replacement = r'<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Đường số 20, Khu đô thị Mỳ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Thôn Gia Mý, Xã BẬc Ninh Hòa, Khánh Hòa</span></li></ul></div>'

# Simple string replacement approach
# Find the exact malformed text from the file
malformed = '''<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span><li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Đường số 20, Khu đô thị Mỳ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Thôn Gia Mý, Xã BẬc Ninh Hòa, Khánh Hòa</span></li></ul></div>'''

correct = '''<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Đường số 20, Khu đô thị Mỳ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Thôn Gia Mý, Xã BẬc Ninh Hòa, Khánh Hòa</span></li></ul></div>'''

if malformed in content:
    content = content.replace(malformed, correct)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print('SUCCESS: Fixed malformed HTML in footer')
else:
    print('Pattern not found, trying alternative...')
    # Try to find with regex
    import re
    pattern = r'<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span><li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>\s*<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>\s*<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>Đường số 20, Khu đô thị Mỳ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa</span></li>\s*<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0\.5"></i><span>Thôn Gia Mý, Xã BẬc Ninh Hòa, Khánh Hòa</span></li></ul></div>'
    match = re.search(pattern, content)
    if match:
        print('Found with regex')
        content = content[:match.start()] + correct + content[match.end():]
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print('SUCCESS: Fixed with regex')
    else:
        print('Not found with regex either')
        # Print the relevant section for debugging
        idx = content.find('Liên Hệ</div><ul')
        if idx >= 0:
            print('Found section at:', idx)
            print(content[idx:idx+500])