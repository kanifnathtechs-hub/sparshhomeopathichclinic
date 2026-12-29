import os
from PIL import Image, ImageDraw, ImageFont

def make_diabetes_graphic_1():
    width, height = 1000, 1000
    img = Image.new("RGBA", (width, height), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    
    # Gradient: Clinical blue to white
    for y in range(height):
        ratio = y / height
        r = int(220 + (255 - 220) * ratio)
        g = int(230 + (255 - 230) * ratio)
        b = int(250 + (255 - 250) * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b, 255))
        
    cx, cy = 500, 400
    r_c = 220
    
    # Shadow circle
    for offset in range(25, 0, -1):
        alpha = int((25 - offset) * 1.2)
        draw.ellipse([cx - r_c - offset, cy - r_c - offset, cx + r_c + offset, cy + r_c + offset], fill=(0, 40, 80, alpha))
        
    # White main circle
    draw.ellipse([cx - r_c, cy - r_c, cx + r_c, cy + r_c], fill="#FFFFFF", outline="#0D47A1", width=8)
    
    # Draw pancreas & blood sugar concept
    # Pancreas (yellowish/orange gland shape)
    draw.chord([cx - 80, cy - 30, cx + 120, cy + 50], start=160, end=340, fill="#FFCA28", outline="#FF8F00", width=4)
    # Texture for pancreas
    for i in range(10):
        draw.ellipse([cx - 50 + i*15, cy - 10 - (i%3)*5, cx - 40 + i*15, cy - (i%3)*5], fill="#FFB300")
        
    # Blood vessel (red tube) below
    draw.line([cx - 120, cy + 80, cx + 120, cy + 80], fill="#D32F2F", width=16)
    # Glucose/Sugar molecules (hexagons/circles in the blood)
    draw.ellipse([cx - 80, cy + 70, cx - 60, cy + 90], fill="#FFFFFF", outline="#D32F2F", width=2)
    draw.ellipse([cx - 20, cy + 70, cx, cy + 90], fill="#FFFFFF", outline="#D32F2F", width=2)
    draw.ellipse([cx + 60, cy + 70, cx + 80, cy + 90], fill="#FFFFFF", outline="#D32F2F", width=2)
    
    # Insulin markers (blue triangles/keys) pointing to glucose
    draw.polygon([cx - 50, cy + 40, cx - 40, cy + 60, cx - 60, cy + 60], fill="#1976D2")
    draw.polygon([cx + 10, cy + 40, cx + 20, cy + 60, cx, cy + 60], fill="#1976D2")
    
    font_path = "/System/Library/Fonts/Helvetica.ttc"
    if not os.path.exists(font_path):
        font_path = "/System/Library/Fonts/Supplemental/Arial.ttf"
    if not os.path.exists(font_path):
        font_path = "Arial"
        
    try:
        font_label = ImageFont.truetype(font_path, 22)
        font_title = ImageFont.truetype(font_path, 42)
        font_sub = ImageFont.truetype(font_path, 30)
    except Exception:
        font_label = ImageFont.load_default()
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        
    draw.text((cx, cy - 80), "PANCREAS & INSULIN", fill="#0D47A1", font=font_label, anchor="mm")
    draw.text((cx, cy + 130), "BLOOD GLUCOSE", fill="#B71C1C", font=font_label, anchor="mm")
    
    # Texts below circle
    draw.text((500, 710), "EXPERT DIABETES CLINIC", fill="#0D47A1", font=font_title, anchor="mm")
    draw.text((500, 770), "METABOLIC BALANCE & CARE", fill="#1565C0", font=font_sub, anchor="mm")
    draw.text((500, 825), "Natural Homeopathic Treatment", fill="#2E7D32", font=font_sub, anchor="mm")
    draw.text((500, 875), "Hadapsar, Pune", fill="#757575", font=font_sub, anchor="mm")
    
    img = img.convert("RGB")
    img.save("/Applications/XAMPP/xamppfiles/htdocs/sparsh/assets/img/expert-diabetes-clinic-in-hadapsar-pune.png", "PNG")
    print("Graphic 1 saved")

