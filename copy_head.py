import os
import re

directory = '/Applications/XAMPP/xamppfiles/htdocs/clinic-homio'
index_file = os.path.join(directory, 'https://www.sparshhomeopathic.com/')

with open(index_file, 'r', encoding='utf-8') as f:
    index_content = f.read()

# Extract head
head_match = re.search(r'(<head>.*?</head>)', index_content, re.DOTALL)
head_content = head_match.group(1) if head_match else None

html_files = [f for f in os.listdir(directory) if f.endswith('.html') and f != 'https://www.sparshhomeopathic.com/']

for file in html_files:
    file_path = os.path.join(directory, file)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace head
    if head_content:
        content = re.sub(r'<head>.*?</head>', head_content, content, flags=re.DOTALL)
        
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

print(f"Updated {len(html_files)} files with head from https://www.sparshhomeopathic.com/.")
