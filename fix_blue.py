import os
import glob
import re

html_files = glob.glob('/Applications/XAMPP/xamppfiles/htdocs/clinic-homio/*.html')

for file in html_files:
    if 'https://www.sparshhomeopathic.com/' in file:
        continue
    
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if breadcrumb-wrapper is already closed properly
    # If the next section is missing a closing div from breadcrumb-wrapper, we fix it.
    # The structure is:
    # <div class="breadcrumb-wrapper ...
    #   <div class="container">
    #     <div class="page-heading">
    #       ...
    #     </div>
    #   </div>
    # <section ...
    
    # Let's replace the missing </div>
    # Look for:
    #                             </div>
    #                         </div>
    # 
    # <section 
    
    pattern = r'(                                \u003c/ul\u003e\n                            \u003c/div\u003e\n                        \u003c/div\u003e\n\n\u003csection)'
    
    # wait, the indentation is:
    #                                 </ul>
    #                             </div>
    #                         </div>
    # 
    # <section 
    
    content = re.sub(r'(\s*</ul>\s*</div>\s*</div>\s*)(<section )', r'\1                    </div>\n\n\2', content)
    
    # Replace the blue breadcrumb image with a green background
    content = content.replace('data-background="assets/img/breadcrumb-bg.jpg"', 'style="background-color: var(--theme);"')
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Processed {file}")
