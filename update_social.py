import glob
import re

files = glob.glob('*.html')

for filepath in files:
    with open(filepath, 'r') as f:
        content = f.read()

    # Pattern to match the 4 social links
    pattern = r'<a href="#"><i class="fab fa-facebook-f"></i></a>\s*<a href="#"><i class="fab fa-twitter"></i></a>\s*<a href="#"><i class="fab fa-vimeo-v"></i></a>\s*<a href="#"><i class="fab fa-pinterest-p"></i></a>'
    
    # Replacement with Facebook, Instagram, WhatsApp
    repl = r'<a href="#"><i class="fab fa-facebook-f"></i></a>\n                                                        <a href="#"><i class="fab fa-instagram"></i></a>\n                                                        <a href="#"><i class="fab fa-whatsapp"></i></a>'

    content = re.sub(pattern, repl, content)

    with open(filepath, 'w') as f:
        f.write(content)

print("Updated social icons in all HTML files.")
