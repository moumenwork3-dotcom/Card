# Moumen Ahmed – Digital Business Card

## النشر على GitHub Pages
1. أنشئ حساباً على github.com ثم Repository عاماً (Public) باسم `card`.
2. Add file ← Upload files، وارفع كل الملفات (وليس مجلد ZIP) ثم Commit.
3. Settings ← Pages ← Source: Deploy from a branch ← main / root ← Save.
4. بعد دقائق يظهر الرابط: `https://USERNAME.github.io/card/`
5. افتحه من الهاتف وجرّب الأزرار الأربعة.

## QR والتوقيع (بعد ظهور الرابط)
    pip install qrcode[pil] opencv-python-headless
    python make_assets.py https://USERNAME.github.io/card/

## التحديث
- البيانات والشعار: `CONFIG` في script.js، ثم عدّل contact.vcf بنفس القيم.
- الألوان: أول سطور style.css.
- لا تغيّر اسم المستخدم أو اسم الـRepository حتى يظل الـQR يعمل.

## Outlook
File ← Options ← Mail ← Signatures ← New ← أيقونة إدراج صورة ← Email_Signature.png
