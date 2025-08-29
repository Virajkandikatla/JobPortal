from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from Home.models import UserContactRequest, UserJobApplication

# Home and About are accessible without login
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

# Custom function to show alert on login page
def custom_login_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, "You must log in to access this page.")
            return redirect('/auth/login/')
        return view_func(request, *args, **kwargs)
    return wrapper

# Apply the custom decorator to restricted pages
@custom_login_required
def companies(request):
    return render(request, 'companies.html')

@custom_login_required
def questions(request):
    return render(request, 'questions.html')

@custom_login_required
def applicant(request):
    applications = UserJobApplication.objects.all()
    return render(request, 'applicant-list.html', {'applications': applications})

def Contact(request):
    if request.method == "POST":  
        name = request.POST.get("name")
        email = request.POST.get("email")
        number = request.POST.get("number")
        message = request.POST.get("message")
        myquery = UserContactRequest(name=name, email=email, number=number, message=message)
        myquery.save()
        messages.info(request, 'Admin will reply as soon as possible....')
    return render(request, "contact.html")

def profile(request):
    user_profile = request.user
    return render(request, "profile.html", {'user_profile': user_profile})

@custom_login_required
def jobs(request):
    return render(request, 'jobs.html')

@custom_login_required
def apply(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        linkedin = request.POST.get('linkedin')
        resume = request.FILES.get('resume')
        cover_letter = request.POST.get('letter')
        company = request.GET.get('company')
        location = request.GET.get('location')
        job_type = request.GET.get('job_type')
        description = request.GET.get('description')

        UserJobApplication.objects.create(
            name=name, email=email, phone=phone, linkedin=linkedin,
            resume=resume, cover_letter=cover_letter, company=company,
            location=location, job_type=job_type, description=description
        )

        messages.success(request, 'Your application has been submitted successfully!')
        return redirect('apply')

    return render(request, 'job-apply.html')

def notifications(request):
    return render(request, 'notification.html')