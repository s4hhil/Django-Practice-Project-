from django.contrib import admin
from django.urls import path
from home import views

admin.site.site_header = "Kane Ice Cream Admin"
admin.site.site_title = "Kane Ice Cream Admin Portal"
admin.site.index_title = "Welcome to Kane Ice Cream Admin Portal"

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.index, name='home'),
    path("about", views.about, name='about'),
    path("services", views.services, name='services'),
    path("contact", views.contact, name='contact'),
    
]