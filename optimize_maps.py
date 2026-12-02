import os
import re

filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/lien-he.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

original = content

# Find and replace the maps section in the right column
# Current structure: map-wrapper h-72 mb-6 + h3 + map-wrapper h-72
# New structure: grid md:grid-cols-2 gap-6 with two map cards

old_maps = '''            <div class="map-wrapper h-72 mb-6">
              <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zMiBUcuG6oW4gSHXhuqVnLCBOaW5oIEjhuq8sIEtodG5oIEjDoEEsIFZp4buHdCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000" width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy" title="Bản đồ ECO MT - Trụ sở chính Ninh Hòa" referrerpolicy="no-referrer-when-downgrade" sandbox="allow-scripts allow-same-origin allow-popups"></iframe>
            </div>
            <h3 class="text-xl font-bold text-gray-900 mb-4">Chi nhánh Nha Trang</h3>
            <div class="map-wrapper h-72">
              <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zMiBUcuG6oW4gSHXhuqVnLCBOaW5oIEjhuq8sIEtodG5oIEjDoEEsIFZp4buHdCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000" width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy" title="Bản đồ ECO MT - Chi nhánh Nha Trang" referrerpolicy="no-referrer-when-downgrade" sandbox="allow-scripts allow-same-origin allow-popups"></iframe>
            </div>'''

new_maps = '''            <div class="grid md:grid-cols-2 gap-6">
              <!-- Trụ sở chính Ninh Hòa -->
              <div class="bg-white rounded-2xl overflow-hidden shadow-sm border border-gray-100">
                <div class="p-4 bg-green-50 border-b border-green-100">
                  <h3 class="text-lg font-bold text-gray-900 flex items-center gap-2">
                    <i class="fas fa-map-marker-alt text-green-600"></i> Trụ sở chính Ninh Hòa
                  </h3>
                </div>
                <div class="map-wrapper h-72" style="height: 288px;">
                  <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zMiBUcuG6oW4gSHXhuqVnLCBOaW5oIEjhuq8sIEtodG5oIEjDoEEsIFZp4buHdCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000" width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy" title="Bản đồ ECO MT - Trụ sở chính Ninh Hòa" referrerpolicy="no-referrer-when-downgrade" sandbox="allow-scripts allow-same-origin allow-popups"></iframe>
                </div>
              </div>
              <!-- Chi nhánh Nha Trang -->
              <div class="bg-white rounded-2xl overflow-hidden shadow-sm border border-gray-100">
                <div class="p-4 bg-green-50 border-b border-green-100">
                  <h3 class="text-lg font-bold text-gray-900 flex items-center gap-2">
                    <i class="fas fa-map-marker-alt text-green-600"></i> Chi nhánh Nha Trang
                  </h3>
                </div>
                <div class="map-wrapper h-72" style="height: 288px;">
                  <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zMiBUcuG6oW4gSHXhuqVnLCBOaW5oIEjhuq8sIEtodG5oIEjDoEEsIFZp4buHdCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000" width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy" title="Bản đồ ECO MT - Chi nhánh Nha Trang" referrerpolicy="no-referrer-when-downgrade" sandbox="allow-scripts allow-same-origin allow-popups"></iframe>
                </div>
              </div>
            </div>'''

content = content.replace(old_maps, new_maps)

if content != original:
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print('UPDATED: lien-he.html - maps optimized to side-by-side grid')
else:
    print('NO CHANGE: pattern not found')