#!/bin/bash
BASE_URL="http://ex-coders.com/html/medixen"
DIR="/Applications/XAMPP/xamppfiles/htdocs/clinic-homio"

for f in about.html service.html faq.html appointment.html gallery.html contact.html; do
    echo "Downloading $f..."
    curl -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64)" -sL "$BASE_URL/$f" -o "$DIR/$f"
done
