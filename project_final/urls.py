"""
URL configuration for project_final project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from appfinal import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'),
    path('category/<cat>',views.category_Articles,name='category'),
    path('articles/<info>',views.Single_Articles,name='single article'),
    path('Register/',views.Register,name='register page'),
    path('Login/',views.Login,name='login page'),
    path('Logout/',views.Logout,name='logout page'),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
