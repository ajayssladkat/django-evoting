"""todowoo URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from todo import views
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('admin/', admin.site.urls),

    # Auth
    path('signup/', views.signupuser, name='signupuser'),
    path('login/', views.loginuser, name='loginuser'),
    path('logout/', views.logoutuser, name='logoutuser'),

    path('', views.home, name='home'),
    path('from_finger_print/<str:FPM>', views.from_finger_print, name='from_finger_print'),

    # Todos
    path('', views.home, name='home'),
    path('email_verification', views.email_verification, name='email_verification'),
    path('Result/', views.Result, name='Result'),
    path('Election_page/', views.Election_page, name='Election_page'),
    path('notifications/', views.notifications, name='notifications'),
    path('registration/<str:username>/<str:pswd>/<str:fist_last_name>/<str:m_num>/<str:email>/<str:FPM>/', views.registration, name='registration'),




]



if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

