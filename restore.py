import urllib.request
import os

files = ['about.html', 'service.html', 'faq.html', 'appointment.html', 'gallery.html', 'contact.html']
base_url = 'http://ex-coders.com/html/medixen/'
directory = '/Applications/XAMPP/xamppfiles/htdocs/clinic-homio'

for f in files:
    url = base_url + f
    dest = os.path.join(directory, f)
    try:
        urllib.request.urlretrieve(url, dest)
        print(f"Downloaded {f}")
    except Exception as e:
        print(f"Failed to download {f}: {e}")
