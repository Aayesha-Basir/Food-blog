# posts/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                    # Home page
    path('blog/', views.blog_list, name='blog'),          # Blog list page
    path('about/', views.about, name='about'),          # about list page
    path('post/<int:pk>/', views.post_detail, name='post_detail'),  # Detail page
]