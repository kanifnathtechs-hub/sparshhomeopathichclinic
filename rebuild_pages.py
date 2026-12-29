import os
import re

dir_path = '/Applications/XAMPP/xamppfiles/htdocs/clinic-homio'
index_file = os.path.join(dir_path, 'https://www.sparshhomeopathic.com/')

with open(index_file, 'r', encoding='utf-8') as f:
    index_content = f.read()

def get_section(name_class, content):
    pattern = rf'(<section class="{name_class}".*?</section>)'
    match = re.search(pattern, content, re.DOTALL)
    if match:
        return match.group(1)
    # try matching start of class
    pattern = rf'(<section class="{name_class}[^"]*".*?</section>)'
    match = re.search(pattern, content, re.DOTALL)
    return match.group(1) if match else ""

# Extract sections from https://www.sparshhomeopathic.com/
about_sec = get_section('about-section-2', index_content)
service_sec = get_section('service-section-three', index_content)
feature_sec = get_section('feature-section-three', index_content)
team_sec = get_section('team-section', index_content)
testimonial_sec = get_section('testimonial-section testimonial-section-two client-testimonial', index_content)
faq_sec = get_section('faq-section-three', index_content)

print(f"Extracted About: {bool(about_sec)}")
print(f"Extracted Service: {bool(service_sec)}")
print(f"Extracted Feature: {bool(feature_sec)}")
print(f"Extracted Team: {bool(team_sec)}")
print(f"Extracted Testimonial: {bool(testimonial_sec)}")
print(f"Extracted FAQ: {bool(faq_sec)}")

# Also extract the breadcrumb wrapper which is usually the first thing in smooth-content
def get_breadcrumb(content):
    match = re.search(r'(<!-- Breadcrumb Section Start -->.*?</div>\s*</div>)', content, re.DOTALL)
    return match.group(1) if match else ""

# And we need a way to replace everything inside smooth-content except Breadcrumb, and for specific pages, their unique sections.
def rebuild_page(filename, sections_to_add, keep_unique_pattern=None):
    file_path = os.path.join(dir_path, filename)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    breadcrumb = get_breadcrumb(content)
    
    unique_sec = ""
    if keep_unique_pattern:
        match = re.search(keep_unique_pattern, content, re.DOTALL)
        if match:
            unique_sec = match.group(1)

    # We want to replace everything between breadcrumb end and <!-- Footer Section Start -->
    # Actually, let's just find the Breadcrumb, then the Footer, and replace what's in between.
    
    start_marker = "<!-- Breadcrumb Section Start -->"
    end_marker = "<!-- Footer Section Start -->"
    
    start_idx = content.find(start_marker)
    end_idx = content.find(end_marker)
    
    if start_idx != -1 and end_idx != -1:
        # Find the end of the breadcrumb div
        # A bit risky, let's use the extracted breadcrumb string
        if breadcrumb:
            bc_end_idx = content.find(breadcrumb) + len(breadcrumb)
            
            new_content_block = "\n\n"
            if unique_sec and "gallery-section" in keep_unique_pattern:
                new_content_block += unique_sec + "\n\n"
            elif unique_sec and "contact" in keep_unique_pattern:
                 new_content_block += unique_sec + "\n\n"
            elif unique_sec and "book-appointment" in keep_unique_pattern:
                 new_content_block += unique_sec + "\n\n"
            
            for sec in sections_to_add:
                new_content_block += sec + "\n\n"
                
            new_html = content[:bc_end_idx] + new_content_block + content[end_idx:]
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(new_html)
            print(f"Rebuilt {filename}")
        else:
            print(f"Failed to find breadcrumb in {filename}")

rebuild_page('about.html', [about_sec, team_sec, testimonial_sec])
rebuild_page('service.html', [service_sec, feature_sec, testimonial_sec])
rebuild_page('faq.html', [faq_sec, feature_sec, team_sec])
rebuild_page('appointment.html', [service_sec, testimonial_sec], r'(<!-- Book Appointment Section Start -->.*?</section>)')
# Gallery unique section is a div, not a section tag. Let's find it.
rebuild_page('gallery.html', [feature_sec, testimonial_sec], r'(<!-- Gallery Section Start -->.*?</div>\s*</div>\s*</div>\s*</div>)')

# For contact, we have two sections: contact-info-section and contact-section-page
rebuild_page('contact.html', [faq_sec], r'(<!-- Contact Info Section Start -->.*?</section>\s*<!-- Contact Section Start -->.*?</section>)')

