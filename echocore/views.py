from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post, Category, Comment, AnonymousProfile, AIResponse
from .forms import PostForm, CommentForm
import uuid, hashlib

def get_anon(request):
    h = hashlib.sha256(request.user.email.encode()).hexdigest()
    obj, _ = AnonymousProfile.objects.get_or_create(hash=h)
    return obj

@login_required
def post_list(request):
    posts = Post.objects.select_related('category', 'profile').all()
    return render(request, 'echocore/post_list.html', {'posts': posts})

@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.instance.profile = get_anon(request)
            form.save()
            return redirect('echocore:post_detail', pk=form.instance.pk)
    else:
        form = PostForm()
    return render(request, 'echocore/post_form.html', {'form': form})

@login_required
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.filter(parent=None)
    comment_form = CommentForm()
    return render(request, 'echocore/post_detail.html', {'post': post, 'comments': comments, 'comment_form': comment_form})

@login_required
def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('echocore:post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'echocore/post_form.html', {'form': form})

@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        post.delete()
        return redirect('echocore:post_list')
    return render(request, 'echocore/post_confirm_delete.html', {'post': post})

@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comm = form.save(commit=False)
            comm.profile = get_anon(request)
            comm.post = post
            comm.save()
            return redirect('echocore:post_detail', pk=pk)

empathy_lines = [
    "Thank you for sharing—your feelings are valid.",
    "It takes courage to speak; you're not alone.",
    "Seems heavy. One breath at a time—you’ve got this."
]

        
