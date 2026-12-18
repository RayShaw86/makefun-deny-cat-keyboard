import os
from PIL import Image, ImageDraw, ImageFont

# Deny everything: orange cat on the keyboard, innocent face, flat denial.

W = H = 1024
img = Image.new("RGB", (W, H), (245, 238, 225))
d = ImageDraw.Draw(img)

# desk
d.rectangle([0, 700, W, H], fill=(210, 180, 140))
# keyboard
d.rounded_rectangle([110, 640, 914, 900], 36, fill=(55, 58, 68))
for r in range(4):
    for c in range(12):
        x = 145 + c * 62
        y = 675 + r * 52
        d.rounded_rectangle([x, y, x + 48, y + 38], 8, fill=(225, 228, 235))
d.rounded_rectangle([330, 835, 700, 878], 10, fill=(225, 228, 235))

# cat body sitting on keyboard
orange = (232, 140, 55)
dark = (190, 105, 35)
d.ellipse([330, 430, 700, 760], fill=orange)          # body
d.ellipse([380, 230, 650, 500], fill=orange)          # head
d.polygon([(405, 280), (440, 165), (505, 255)], fill=orange)   # ears
d.polygon([(525, 255), (595, 165), (630, 280)], fill=orange)
d.polygon([(425, 260), (445, 200), (480, 248)], fill=(245, 190, 170))
d.polygon([(555, 248), (592, 200), (612, 260)], fill=(245, 190, 170))
for i in range(5):  # stripes
    x = 455 + i * 32
    d.line([x, 245, x, 290], fill=dark, width=9)
# tail curling around
d.arc([640, 560, 900, 820], start=300, end=140, fill=orange, width=46)
# paws on keys
d.ellipse([400, 700, 500, 765], fill=orange)
d.ellipse([540, 700, 640, 765], fill=orange)
# face: innocent wide eyes, small mouth
for cx in (465, 565):
    d.ellipse([cx - 34, 340, cx + 34, 408], fill=(255, 255, 255))
    d.ellipse([cx - 15, 358, cx + 15, 392], fill=(35, 35, 40))
    d.ellipse([cx - 5, 362, cx + 6, 374], fill=(255, 255, 255))
d.polygon([(505, 425), (525, 425), (515, 440)], fill=(220, 110, 120))
d.arc([485, 432, 515, 462], 0, 180, fill=(120, 70, 40), width=5)
d.arc([515, 432, 545, 462], 0, 180, fill=(120, 70, 40), width=5)
for s in (-1, 1):  # whiskers
    for i, dy in enumerate((-14, 0, 14)):
        d.line([515 + s * 55, 432 + dy, 515 + s * 175, 420 + dy * 2],
               fill=(150, 130, 110), width=4)

try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 54)
except OSError:
    font = ImageFont.load_default()
text = "I did NOT sit on your keyboard."
box = d.textbbox((0, 0), text, font=font)
tw = box[2] - box[0]
d.rounded_rectangle([(W - tw) // 2 - 28, 52, (W + tw) // 2 + 28, 140], 24,
                    fill=(255, 255, 255), outline=(180, 160, 130), width=4)
d.text(((W - tw) // 2, 70), text, font=font, fill=(45, 45, 55))

try:
    os.makedirs("/output", exist_ok=True)
    img.save("/output/denial.png")
except OSError:
    img.save("./denial.png")
print("wrote denial.png 1024x1024")
