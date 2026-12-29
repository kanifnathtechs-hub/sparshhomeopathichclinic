import re

file_path = '/Applications/XAMPP/xamppfiles/htdocs/clinic-homio/https://www.sparshhomeopathic.com/'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Desktop and Mobile Nav links based on the known text content
content = re.sub(r'<a class="nav-link" href="#">Home</a>', r'<a class="nav-link" href="https://www.sparshhomeopathic.com/">Home</a>', content)
content = re.sub(r'<a class="nav-link" href="#">About Us</a>', r'<a class="nav-link" href="about.html">About Us</a>', content)
content = re.sub(r'<a class="nav-link" href="#">Services</a>', r'<a class="nav-link" href="service.html">Services</a>', content)
content = re.sub(r'<a href="#">Faq</a>', r'<a href="faq.html">Faq</a>', content)
content = re.sub(r'<a href="#">Appointment</a>', r'<a href="appointment.html">Appointment</a>', content)
content = re.sub(r'<li><a href="#">testimonials</a></li>', r'<li><a href="gallery.html">Gallery</a></li>', content)
content = re.sub(r'<a class="nav-link" href="#">Contact</a>', r'<a class="nav-link" href="contact.html">Contact</a>', content)

# There is also an offcanvas "book appointment" link:
content = re.sub(r'<a href="#" class="news-btn">', r'<a href="appointment.html" class="news-btn">', content)

# And offcanvas and desktop logo links:
content = re.sub(r'<a href="#">\s*<img src="assets/img/logo/sparsh-logo.png"', r'<a href="https://www.sparshhomeopathic.com/">\n                                    <img src="assets/img/logo/sparsh-logo.png"', content)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Links updated in https://www.sparshhomeopathic.com/.")
