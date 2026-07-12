from django.db import models

class SiteSettings(models.Model):
    site_name = models.CharField(max_length=100, default='شركة اي جي سي للمقاولات', verbose_name='اسم الموقع')
    logo = models.ImageField(upload_to='settings/', null=True, blank=True, verbose_name='الشعار')
    favicon = models.ImageField(upload_to='settings/', null=True, blank=True, verbose_name='أيقونة الموقع')
    phone1 = models.CharField(max_length=20, default='0554564044', verbose_name='الجوال 1')
    phone2 = models.CharField(max_length=20, default='0554565001', verbose_name='الجوال 2')
    email = models.EmailField(default='info@igcco.net', verbose_name='البريد الإلكتروني')
    address = models.CharField(max_length=255, default='الرياض حي الصحافة شارع الملك عبدالعزيز', verbose_name='العنوان')
    facebook_url = models.URLField(blank=True, null=True, verbose_name='رابط فيسبوك')
    twitter_url = models.URLField(blank=True, null=True, verbose_name='رابط تويتر')
    instagram_url = models.URLField(blank=True, null=True, verbose_name='رابط انستجرام')
    snapchat_url = models.URLField(blank=True, null=True, verbose_name='رابط سناب شات')
    whatsapp_number = models.CharField(max_length=20, default='0554564044', verbose_name='رقم الواتساب')
    map_iframe = models.TextField(blank=True, null=True, verbose_name='كود خريطة جوجل')
    
    # صفحة من نحن
    about_title = models.CharField(max_length=200, default='شركة اي جي سي للمقاولات', verbose_name='عنوان من نحن')
    about_text = models.TextField(blank=True, verbose_name='نص من نحن')
    vision_text = models.TextField(blank=True, verbose_name='نص الرؤية')
    mission_text = models.TextField(blank=True, verbose_name='نص الرسالة')
    manager_word = models.TextField(blank=True, verbose_name='كلمة المدير')
    years_of_experience = models.IntegerField(default=10, verbose_name='سنوات الخبرة')
    
    class Meta:
        verbose_name = 'إعدادات الموقع'
        verbose_name_plural = 'إعدادات الموقع'

    def __str__(self):
        return self.site_name

class Slider(models.Model):
    image = models.ImageField(upload_to='slider/', verbose_name='الصورة')
    order = models.IntegerField(default=0, verbose_name='الترتيب')
    is_active = models.BooleanField(default=True, verbose_name='مفعل')

    class Meta:
        ordering = ['order']
        verbose_name = 'شريحة العرض'
        verbose_name_plural = 'شرائح العرض (سلايدر)'

class Project(models.Model):
    title = models.CharField(max_length=255, verbose_name='عنوان المشروع')
    location = models.CharField(max_length=100, verbose_name='الموقع')
    image = models.ImageField(upload_to='projects/', verbose_name='الصورة')
    date_added = models.DateTimeField(auto_now_add=True, verbose_name='تاريخ الإضافة')

    class Meta:
        ordering = ['-date_added']
        verbose_name = 'مشروع'
        verbose_name_plural = 'المشاريع'

    def __str__(self):
        return self.title

class News(models.Model):
    title = models.CharField(max_length=255, verbose_name='عنوان الخبر')
    image = models.ImageField(upload_to='news/', verbose_name='الصورة')
    content = models.TextField(blank=True, null=True, verbose_name='المحتوى')
    date_added = models.DateTimeField(auto_now_add=True, verbose_name='تاريخ الإضافة')

    class Meta:
        ordering = ['-date_added']
        verbose_name = 'خبر'
        verbose_name_plural = 'الأخبار'

    def __str__(self):
        return self.title

class JobApplication(models.Model):
    name = models.CharField(max_length=100, verbose_name='الاسم')
    email = models.EmailField(verbose_name='البريد الإلكتروني')
    phone = models.CharField(max_length=20, verbose_name='الجوال')
    cv = models.FileField(upload_to='cvs/', verbose_name='السيرة الذاتية')
    subject = models.CharField(max_length=200, verbose_name='عنوان الرسالة')
    message = models.TextField(verbose_name='الرسالة')
    date_submitted = models.DateTimeField(auto_now_add=True, verbose_name='تاريخ التقديم')

    class Meta:
        ordering = ['-date_submitted']
        verbose_name = 'طلب توظيف'
        verbose_name_plural = 'طلبات التوظيف'

    def __str__(self):
        return f"{self.name} - {self.subject}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100, verbose_name='الاسم')
    email = models.EmailField(verbose_name='البريد الإلكتروني')
    subject = models.CharField(max_length=200, verbose_name='عنوان الرسالة')
    message = models.TextField(verbose_name='الرسالة')
    date_submitted = models.DateTimeField(auto_now_add=True, verbose_name='تاريخ الإرسال')

    class Meta:
        ordering = ['-date_submitted']
        verbose_name = 'رسالة تواصل'
        verbose_name_plural = 'رسائل التواصل'

    def __str__(self):
        return f"{self.name} - {self.subject}"
