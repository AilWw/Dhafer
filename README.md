# موقع شركة اي جي سي للمقاولات - IGC General Contracting

موقع ويب كامل مبني بـ Django مطابق لموقع [igcco.net](https://igcco.net) مع لوحة إدارة شاملة.

---

## متطلبات التشغيل

- Python 3.10+
- pip

---

## خطوات التثبيت

### 1. إنشاء بيئة افتراضية

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 2. تثبيت المتطلبات

```bash
pip install -r requirements.txt
```

### 3. تطبيق قاعدة البيانات

```bash
python manage.py migrate
```

### 4. إنشاء مستخدم مدير

```bash
python manage.py createsuperuser
```

أو استخدم الأمر التالي لإنشاء مدير افتراضي:

```bash
python manage.py shell -c "from django.contrib.auth.models import User; User.objects.create_superuser('admin', 'admin@example.com', 'admin123') if not User.objects.filter(username='admin').exists() else None"
```

### 5. إنشاء إعدادات الموقع الافتراضية

```bash
python manage.py shell -c "
from core.models import SiteSettings
if not SiteSettings.objects.exists():
    SiteSettings.objects.create(
        site_name='شركة اي جي سي للمقاولات',
        phone1='0554564044',
        email='info@igcco.net',
        address='الرياض حي الصحافة شارع الملك عبدالعزيز',
        whatsapp_number='0554564044',
    )
    print('Settings created')
"
```

### 6. تشغيل الخادم

```bash
python manage.py runserver
```

ثم افتح المتصفح على: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## لوحة الإدارة

الرابط: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

**بيانات الدخول الافتراضية:**
- المستخدم: `admin`
- كلمة المرور: `admin123`

> **تنبيه:** غيّر كلمة المرور فور تشغيل الموقع على الإنترنت.

---

## ما يمكن تعديله من لوحة الإدارة

| القسم | ما يمكن تعديله |
|-------|----------------|
| **إعدادات الموقع** | الشعار، الفافيكون، اسم الموقع، معلومات التواصل، روابط السوشيال ميديا، نص من نحن، الرؤية، الرسالة، كلمة المدير، الخريطة |
| **الشرائح (Slider)** | إضافة/حذف/ترتيب صور السلايدر |
| **المشاريع** | إضافة/تعديل/حذف المشاريع مع الصور والمواقع |
| **الأخبار** | إضافة/تعديل/حذف الأخبار مع الصور |
| **طلبات التوظيف** | عرض الطلبات المرسلة وتحميل السير الذاتية |
| **رسائل التواصل** | عرض الرسائل الواردة من صفحة اتصل بنا |

---

## هيكل المشروع

```
igcco_clone/
├── igcco_clone/          # إعدادات Django الرئيسية
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/                 # تطبيق Django الرئيسي
│   ├── models.py         # نماذج قاعدة البيانات
│   ├── views.py          # وظائف العرض
│   ├── admin.py          # لوحة الإدارة
│   ├── urls.py           # مسارات URL
│   ├── migrations/       # ترحيلات قاعدة البيانات
│   └── templates/core/   # قوالب HTML
│       ├── base.html     # القالب الأساسي
│       ├── home.html     # الصفحة الرئيسية
│       ├── about.html    # صفحة من نحن
│       ├── projects.html # صفحة المشاريع
│       ├── news.html     # صفحة الأخبار
│       ├── jobs.html     # صفحة التوظيف
│       └── contact.html  # صفحة اتصل بنا
├── static/               # الملفات الثابتة
│   ├── css/style.css     # التصميم الرئيسي
│   └── js/main.js        # JavaScript
├── media/                # الوسائط المرفوعة
├── requirements.txt      # متطلبات Python
└── manage.py
```

---

## التقنيات المستخدمة

- **Django 4.2** - إطار عمل Python
- **Bootstrap 5 RTL** - تصميم متجاوب
- **Font Awesome 6** - الأيقونات
- **Google Fonts (Cairo)** - خط عربي
- **SQLite** - قاعدة البيانات (يمكن تغييرها إلى PostgreSQL/MySQL)

---

## النشر على الإنترنت

لنشر الموقع على الإنترنت، قم بتعديل `settings.py`:

```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECRET_KEY = 'your-very-secret-key-here'
```

ثم جمع الملفات الثابتة:

```bash
python manage.py collectstatic
```

---

## الدعم

للمساعدة أو الاستفسار، تواصل معنا.
