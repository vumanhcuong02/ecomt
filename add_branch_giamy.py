import os
import re

html_files = [
    'index.html',
    'gioi-thieu.html',
    'dich-vu.html',
    'thue-xe.html',
    'bang-gia.html',
    'tin-tuc.html',
    'lien-he.html',
    '404.html',
    'bai-viet-an-ngon-ninh-hoa.html',
    'bai-viet-bai-bien-dep.html',
    'bai-viet-cho-thue-xe-tu-lai.html',
    'bai-viet-dat-xe-doan.html',
    'bai-viet-di-da-lat.html',
    'bai-viet-kham-pha-ninh-hoa.html',
    'bai-viet-seo-map-taxi-ninh-hoa.html',
    'bai-viet-taxi-ninh-hoa.html',
    'bai-viet-thue-xe-tu-lai-ninh-hoa.html',
    'bai-viet-xe-dich-vu-ninh-hoa.html',
    'bai-viet-xe-hop-dong-ninh-hoa.html'
]

branch_data = {
    'name': 'ECO MT - Chi nhánh Bắc Ninh Hòa',
    'street': 'Thôn Gia Mỹ',
    'ward': 'Xã Bắc Ninh Hòa',
    'city': 'Nha Trang',
    'province': 'Khánh Hòa',
    'maps_url': 'https://maps.app.goo.gl/CALgiqA8ZSgj3oWeA',
    'maps_embed': 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zVGjDoW4gR2lhIE3hu5UsIFnhu4d0IE5pbmggSMOgIEjhuq1hLCBLb2jDoG5oIEjDoCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000',
    'short_address': 'Thôn Gia Mỹ, Xã Bắc Ninh Hòa, Nha Trang, Khánh Hòa'
}

