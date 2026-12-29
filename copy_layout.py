import os
import re

directory = '/Applications/XAMPP/xamppfiles/htdocs/clinic-homio'
index_file = os.path.join(directory, 'https://www.sparshhomeopathic.com/')

with open(index_file, 'r', encoding='utf-8') as f:
    index_content = f.read()

# Extract header
header_match = re.search(r'(<header.*?</header>)', index_content, re.DOTALL)
header_content = header_match.group(1) if header_match else None

# Extract footer
footer_match = re.search(r'(<footer.*?</footer>)', index_content, re.DOTALL)
footer_content = footer_match.group(1) if footer_match else None

html_files = [f for f in os.listdir(directory) if f.endswith('.html') and f != 'https://www.sparshhomeopathic.com/']

for file in html_files:
    file_path = os.path.join(directory, file)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace header
    if header_content:
        content = re.sub(r'<header.*?</header>', header_content, content, flags=re.DOTALL)
    
    # Replace footer
    if footer_content:
        content = re.sub(r'<footer.*?</footer>', footer_content, content, flags=re.DOTALL)
        
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

print(f"Updated {len(html_files)} files with header and footer from https://www.sparshhomeopathic.com/.")
