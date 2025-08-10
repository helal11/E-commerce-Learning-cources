from django.shortcuts import render

# Create your views here.
def index(request):
    context={"page_title":"Home"}
    return render(request, 'core/home.html',context)
def about(request):
    return render(request, 'core/about.html')

def contact(request):
    return render(request, 'core/contact.html')

def enroll(request):
    return render(request, 'core/enroll.html')

def blog(request):
    return render(request, 'core/blog.html')

def courses(request):
    return render(request, 'core/courses.html')
def instructors(request):
    return render(request, 'core/instructors.html')
def pricing(request):
    return render(request, 'core/pricing.html')