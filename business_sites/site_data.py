"""Go‘zallik saloni: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'beauty-salon',
 'title': 'Go‘zallik saloni',
 'category': 'Soch, tirnoq va makiyaj',
 'color': '#8e1f5a',
 'hero': 'O‘zingiz uchun bir soat. Qolganini ustalarga qo‘yib bering',
 'description': 'Soch turmagi va bo‘yash, manikyur, pedikyur, makiyaj va qosh xizmati. Qabulga oldindan yoziling.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 09:00–20:00',
 'fonts': 'family=Bodoni+Moda:ital,opsz,wght@0,6..96,500;1,6..96,500&family=Jost:wght@400;500',
 'payments': True,
 'has_script': True,
 'labels': {'catalog': 'Narxlar',
            'cta': 'Qabulga yozilish',
            'item': 'Yozilish',
            'contact': 'Qabulga yozilish',
            'contact_text': 'Xizmat, kun va vaqtni tanlang. Administrator qo‘ng‘iroq qilib, vaqtni tasdiqlaydi.',
            'catalog_text': 'Narx sochning uzunligi va tanlangan materialga qarab o‘zgarishi mumkin. Aniq narxni usta ko‘rikdan keyin aytadi.',
            'details': 'Xizmat va vaqt',
            'submit': 'Qabulga yozilish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Kelishdan oldin qo‘ng‘iroq qiling',
            'visit_text': 'Yozilgan vaqtingizdan 10 daqiqa oldin keling, choy tayyor bo‘ladi.',
            'search': 'Xizmatni qidiring...',
            'note': ''},
 'items': [('Soch turmagi', 'Yuvish, kesish va ukladka.', '150 000 so‘m', 'Soch', '1 soat'),
           ('Soch bo‘yash', 'Bir rangga bo‘yash, bo‘yoq narxi bilan.', '450 000 so‘mdan', 'Soch', '2–3 soat'),
           ('Ukladka', 'Bayram yoki uchrashuv uchun.', '120 000 so‘m', 'Soch', '45 daqiqa'),
           ('Gel-lak bilan manikyur', 'Kutikula parvarishi va bir rang.', '150 000 so‘m', 'Tirnoq', '1,5 soat'),
           ('Pedikyur', 'Apparat pedikyur va lak.', '180 000 so‘m', 'Tirnoq', '1,5 soat'),
           ('Kunduzgi makiyaj', 'Yengil, tabiiy ko‘rinish.', '200 000 so‘m', 'Yuz', '1 soat'),
           ('Kelin makiyaji va turmagi', 'Oldindan sinov uchrashuvi bilan.', '1 200 000 so‘mdan', 'Yuz', '4 soat'),
           ('Qosh shakli va bo‘yash', 'Qoshga shakl berish va xna bilan bo‘yash.', '80 000 so‘m', 'Yuz', '40 daqiqa')],
 'faq': [('Yozilmasdan kelsam bo‘ladimi?', 'Bo‘sh usta bo‘lsa, albatta. Lekin dam olish kunlari oldindan yozilish ma’qul.'),
         ('Vaqtni o‘zgartirsam bo‘ladimi?', 'Ha, kamida 3 soat oldin qo‘ng‘iroq qiling. Boshqa qulay vaqtni topamiz.'),
         ('Asboblar qanday tozalanadi?', 'Tirnoq asboblari har bir mijozdan keyin sterilizatsiya qilinadi va paketdan ochiladi.'),
         ('Kelin xizmati uchun sinov bormi?', 'Ha, to‘ydan oldin sinov uchrashuvida makiyaj va turmak kelishiladi.')]}
