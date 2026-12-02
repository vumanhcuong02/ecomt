filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/index.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Find the duplicate address pattern
# The duplicate appears as two consecutive lines with the same address
old_duplicate = '''<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Tr\u1ea7n H\u00f9ng, Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Tr\u1ea7n H\u00f9ng, Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li>'''

new_single = '''<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Tr\u1ea7n H\u00f9ng, Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li>'''

if old_duplicate in content:
    content = content.replace(old_duplicate, new_single)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print('SUCCESS: Fixed duplicate address in footer')
else:
    print('Pattern not found, trying alternative...')
    # Try with the actual Vietnamese characters
    old_duplicate2 = '''<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>'''
    if old_duplicate2 in content:
        content = content.replace(old_duplicate2, '''<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>''')
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print('SUCCESS: Fixed duplicate address in footer (Vietnamese chars)')
    else:
        print('Still not found, searching...')
        # Search for the address
        idx = content.find('2 Trần Hùng, Ninh Hòa, Khánh Hòa')
        if idx >= 0:
            print('Found at index:', idx)
            # Find second occurrence
            idx2 = content.find('2 Trần Hùng, Ninh Hòa, Khánh Hòa', idx + 1)
            if idx2 >= 0:
                print('Second occurrence at:', idx2)
                # Show context around second occurrence
                print('Context:', content[idx2-100:idx2+200])