"""ecomprj URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.urls import path, include, re_path
from django.shortcuts import redirect
from django.conf import settings
from django.conf.urls.static import static
from core.views import home
from django.contrib.auth import views as auth_views




def shop_html_redirect(request, *args, **kwargs):
    return redirect('core:product-list')


urlpatterns = [
    path("", home, name="home"),
    path('admin/', admin.site.urls),
    path("", include("core.urls")),
    path("user/", include("userauths.urls")),
    path('useradmin/', include('useradmin.urls')),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    
]

# ✅ FIX: catch BOTH root and /products/ demo html links
urlpatterns += [
    re_path(r'^shop-.*\.html$', shop_html_redirect),
    re_path(r'^products/shop-.*\.html$', shop_html_redirect),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
