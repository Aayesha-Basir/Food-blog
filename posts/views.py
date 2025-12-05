# posts/views.py

from django.shortcuts import render, get_object_or_404
from .models import Post  # assuming your model is called Post

def home(request):
    posts = Post.objects.all().order_by('-id')[:7] 
    return render(request, 'home.html', {'posts': posts})

def blog_list(request):
    posts = Post.objects.all().order_by('-id')
    return render(request, 'blog.html', {'posts': posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'post_detail.html', {'post': post})

def about(request):
    return render(request, 'about.html', {'post': about})