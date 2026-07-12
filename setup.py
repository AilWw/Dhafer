"""
سكريبت الإعداد التلقائي لموقع IGC
قم بتشغيله بعد تثبيت المتطلبات:
    python setup.py
"""
import os
import sys
import subprocess

def run(cmd):
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"خطأ في تنفيذ: {cmd}")
        sys.exit(1)

print("=" * 50)
print("  إعداد موقع شركة اي جي سي للمقاولات")
print("=" * 50)

print("\n[1] تطبيق قاعدة البيانات...")
run("python manage.py migrate")

print("\n[2] إنشاء مستخدم المدير...")
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'igcco_clone.settings')
import django
django.setup()

from django.contrib.auth.models import User
from core.models import SiteSettings

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@igcco.net', 'admin123')
    print("   ✓ تم إنشاء المدير: admin / admin123")
else:
    print("   ✓ المدير موجود بالفعل")

if not SiteSettings.objects.exists():
    SiteSettings.objects.create(
        site_name='شركة اي جي سي للمقاولات',
        phone1='0554564044',
        phone2='0554565001',
        email='info@igcco.net',
        address='الرياض حي الصحافة شارع الملك عبدالعزيز',
        whatsapp_number='0554564044',
        facebook_url='https://facebook.com',
        twitter_url='https://twitter.com',
        instagram_url='https://instagram.com',
        snapchat_url='https://snapchat.com',
        about_title='شركة اي جي سي للمقاولات',
        about_text='شركة اي جي سي للمقاولات، إحدى الشركات الرائدة في مجال المقاولات العامة في المملكة العربية السعودية.',
        vision_text='نتطلع إلى تحقيق مكانة رائدة محليًا وعالميًا في مجال المقاولات العامة.',
        mission_text='نسعى إلى تحقيق رضا العملاء وكسب رضاهم وثقتهم.',
        manager_word='إنّ التحوّلات الاجتماعية والاقتصادية التي تشهدها المملكة العربية السعودية في إطار رؤية 2030 تحدث نموًّا استثنائيًا.',
        years_of_experience=10,
    )
    print("   ✓ تم إنشاء إعدادات الموقع الافتراضية")
else:
    print("   ✓ الإعدادات موجودة بالفعل")

print("\n" + "=" * 50)
print("  تم الإعداد بنجاح!")
print("=" * 50)
print("\nلتشغيل الموقع:")
print("   python manage.py runserver")
print("\nلوحة الإدارة:")
print("   http://127.0.0.1:8000/admin/")
print("   المستخدم: admin")
print("   كلمة المرور: admin123")
print("=" * 50)
