"""Usage: python make_assets.py https://USER.github.io/card/
Needs: pip install qrcode[pil] opencv-python-headless"""
import sys, re, qrcode, cv2
from PIL import Image, ImageDraw, ImageFont

url = sys.argv[1]
assert url.startswith("https://") and "localhost" not in url
cfg = dict(re.findall(r'^\s*(\w+):\s*"([^"]*)"', open("script.js", encoding="utf-8").read(), re.M))

q = qrcode.QRCode(error_correction=qrcode.ERROR_CORRECT_Q, box_size=30, border=4)
q.add_data(url); q.make(fit=True)
q.make_image(fill_color="#0B2545", back_color="white").save("QR_Code.png")
assert cv2.QRCodeDetector().detectAndDecode(cv2.imread("QR_Code.png"))[0] == url, "QR check failed"

def font(size, bold=False):
    for f in (["segoeuib.ttf", "DejaVuSans-Bold.ttf"] if bold else ["segoeui.ttf", "DejaVuSans.ttf"]):
        try: return ImageFont.truetype(f, size)
        except OSError: pass
    return ImageFont.load_default(size)

img = Image.new("RGB", (1200, 420), "white")
d = ImageDraw.Draw(img)
d.rectangle((0, 0, 14, 420), fill="#0B2545")
rows = [("Best Regards,", 28, False, "#5A6778", 30), (cfg["name"], 48, True, "#0B2545", 78),
        (f'{cfg["department"]} | {cfg["company"]}', 27, False, "#1565C0", 146),
        (f'Mobile: {cfg["intl"]}', 27, False, "#0B2545", 225),
        (f'Extension: {cfg["ext"]}', 27, False, "#0B2545", 275),
        (f'Email: {cfg["email"]}', 27, False, "#0B2545", 325)]
for text, size, bold, color, y in rows:
    d.text((55, y), text, font=font(size, bold), fill=color)
img.paste(Image.open("QR_Code.png").convert("RGB").resize((300, 300), Image.NEAREST), (860, 60))
img.save("Email_Signature.png", dpi=(192, 192))
print("OK", url)
