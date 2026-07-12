from django.contrib import admin
from django.utils.html import format_html
from .models import SiteSettings, Slider, Project, News, JobApplication, ContactMessage


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('معلومات الموقع الأساسية', {
            'fields': ('site_name', 'logo', 'favicon'),
            'classes': ('wide',),
        }),
        ('معلومات التواصل', {
            'fields': ('phone1', 'phone2', 'email', 'address', 'whatsapp_number'),
        }),
        ('روابط التواصل الاجتماعي', {
            'fields': ('facebook_url', 'twitter_url', 'instagram_url', 'snapchat_url'),
        }),
        ('صفحة من نحن', {
            'fields': ('about_title', 'about_text', 'vision_text', 'mission_text', 'manager_word', 'years_of_experience'),
        }),
        ('الخريطة', {
            'fields': ('map_iframe',),
        }),
    )

    def has_add_permission(self, request):
        if self.model.objects.count() >= 1:
            return False
        return super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ('id', 'preview_image', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_display_links = ('id', 'preview_image')

    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:60px; border-radius:4px;" />', obj.image.url)
        return '-'
    preview_image.short_description = 'معاينة'


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('preview_image', 'title', 'location', 'date_added')
    list_display_links = ('preview_image', 'title')
    search_fields = ('title', 'location')
    list_filter = ('location',)

    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:60px; border-radius:4px;" />', obj.image.url)
        return '-'
    preview_image.short_description = 'الصورة'


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('preview_image', 'title', 'date_added')
    list_display_links = ('preview_image', 'title')
    search_fields = ('title',)

    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:60px; border-radius:4px;" />', obj.image.url)
        return '-'
    preview_image.short_description = 'الصورة'


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'subject', 'date_submitted', 'download_cv')
    search_fields = ('name', 'email', 'phone', 'subject')
    readonly_fields = ('name', 'email', 'phone', 'cv', 'subject', 'message', 'date_submitted')
    list_filter = ('date_submitted',)

    def download_cv(self, obj):
        if obj.cv:
            return format_html('<a href="{}" target="_blank" style="color:#007bff;">تحميل السيرة</a>', obj.cv.url)
        return '-'
    download_cv.short_description = 'السيرة الذاتية'

    def has_add_permission(self, request):
        return False


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'date_submitted')
    search_fields = ('name', 'email', 'subject')
    readonly_fields = ('name', 'email', 'subject', 'message', 'date_submitted')
    list_filter = ('date_submitted',)

    def has_add_permission(self, request):
        return False


# تخصيص عناوين لوحة الإدارة
admin.site.site_header = 'إدارة ظافر ذيب اليامي  للمقاولات'
admin.site.site_title = 'لوحة التحكم - IGC'
admin.site.index_title = 'لوحة التحكم الرئيسية'
