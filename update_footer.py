import glob
import re

files = glob.glob('*.html')

for filepath in files:
    with open(filepath, 'r') as f:
        content = f.read()

    # Replace Quick Links (Resourses)
    pattern1 = r'(<div class="widget-head">\s*<h3>)Resourses(</h3>\s*</div>\s*<ul class="gt-list-area">)[\s\S]*?(</ul>)'
    repl1 = r'''\1Quick Links\2
                                                            <li>
                                                                <a href="https://www.sparshhomeopathic.com/">
                                                                    Home
                                                                </a>
                                                            </li>
                                                            <li>
                                                                <a href="about.html">
                                                                    About Us
                                                                </a>
                                                            </li>
                                                            <li>
                                                                <a href="service.html">
                                                                    Services
                                                                </a>
                                                            </li>
                                                            <li>
                                                                <a href="gallery.html">
                                                                    Gallery
                                                                </a>
                                                            </li>
                                                            <li>
                                                                <a href="contact.html">
                                                                    Contact
                                                                </a>
                                                            </li>
                                                        \3'''
    
    # Replace Services
    pattern2 = r'(<div class="widget-head">\s*<h3>Services</h3>\s*</div>\s*<ul class="gt-list-area">)[\s\S]*?(</ul>)'
    repl2 = r'''\1
                                                            <li>
                                                                <a href="service.html">
                                                                    Skin Diseases
                                                                </a>
                                                            </li>
                                                            <li>
                                                                <a href="service.html">
                                                                    Respiratory Issues
                                                                </a>
                                                            </li>
                                                            <li>
                                                                <a href="service.html">
                                                                    Digestive Disorders
                                                                </a>
                                                            </li>
                                                            <li>
                                                                <a href="service.html">
                                                                    Hair Fall Treatment
                                                                </a>
                                                            </li>
                                                            <li>
                                                                <a href="service.html">
                                                                    Joint Pain
                                                                </a>
                                                            </li>
                                                            <li>
                                                                <a href="service.html" style="color: var(--theme); font-weight: 500;">
                                                                    View More <i class="fa-solid fa-arrow-right" style="font-size: 14px; margin-left: 2px;"></i>
                                                                </a>
                                                            </li>
                                                        \2'''

    content = re.sub(pattern1, repl1, content)
    content = re.sub(pattern2, repl2, content)

    with open(filepath, 'w') as f:
        f.write(content)

print("Updated footer links in all HTML files.")
