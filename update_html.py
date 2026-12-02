import os
import re

# Read critical CSS files
critical_files = {
    'index.html': 'critical-index.css',
    'dich-vu.html': 'critical-dichvu.css',
    'thue-xe.html': 'critical-thuexe.css',
    'lien-he.html': 'critical-lienhe.css'
}
critical_css = {}
for html_file, css_file in critical_files.items():
    with open(css_file, 'r', encoding='utf-8') as f:
        critical_css[html_file] = f.read()

print('Critical CSS loaded for:', list(critical_css.keys()))
for k, v in critical_css.items():
    print(f'  {k}: {len(v)} chars')

# Update each HTML file
for html_file, css_content in critical_css.items():
    filepath = html_file
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Replace inline critical CSS block
    new_critical_block = f'<style>\n/* Critical CSS - Above the fold */\n{css_content}\n</style>'
    pattern = r'<style>\s*/\* Critical CSS - Above the fold \*/.*?</style>'
    content = re.sub(pattern, new_critical_block, content, flags=re.DOTALL)
    
    # 2. Replace stylesheet link with preload + noscript fallback
    preload_pattern = r'<link rel="stylesheet" href="style\.css">'
    preload_replacement = '<link rel="preload" href="style.css" as="style" onload="this.onload=null;this.rel=\'stylesheet\'"><noscript><link rel="stylesheet" href="style.css"></noscript>'
    content = re.sub(preload_pattern, preload_replacement, content)
    
    # 3. Update lien-he.html form to Netlify Forms
    if html_file == 'lien-he.html':
        content = content.replace(
            '<form id="contact-form" class="space-y-5" action="https://formsubmit.co/congtyecomt@gmail.com" method="POST">',
            '<form name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field" class="space-y-5">'
        )
        content = content.replace(
            '<input type="hidden" name="_subject" value="Yêu cầu đặt xe mới - ECO MT">',
            '<input type="hidden" name="form-name" value="contact" />\n              <input type="hidden" name="bot-field" />\n              <input type="hidden" name="_subject" value="Yêu cầu đặt xe mới - ECO MT">'
        )
        formsubmit_pattern = r'\s*<script>\s*const form = document\.getElementById\(\'contact-form\'\)\;.*?</script>\s*'
        content = re.sub(formsubmit_pattern, '', content, flags=re.DOTALL)
    
    # Write updated HTML
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f'Updated: {html_file}')

print('All done!')