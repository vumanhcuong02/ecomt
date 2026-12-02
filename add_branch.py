import os
import re

# New branch info
new_branch = {
    'name': 'Chi nhánh Nha Trang',
    'address': 'Đường số 20, Khu đô thị Mỹ Gia',
    'ward': 'Phường Nam Nha Trang',
    'city': 'Nha Trang',
    'province': 'Khánh Hòa',
    'postal': '57136',
    'country': 'Vietnam',
    'full': 'Đường số 20, Khu đô thị Mỹ Gia, Phường Nam Nha Trang, Nha Trang, Khánh Hòa 57136, Vietnam',
    'maps_embed': 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zMiBUcuG6oW4gSHXhuqVnLCBOaW5oIEjhuq8sIEtodG5oIEjDoEEsIFZp4buHdCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000',
    'maps_link': 'https://www.google.com/maps/place/Đường+số+20,+Khu+đô+thị+Mỹ+Gia,+Phường+Nam+Nha+Trang,+Nha+Trang,+Khánh+Hòa+57136,+Vietnam'
}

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

def update_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # 1. Update footer contact address (all pages)
    old_address = '2 Trần Hùng, Ninh Hòa, Khánh Hòa'
    new_address_html = f'''<li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Trần Hùng, Ninh Hòa, Khánh Hòa</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>{new_branch['full']}</span></li>'''
    content = content.replace(old_address, new_address_html)
    
    # 2. Update lien-he.html contact cards - add 5th card for new branch
    if 'lien-he.html' in filepath:
        # Find the grid of 4 contact cards and add a 5th
        old_cards_end = '''          <a href="https://www.google.com/maps/place/2+Tr%E1%BA%A7n+H%C3%B9ng,+Ninh+H%C3%B2a,+Kh%C3%A1nh+H%C3%B2a,+Vietnam/@12.5065822,109.1421847,1070m/data=!3m2!1e3!4b1!4m6!3m5!1s0x31703fdcf21ec3f1:0xd73943a2dd0a5db9!8m2!3d12.506577!4d109.1447596!16s%2Fg%2F11l75qsxnr?entry=ttu&g_ep=EgoyMDI2MDUxMy4wIKXMDSoASAFQAw%3D%3D" target="_blank" rel="noopener noreferrer" class="contact-card bg-white border border-gray-100 rounded-2xl p-6 text-center shadow-sm hover:border-green-200">
            <div class="w-16 h-16 bg-green-100 rounded-2xl flex items-center justify-center mx-auto mb-4"><i class="fas fa-map-marker-alt text-green-600 text-2xl"></i></div>
            <div class="text-xs text-gray-400 font-medium uppercase tracking-widest mb-1">Địa Chỉ</div>
            <div class="text-base font-bold text-gray-900">2 Trần Hùng, Ninh Hòa</div>
          </a>
        </div>'''
        
        new_cards_end = f'''          <a href="https://www.google.com/maps/place/2+Tr%E1%BA%A7n+H%C3%B9ng,+Ninh+H%C3%B2a,+Kh%C3%A1nh+H%C3%B2a,+Vietnam/@12.5065822,109.1421847,1070m/data=!3m2!1e3!4b1!4m6!3m5!1s0x31703fdcf21ec3f1:0xd73943a2dd0a5db9!8m2!3d12.506577!4d109.1447596!16s%2Fg%2F11l75qsxnr?entry=ttu&g_ep=EgoyMDI2MDUxMy4wIKXMDSoASAFQAw%3D%3D" target="_blank" rel="noopener noreferrer" class="contact-card bg-white border border-gray-100 rounded-2xl p-6 text-center shadow-sm hover:border-green-200">
            <div class="w-16 h-16 bg-green-100 rounded-2xl flex items-center justify-center mx-auto mb-4"><i class="fas fa-map-marker-alt text-green-600 text-2xl"></i></div>
            <div class="text-xs text-gray-400 font-medium uppercase tracking-widest mb-1">Địa Chỉ</div>
            <div class="text-base font-bold text-gray-900">2 Trần Hùng, Ninh Hòa</div>
          </a>
          <a href="{new_branch['maps_link']}" target="_blank" rel="noopener noreferrer" class="contact-card bg-white border border-gray-100 rounded-2xl p-6 text-center shadow-sm hover:border-green-200">
            <div class="w-16 h-16 bg-green-100 rounded-2xl flex items-center justify-center mx-auto mb-4"><i class="fas fa-map-marker-alt text-green-600 text-2xl"></i></div>
            <div class="text-xs text-gray-400 font-medium uppercase tracking-widest mb-1">Chi nhánh Nha Trang</div>
            <div class="text-base font-bold text-gray-900">{new_branch['address']}</div>
            <div class="text-sm text-gray-600">{new_branch['ward']}, {new_branch['city']}</div>
          </a>
        </div>'''
        content = content.replace(old_cards_end, new_cards_end)
        
        # Update company info section - add new branch address
        old_company_address = '''              <div class="flex items-start gap-4">
                <div class="w-10 h-10 bg-green-100 rounded-xl flex items-center justify-center flex-shrink-0"><i class="fas fa-map-marker-alt text-green-500"></i></div>
                <div><div class="text-xs text-gray-400 font-medium uppercase tracking-widest mb-1">Địa Chỉ</div><div class="font-bold text-gray-900">2 Trần Hùng, Ninh Hòa</div><div class="text-gray-500 text-sm">Thị xã Ninh Hoà, Tỉnh Khánh Hòa, Việt Nam</div></div>
              </div>'''
        
        new_company_address = f'''              <div class="flex items-start gap-4">
                <div class="w-10 h-10 bg-green-100 rounded-xl flex items-center justify-center flex-shrink-0"><i class="fas fa-map-marker-alt text-green-500"></i></div>
                <div><div class="text-xs text-gray-400 font-medium uppercase tracking-widest mb-1">Địa Chỉ</div><div class="font-bold text-gray-900">2 Trần Hùng, Ninh Hòa</div><div class="text-gray-500 text-sm">Thị xã Ninh Hoà, Tỉnh Khánh Hòa, Việt Nam</div></div>
              </div>
              <div class="flex items-start gap-4">
                <div class="w-10 h-10 bg-green-100 rounded-xl flex items-center justify-center flex-shrink-0"><i class="fas fa-map-marker-alt text-green-500"></i></div>
                <div><div class="text-xs text-gray-400 font-medium uppercase tracking-widest mb-1">Chi nhánh Nha Trang</div><div class="font-bold text-gray-900">{new_branch['address']}</div><div class="text-gray-500 text-sm">{new_branch['ward']}, {new_branch['city']}, {new_branch['province']} {new_branch['postal']}, Việt Nam</div></div>
              </div>'''
        content = content.replace(old_company_address, new_company_address)
        
        # Update map iframe - add second map for new branch
        old_map_wrapper = '''            <div class="map-wrapper h-72">
              <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zMiBUcuG6oW4gSHXhuqVnLCBOaW5oIEjhuq8sIEtodG5oIEjDoEEsIFZp4buHdCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000" width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy" title="Bản đồ ECO MT" referrerpolicy="no-referrer-when-downgrade" sandbox="allow-scripts allow-same-origin allow-popups"></iframe>
            </div>'''
        
        new_map_wrapper = f'''            <div class="map-wrapper h-72 mb-6">
              <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3891.245!2d109.134!3d12.5066!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31703fdcf21ec3f1%3A0xd73943a2dd0a5db9!2zMiBUcuG6oW4gSHXhuqVnLCBOaW5oIEjhuq8sIEtodG5oIEjDoEEsIFZp4buHdCBOZ3V5!5e0!3m2!1svi!2svn!4v1700000000000" width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy" title="Bản đồ ECO MT - Trụ sở chính Ninh Hòa" referrerpolicy="no-referrer-when-downgrade" sandbox="allow-scripts allow-same-origin allow-popups"></iframe>
            </div>
            <h3 class="text-xl font-bold text-gray-900 mb-4">Chi nhánh Nha Trang</h3>
            <div class="map-wrapper h-72">
              <iframe src="{new_branch['maps_embed']}" width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy" title="Bản đồ ECO MT - Chi nhánh Nha Trang" referrerpolicy="no-referrer-when-downgrade" sandbox="allow-scripts allow-same-origin allow-popups"></iframe>
            </div>'''
        content = content.replace(old_map_wrapper, new_map_wrapper)
        
        # Update Schema.org LocalBusiness - add second location
        old_schema = '''  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "ContactPage",
    "name": "Liên hệ ECO MT Ninh Hòa",
    "url": "https://congtyecomt.com/lien-he.html",
    "mainEntity": { "@type": "LocalBusiness", "name": "ECO MT", "telephone": "+84888843887", "email": "congtyecomt@gmail.com", "address": { "@type": "PostalAddress", "streetAddress": "2 Trần Hùng", "addressLocality": "Ninh Hòa", "addressRegion": "Khánh Hòa", "addressCountry": "VN" }, "openingHours": "Mo-Su 00:00-23:59" }
  }
  </script>'''
        
        new_schema = f'''  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "ContactPage",
    "name": "Liên hệ ECO MT Ninh Hòa",
    "url": "https://congtyecomt.com/lien-he.html",
    "mainEntity": {{
      "@type": "LocalBusiness",
      "name": "ECO MT",
      "telephone": "+84888843887",
      "email": "congtyecomt@gmail.com",
      "address": {{
        "@type": "PostalAddress",
        "streetAddress": "2 Trần Hùng",
        "addressLocality": "Ninh Hòa",
        "addressRegion": "Khánh Hòa",
        "addressCountry": "VN"
      }},
      "openingHours": "Mo-Su 00:00-23:59",
      "location": [
        {{
          "@type": "Place",
          "name": "ECO MT - Trụ sở chính",
          "address": {{
            "@type": "PostalAddress",
            "streetAddress": "2 Trần Hùng",
            "addressLocality": "Ninh Hòa",
            "addressRegion": "Khánh Hòa",
            "postalCode": "",
            "addressCountry": "VN"
          }}
        }},
        {{
          "@type": "Place",
          "name": "ECO MT - Chi nhánh Nha Trang",
          "address": {{
            "@type": "PostalAddress",
            "streetAddress": "{new_branch['address']}",
            "addressLocality": "{new_branch['city']}",
            "addressRegion": "{new_branch['province']}",
            "postalCode": "{new_branch['postal']}",
            "addressCountry": "VN"
          }}
        }}
      ]
    }}
  }}
  </script>'''
        content = content.replace(old_schema, new_schema)
    
    # 3. Update Schema.org LocalBusiness on main pages (index.html, dich-vu.html, etc.)
    main_pages = ['index.html', 'dich-vu.html', 'thue-xe.html', 'gioi-thieu.html', 'bang-gia.html']
    for page in main_pages:
        if page in filepath:
            # Update the main LocalBusiness schema on these pages
            old_lb = '"@type": "LocalBusiness", "name": "Công ty TNHH ECO MT", "description": "Dịch vụ xe dịch vụ Ninh Hòa, xe hợp đồng Ninh Hòa 4–45 chỗ, cho thuê xe tự lái và taxi Ninh Hòa giá rẻ.", "url": "https://congtyecomt.com", "telephone": "+84888843887", "email": "congtyecomt@gmail.com", "foundingDate": "2023", "address": {"@type": "PostalAddress", "streetAddress": "2 Trần Hùng", "addressLocality": "Ninh Hòa", "addressRegion": "Khánh Hòa", "addressCountry": "VN"}, "geo": {"@type": "GeoCoordinates", "latitude": 12.506577, "longitude": 109.1447596}, "hasMap": "https://www.google.com/maps/place/2+Tr%E1%BA%A7n+H%C3%B9ng,+Ninh+H%C3%B2a,+Kh%C3%A1nh+H%C3%B2a/@12.506577,109.1447596,17z", "areaServed": [{"@type": "City", "name": "Ninh Hòa"}, {"@type": "AdministrativeArea", "name": "Khánh Hòa"}], "sameAs": ["https://www.facebook.com/profile.php?id=100064131156575"], "openingHours": "Mo-Su 00:00-23:59", "serviceType": ["Xe dịch vụ Ninh Hòa", "Xe hợp đồng Ninh Hòa", "Cho thuê xe tự lái", "Taxi Ninh Hòa"]'
            
            new_lb = f'"@type": "LocalBusiness", "name": "Công ty TNHH ECO MT", "description": "Dịch vụ xe dịch vụ Ninh Hòa, xe hợp đồng Ninh Hòa 4–45 chỗ, cho thuê xe tự lái và taxi Ninh Hòa giá rẻ.", "url": "https://congtyecomt.com", "telephone": "+84888843887", "email": "congtyecomt@gmail.com", "foundingDate": "2023", "address": {{"@type": "PostalAddress", "streetAddress": "2 Trần Hùng", "addressLocality": "Ninh Hòa", "addressRegion": "Khánh Hòa", "addressCountry": "VN"}}, "geo": {{"@type": "GeoCoordinates", "latitude": 12.506577, "longitude": 109.1447596}}, "hasMap": "https://www.google.com/maps/place/2+Tr%E1%BA%A7n+H%C3%B9ng,+Ninh+H%C3%B2a,+Kh%C3%A1nh+H%C3%B2a/@12.506577,109.1447596,17z", "areaServed": [{{"@type": "City", "name": "Ninh Hòa"}}, {{"@type": "AdministrativeArea", "name": "Khánh Hòa"}}], "sameAs": ["https://www.facebook.com/profile.php?id=100064131156575"], "openingHours": "Mo-Su 00:00-23:59", "serviceType": ["Xe dịch vụ Ninh Hòa", "Xe hợp đồng Ninh Hòa", "Cho thuê xe tự lái", "Taxi Ninh Hòa"], "location": ["2 Trần Hùng, Ninh Hòa, Khánh Hòa", "{new_branch['full']}"]'
            content = content.replace(old_lb, new_lb)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'UPDATED: {filepath}')
    else:
        print(f'NO CHANGE: {filepath}')

# Process all files
for f in html_files:
    filepath = f'C:/Users/Admin/Desktop/test/ecomtsite/{f}'
    if os.path.exists(filepath):
        update_file(filepath)
    else:
        print(f'NOT FOUND: {filepath}')

print('Done!')