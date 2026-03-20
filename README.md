# 📝 Django Contact Form & Messages Management Project by Dehkonov Jasurbek

Ushbu loyiha Django o'quv kursi doirasidagi "Contact Form bilan ishlash" bo'limi uchun yakuniy vazifa sifatida tayyorlandi. Loyihada foydalanuvchilar tomonidan yuborilgan xabarlarni qabul qilish, ma'lumotlar bazasiga saqlash va ularni jadval ko'rinishida chiqarish funksiyalari amalga oshirilgan.

## 🎯 Vazifa talablari:
1. **Asosiy sahifa (/)**: Bootstrap asosidagi aloqa formasi (Ism, Familiya, Telefon, Email, Xabar).
2. **Ma'lumotlarni saqlash**: POST so'rovi orqali kelgan ma'lumotlarni SQLite bazasiga saqlash.
3. **Yo'naltirish (Redirect)**: Forma muvaffaqiyatli yuborilgach, `/xabarlar` sahifasiga o'tish.
4. **Xabarlar jadvali (/xabarlar)**: Barcha xabarlarni №, Ism, Familiya, Telefon, Email va Xabar ustunlari bilan ko'rsatish.

## 🛠 Texnik stack:
- **Backend:** Python 3.14, Django 6.0.3
- **Frontend:** HTML5, CSS3, Bootstrap 5
- **Formalar:** Django Crispy Forms (Bootstrap 5 pack)
- **Virtual muhit:** Pipenv

## ⚙️ Loyihani o'rnatish va yurgizish (Mentorlar uchun)

Loyihani o'z kompyuteringizda tekshirib ko'rish uchun quyidagi qadamlarni bajaring:

1. **Repozitoriyani klonlash:**
   ```bash
   git clone [https://github.com/SizningUsername/loyihangiz-nomi.git](https://github.com/SizningUsername/loyihangiz-nomi.git)
   cd loyihangiz-nomi

Virtual muhitni faollashtirish va kutubxonalarni o'rnatish:

Bash
pipenv install
pipenv shell
Muhit o'zgaruvchilarini sozlash:
Loyiha papkasida .env faylini yarating va quyidagilarni yozing:

Plaintext
SECRET_KEY=django-insecure-your-secret-key-here
DEBUG=True
Ma'lumotlar bazasini tayyorlash:

Bash
python manage.py makemigrations
python manage.py migrate
Serverni ishga tushirish:

Bash
python manage.py runserver
Brauzerda http://127.0.0.1:8000/ manzilini oching.

📂 Loyiha tuzilishi
contact_project/ - Asosiy sozlamalar (settings, urls).

contact/ - Aloqa formasi va xabarlar jadvali logikasi (models, views, forms).

templates/ - HTML shablonlar (base.html, contact_form.html, contact_list.html).

static/ - Maxsus CSS dizayn fayllari.

Topshirdi: [Jasurbek Dehqonov]

Kurs: [Full stack python]


---

### Mentorlar uchun muhim eslatmalar (O'zingiz uchun):

1.  **`Pipfile` va `Pipfile.lock`**: Bu fayllar GitHub'da albatta bo'lishi kerak. Pipenv ishlatayotganingiz uchun mentorlar `pipenv install` buyrug'i bilan barcha kutubxonalarni (Crispy Forms, Dotenv va h.k.) bir zumda o'rnatib olishadi.
2.  **`SECRET_KEY`**: `.env` faylini GitHub'ga yuklamaganingiz uchun, README'da mentorga o'zining `.env` faylini yaratish kerakligini eslatib o'tdik (3-qadam).
3.  **Toza kod**: `views.py` va `models.py` fayllaringizda ortiqcha komentariyalarni o'chirib, kodni toza holatga keltiring.

Hozir ushbu README faylini GitHub'ga yuklang:
1. `git add README.md`
2. `git commit -m "README kurs talablari asosida yangilandi"`
3. `git push origin main`

Vazifani topshirishga tayyormisiz? Havolani yuborsangiz, men ham bir ko'rib berishim mumkin!   