for f in html_files:
    filepath = f'C:/Users/Admin/Desktop/test/ecomtsite/{f}'
    if not os.path.exists(filepath):
        print(f'NOT FOUND: {f}')
        continue
    
    with open(filepath, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    original = content
    
    # 1. Update footer - add third address after existing two
    # Find the last map-marker-alt li and add another after it
    old_footer_end = '''<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Đường số 20, Khu đô thị Mỹ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa</span></li>'''
    
    new_footer_end = old_footer_end + '''
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Thôn Gia Mỹ, Xã Bắc Ninh Hòa, Nha Trang, Khánh Hòa</span></li>'''
    
    content = content.replace(old_footer_end, new_footer_end)
    
    # 2. Update Schema.org LocalBusiness location array - add third location
    # Find the closing of the location array and insert before it
    old_location_array_end = '''        }
      ]'''
    
    new_location_array = '''        },
        {
          "@type": "Place",
          "name": "ECO MT - Chi nhánh Bắc Ninh Hòa",
          "address": {
            "@type": "PostalAddress",
            "streetAddress": "Thôn Gia Mỹ",
            "addressLocality": "Nha Trang",
            "addressRegion": "Khánh Hòa",
            "addressCountry": "VN"
          }
        }
      ]'''
    
    content = content.replace(old_location_array_end, new_location_array)
    
    # 3. Special handling for lien-he.html
    if f == 'lien-he.html':
        # 3a. Add 6th contact card in the grid (currently 5 cards, change to 6)
        # The grid is md:grid-cols-4, so we need to adjust or add 6th card
        old_5th_card = '''<a href="https://www.google.com/maps/place/Đường+số+20,+Khu+đô+thị+Mỹ+Gia,+Phường+Nam+Nha+Trang,+Nha+Trang,+Khánh+Hòa+57136,+Vietnam" target="_blank" rel="noopener noreferrer" class="contact-card bg-white border border-gray-100 rounded-2xl p-6 text-center shadow-sm hover:border-green-200">
            <div class="w-16 h-16 bg-green-100 rounded-2xl flex items-center justify-center mx-auto mb-4"><i class="fas fa-map-marker-alt text-green-600 text-2xl"></i></div>
            <div class="text-xs text-gray-400 font-medium uppercase tracking-widest mb-1">Chi nhánh Nha Trang</div>
            <div class="text-base font-bold text-gray-900">Đường số 20, Khu đô thị Mỹ Gia</div>
            <div class="text-sm text-gray-600">Phường Nam Nha Trang, Nha Trang</div>
          </a>'''
        
        new_5th_card = old_5th_card + '''
          <a href="https://maps.app.goo.gl/CALgiqA8ZSgj3oWeA" target="_blank" rel="noopener noreferrer" class="contact-card bg-white border border-gray-100 rounded-2xl p-6 text-center shadow-sm hover:border-green-200">
            <div class="w-16 h-16 bg-green-100 rounded-2xl flex items-center justify-center mx-auto mb-4"><i class="fas fa-map-marker-alt text-green-600 text-2xl"></i></div>
            <div class="text-xs text-gray-400 font-medium uppercase tracking-widest mb-1">Chi nhánh Bắc Ninh Hòa</div>
            <div class="text-base font-bold text-gray-900">Thôn Gia Mỹ</div>
            <div class="text-sm text-gray-600">Xã Bắc Ninh Hòa, Nha Trang, Khánh Hòa</div>
          </a>'''
        
        content = content.replace(old_5th_card, new_5th_card)
        
        # 3b. Update company info section - add third address block
        old_company_info_end = '''<div class="flex items-start gap-4">
                <div class="w-10 h-10 bg-green-100 rounded-xl flex items-center justify-center flex-shrink-0"><i class="fas fa-map-marker-alt text-green-500"></i></div>
                <div><div class="text-xs text-gray-400 font-medium uppercase tracking-widest mb-1">Chi nhánh Nha Trang</div><div class="font-bold text-gray-900">Đường số 20, Khu đô thị Mỹ Gia</div><div class="text-gray-500 text-sm">Phường Nam Nha Trang, Nha Trang, Khánh Hòa</div></div>
              </div>'''
        
        new_company_info_end = old_company_info_end + '''
              <div class="flex items-start gap-4">
                <div class="w-10 h-10 bg-green-100 rounded-xl flex items-center justify-center flex-shrink-0"><i class="fas fa-map-marker-alt text-green-500"></i></div>
                <div><div class="text-xs text-gray-400 font-medium uppercase tracking-widest mb-1">Chi nhánh Bắc Ninh Hòa</div><div class="font-bold text-gray-900">Thôn Gia Mỹ</div><div class="text-gray-500 text-sm">Xã Bắc Ninh Hòa, Nha Trang, Khánh Hòa</div></div>
              </div>'''
        
        content = content.replace(old_company_info_end, new_company_info_end)
        
        # 3c. Update maps grid - change from 2 cols to 3 cols and add third map
        old_maps_grid = '''<div class="grid md:grid-cols-2 gap-6">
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
        
        new_maps_grid = '''<div class="grid md:grid-cols-3 gap-6">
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
              <!-- Chi nhánh Bắc Ninh Hòa -->
              <div class="bg-white rounded-2xl overflow-hidden shadow-sm border border-gray-100">
                <div class="p-4 bg-green-50 border-b border-green-100">
                  <h3 class="text-lg font-bold text-gray-900 flex items-center gap-2">
                    <i class="fas fa-map-marker-alt text-green-600"></i> Chi nhánh Bắc Ninh Hòa
                  </h3>
                </div>
                <div class="map-wrapper h-72" style="height: 288px;">
                  <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zVGjDoW4gR2lhIE3hu5UsIFnhu4d0IE5pbmggSMOgIEjhuq1hLCBLb2jDoG5oIEjDoCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000" width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy" title="Bản đồ ECO MT - Chi nhánh Bắc Ninh Hòa" referrerpolicy="no-referrer-when-downgrade" sandbox="allow-scripts allow-same-origin allow-popups"></iframe>
                </div>
              </div>
            </div>'''
        
        content = content.replace(old_maps_grid, new_maps_grid)
        
        # 3d. Update Schema.org ContactPage mainEntity.location array
        old_contactpage_location_end = '''        }
      ]
    }
  </script>'''
        
        new_contactpage_location = '''        },
        {
          "@type": "Place",
          "name": "ECO MT - Chi nhánh Bắc Ninh Hòa",
          "address": {
            "@type": "PostalAddress",
            "streetAddress": "Thôn Gia Mỹ",
            "addressLocality": "Nha Trang",
            "addressRegion": "Khánh Hòa",
            "addressCountry": "VN"
          }
        }
      ]
    }
  </script>'''
        
        content = content.replace(old_contactpage_location_end, new_contactpage_location)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as fp:
            fp.write(content)
        print(f'UPDATED: {f}')
    else:
        print(f'NO CHANGE: {f}')

print('Done!')
"