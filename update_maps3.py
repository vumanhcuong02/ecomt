filepath_lienhe = 'C:/Users/Admin/Desktop/test/ecomtsite/lien-he.html'
filepath_index = 'C:/Users/Admin/Desktop/test/ecomtsite/index.html'

# New iframe src URLs provided by user
new_truso = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d300172.83770042215!2d109.00272104566538!3d12.573407457034506!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fecb0625735%3A0xe07ae1fdb9e3afd5!2sECO%20MT!5e1!3m2!1svi!2s!4v1796202680898!5m2!1svi!2s'

new_nhatrang = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d300565.0553321345!2d108.86130359453125!3d12.233219400000001!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31705d58adecf86f%3A0x202487d86f76fb7b!2sECO%20MT!5e1!3m2!1svi!2s!4v1796202784012!5m2!1svi!2s'

new_bacninh = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d38656.660509762936!2d109.13722757519878!3d12.578279584482093!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703ddcdbc6528d%3A0x107163d2b5f2aab8!2sC%C3%94NG%20TY%20TNHH%20ECO%20MT!5e1!3m2!1svi!2s!4v1796202947693!5m2!1svi!2s'

# Update lien-he.html
with open(filepath_lienhe, 'r', encoding='utf-8') as f:
    content = f.read()

# Current URLs in lien-he.html (from previous fixes)
old1 = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zMiBUcuG6oW4gSHXhuqVnLCBOaW5oIEjhuq8sIEtodG5oIEjDoEEsIFZp4buHdCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000'

old2 = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3888.973!2d109.186!3d12.252!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31705a7b1c2d3e4f%3A0x1a2b3c4d5e6f7g8h!2zRMawxqFuZyBzw6AgMsOyIEtodSBkw6B0aGkgTcO6IEdpYSwgUGjDuiBOYW0gTmhhIFRyYW5nLCBOaGEgVHJhbmcsIEtow6BuIEjhu5EgSG9h!5e0!3m2!1svi!2svn!4v1700000000000'

old3 = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3875.381!2d109.047!3d12.531!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31705b79e5b9c8a1%3A0x8b9c8d7e6f5a4b3c!2zVGjhu7kgR2nhu4EgTsOibiwgWHDDqSBCxYYgTmluaCBIb8O0YSwgTmhhIFRyYW5nLCBLaMO2aCBIb8O0YQ!5e0!3m2!1svi!2svn!4v1700000000000'

count = 0
if old1 in content:
    content = content.replace(old1, new_truso)
    count += 1
    print('Updated Trụ sở chính in lien-he.html')

if old2 in content:
    content = content.replace(old2, new_nhatrang)
    count += 1
    print('Updated Chi nhánh Nha Trang in lien-he.html')

if old3 in content:
    content = content.replace(old3, new_bacninh)
    count += 1
    print('Updated Chi nhánh Bắc Ninh Hòa in lien-he.html')

with open(filepath_lienhe, 'w', encoding='utf-8') as f:
    f.write(content)

# Update index.html
with open(filepath_index, 'r', encoding='utf-8') as f:
    content = f.read()

old_index = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zMiBUcuG6oW4gSHXhuqVnLCBOaW5oIEjhuq8sIEtodG5oIEjDoEEsIFZp4buHdCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000'

if old_index in content:
    content = content.replace(old_index, new_truso)
    print('Updated Trụ sở chính in index.html')
    count += 1

with open(filepath_index, 'w', encoding='utf-8') as f:
    f.write(content)

print('Total updated:', count)
print('Done!')
"