from django.shortcuts import render, redirect
from django.contrib import messages
from .models import SiteSettings, Slider, Project, News, JobApplication, ContactMessage

def get_site_settings():
    settings = SiteSettings.objects.first()
    if not settings:
        settings = SiteSettings.objects.create()
    return settings

def home(request):
    context = {
        'settings': get_site_settings(),
        'sliders': Slider.objects.filter(is_active=True),
        'projects': Project.objects.all()[:6],
        'news': News.objects.all()[:3],
    }
    return render(request, 'core/home.html', context)

def about(request):
    context = {
        'settings': get_site_settings(),
    }
    return render(request, 'core/about.html', context)

def projects(request):
    context = {
        'settings': get_site_settings(),
        'projects': Project.objects.all(),
    }
    return render(request, 'core/projects.html', context)

def news(request):
    context = {
        'settings': get_site_settings(),
        'news': News.objects.all(),
    }
    return render(request, 'core/news.html', context)

def jobs(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        cv = request.FILES.get('cv')
        
        JobApplication.objects.create(
            name=name, email=email, phone=phone, 
            subject=subject, message=message, cv=cv
        )
        messages.success(request, 'تم إرسال طلب التوظيف بنجاح. سنتواصل معك قريباً.')
        return redirect('jobs')
        
    context = {
        'settings': get_site_settings(),
    }
    return render(request, 'core/jobs.html', context)

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        ContactMessage.objects.create(
            name=name, email=email, 
            subject=subject, message=message
        )
        messages.success(request, 'تم إرسال رسالتك بنجاح. شكراً لتواصلك معنا.')
        return redirect('contact')
        
    context = {
        'settings': get_site_settings(),
    }
    return render(request, 'core/contact.html', context)
