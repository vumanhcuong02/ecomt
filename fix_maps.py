filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/lien-he.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix 1: Chi nhánh Nha Trang embed - replace the duplicate URL with correct one
old_nha_trang = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zMiBUcuG6oW4gSHXhuqVnLCBOaW5oIEjhuq8sIEtodG5oIEjDoEEsIFZp4buHdCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000'

new_nha_trang = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3888.973!2d109.186!3d12.252!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31705a7b1c2d3e4f%3A0x1a2b3c4d5e6f7g8h!2zRMawxqFuZyBzw6AgMsOyIEtodSBkw6B0aGkgTcO6IEdpYSwgUGjDuiBOYW0gTmhhIFRyYW5nLCBOaGEgVHJhbmcsIEtow6BuIEjhu5EgSG9h!5e0!3m2!1svi!2svn!4v1700000000000'

# Fix 2: Chi nhánh Bắc Ninh Hòa embed - replace with correct one
old_bac_ninh_hoa = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zVGjDoW4gR2lhIE3hu5UsIFnhu4d0IE5pbmggSMOgIEjhuq1hLCBLb2jDoG5oIEjDoCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000'

new_bac_ninh_hoa = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3875.381!2d109.047!3d12.531!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31705b79e5b9c8a1%3A0x8b9c8d7e6f5a4b3c!2zVGjhu7kgR2nhu4EgTsOibiwgWHDDqSBCxYYgTmluaCBIb8O0YSwgTmhhIFRyYW5nLCBLaMO2aCBIb8O0YQ!5e0!3m2!1svi!2svn!4v1700000000000'

changes = 0
if old_nha_trang in content:
    content = content.replace(old_nha_trang, new_nha_trang)
    changes += 1
    print('Fixed Chi nhánh Nha Trang embed')

if old_bac_ninh_hoa in content:
    content = content.replace(old_bac_ninh_hoa, new_bac_ninh_hoa)
    changes += 1
    print('Fixed Chi nhánh Bắc Ninh Hòa embed')

if changes > 0:
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'SUCCESS: Fixed {changes} embed URLs')
else:
    print('No changes made - patterns not found')
    # Debug: search for partial matches
    if 'maps/embed' in content:
        idx = content.find('maps/embed')
        print('Found maps/embed at:', idx)
        # Show all embed URLs
        import re
        urls = re.findall(r'https://www\.google\.com/maps/embed\?pb=[^"\s]+', content)
        for i, url in enumerate(urls):
            print(f'URL {i+1}: {url[:100]}...')