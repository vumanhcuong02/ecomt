import re

filepath = 'C:/Users/Admin/Desktop/test/ecomtsite/index.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# The malformed section from PowerShell output:
# <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span><li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Tr\u1ea7n H\u00f9ng, Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>2 Tr\u1ea7n H\u00f9ng, Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>\u0110\u01b0\u1eddng s\u1ed1 20, Khu \u0111\u00f4 th\u1ecb M\u1ef3 Gia, Ph\u01b0\u1eddng Nam Nha Trang, Nha Trang, Kh\u00e1nh H\u00f2a</span></li>
            <li class="flex items-start gap-2"><i class="fas fa-map-marker-alt text-green-400 w-4 mt-0.5"></i><span>Th\u00f4n Gia M\u00fd, X\u00e3 B\u1eacc Ninh H\u00f2a, Kh\u00e1nh H\u00f2a</span></li></ul></div>

# Let's find and replace using regex
pattern = r'<li class="flex items-start gap-2"><i class="