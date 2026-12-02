filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/index.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Find the malformed section - look for the pattern with nested li inside span
# The malformed section has: <li>...<span><li>...<li>...<li>...<li>...</ul></div>
# We need to replace with clean: <li>...<li>...<li>...</ul></div>

# Search for the start of the malformed section
search_start = '<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span><li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Tr'

idx = content.find(search_start)
if idx >= 0:
    print('Found at index:', idx)
    # Find the end of this malformed section (up to </ul></div>)
    end_idx = content.find('</ul></div>', idx)
    if end_idx >= 0:
        end_idx += len('</ul></div>')
        print('End at index:', end_idx)
        
        # Replace with clean version
        clean_html = '''<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Tr\u1ea7n H\u00f9ng, Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>\u0110\u01b0\u1eddng s\u1ed1 20, Khu \u0111\u00f4 th\u1ecb M\u1ef3 Gia, Ph\u01b0\u1eddng Nam Nha Trang, Nha Trang, Kh\u00e1nh H\u00f2a</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Th\u00f4n Gia M\u00fd, X\u00e3 B\u1eacc Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li></ul></div>'''
        
        content = content[:idx] + clean_html + content[end_idx:]
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print('SUCCESS: Fixed malformed HTML in footer')
    else:
        print('Could not find end marker')
else:
    print('Pattern not found, searching for alternative...')
    # Try simpler search
    search2 = '<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span><li'
    idx2 = content.find(search2)
    if idx2 >= 0:
        print('Found alternative at:', idx2)
        print('Context:', content[idx2:idx2+300])
    else:
        print('Not found at all')
        # Search for the address section
        idx3 = content.find('Liên Hệ</div><ul')
        if idx3 >= 0:
            print('Found Liên Hệ section at:', idx3)
            print(content[idx3:idx3+500])