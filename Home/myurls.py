from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('about',views.about,name='about'),
    path('companies',views.companies,name='companies'),
    path('questions',views.questions,name='questions'),
    path('Contact',views.Contact,name='Contact'),
    path('jobs',views.jobs,name='jobs'),
    path('applicant',views.applicant,name='applicant'),
    path('apply',views.apply,name='apply'),
    path('profile',views.profile,name='profile'),
    path('notifications',views.notifications,name='notifications'),
]