def make_diabetes_graphic_2():
    width, height = 1000, 1000
    img = Image.new("RGBA", (width, height), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    
    # Gradient: Refreshing green/blue
    for y in range(height):
        ratio = y / height
        r = int(220 + (255 - 220) * ratio)
        g = int(245 + (255 - 245) * ratio)
        b = int(235 + (255 - 235) * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b, 255))
        
    cx, cy = 500, 400
    r_c = 220
    
    # Shadow circle
    for offset in range(25, 0, -1):
        alpha = int((25 - offset) * 1.2)
        draw.ellipse([cx - r_c - offset, cy - r_c - offset, cx + r_c + offset, cy + r_c + offset], fill=(0, 60, 50, alpha))
        
    # White main circle
    draw.ellipse([cx - r_c, cy - r_c, cx + r_c, cy + r_c], fill="#FFFFFF", outline="#00796B", width=8)
    
    # Concept: Homeopathy + Lifestyle + Care
    # Central amber bottle
    draw.rectangle([cx - 30, cy - 30, cx + 30, cy + 70], fill="#A1887F", outline="#3E2723", width=4)
    draw.rectangle([cx - 15, cy - 45, cx + 15, cy - 30], fill="#795548", outline="#3E2723", width=4)
    draw.chord([cx - 20, cy - 70, cx + 20, cy - 45], start=180, end=360, fill="#424242", outline="#212121", width=4)
    
    # Left: Apple (Diet)
    draw.ellipse([cx - 110, cy, cx - 50, cy + 60], fill="#E57373", outline="#D32F2F", width=3)
    draw.line([cx - 80, cy, cx - 75, cy - 15], fill="#5D4037", width=3)
    draw.ellipse([cx - 75, cy - 15, cx - 60, cy - 5], fill="#81C784")
    
    # Right: Exercise (Activity monitor/heart rate)
    draw.ellipse([cx + 50, cy, cx + 110, cy + 60], fill="#64B5F6", outline="#1976D2", width=3)
    draw.line([cx + 60, cy + 30, cx + 75, cy + 30, cx + 80, cy + 15, cx + 85, cy + 45, cx + 90, cy + 30, cx + 100, cy + 30], fill="#FFFFFF", width=3)
    
    font_path = "/System/Library/Fonts/Helvetica.ttc"
    if not os.path.exists(font_path):
        font_path = "/System/Library/Fonts/Supplemental/Arial.ttf"
    if not os.path.exists(font_path):
        font_path = "Arial"
        
    try:
        font_label = ImageFont.truetype(font_path, 22)
        font_title = ImageFont.truetype(font_path, 42)
        font_sub = ImageFont.truetype(font_path, 30)
    except Exception:
        font_label = ImageFont.load_default()
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        
    draw.text((cx - 80, cy + 90), "DIET", fill="#C62828", font=font_label, anchor="mm")
    draw.text((cx, cy + 110), "MEDICATION", fill="#3E2723", font=font_label, anchor="mm")
    draw.text((cx + 80, cy + 90), "ACTIVITY", fill="#1565C0", font=font_label, anchor="mm")
    
    # Texts below circle
    draw.text((500, 710), "HOLISTIC DIABETES MANAGEMENT", fill="#004D40", font=font_title, anchor="mm")
    draw.text((500, 770), "COMPREHENSIVE PROTOCOLS", fill="#00796B", font=font_sub, anchor="mm")
    draw.text((500, 825), "Integrating Care with Classical Homeopathy", fill="#689F38", font=font_sub, anchor="mm")
    draw.text((500, 875), "Hadapsar, Pune", fill="#757575", font=font_sub, anchor="mm")
    
    img = img.convert("RGB")
    img.save("/Applications/XAMPP/xamppfiles/htdocs/sparsh/assets/img/about-expert-diabetes-clinic-hadapsar.png", "PNG")
    print("Graphic 2 saved")

if __name__ == '__main__':
    make_diabetes_graphic_1()
    make_diabetes_graphic_2()
