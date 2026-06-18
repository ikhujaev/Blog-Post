from django.core.paginator import Paginator
from django.shortcuts import render,get_object_or_404,redirect
from .forms import *
from .models import *
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
def post_view(request):
    q = request.GET.get('q')

    posts = Post.objects.filter(is_published=True).order_by('-date_posted')

    if q:
        posts = posts.filter(title__icontains=q)

    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'post.html', {
        'page_obj': page_obj,
        'q': q,
        'posts': posts,
    })


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)

    form = CommentForm()

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()

            return redirect('post_detail', pk=post.pk)

    context = {
        'post_detail': post,
        'form': form,
    }
    return render(request, 'post_detail.html', context)

def add_post_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST,request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()

            return redirect(post_view)
    else:
        form = PostForm()
    return render(request,'add_post.html',{'form':form})

def about_view(request):
    return render(request,'about.html')

def contact_view(request):
    return render(request,'contact.html')


def add_category_view(request):
    if request.method=='POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(post_view)
    else:
        form = CategoryForm()
    return render(request,'add_category.html',{'form':form})

def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(
                request,
                f'Account {user.username} created successfully'
            )
            return redirect('login')
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})
def user_login_view(request):
    if request.method == 'POST':
        form = LoginForm(request,data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Account {username} logged in')
                return redirect('post_view')
            else:
                messages.error(request, 'Invalid Credentials')
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')

def comment_view(request):
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(post_view)
    else:
        form = CommentForm()
    return render(request,'post_detail.html',{'form':form})

def edit_post(request,pk):
    post=get_object_or_404(Post,pk=pk)
    if post.author!=request.user:
        return redirect('post_detail',pk=post.pk)
    if request.method=='POST':
        form=PostForm(request.POST,instance=post)
        if form.is_valid():
            post.author = request.user
            form.save()
            return redirect('post_detail',pk=post.pk)
    else:
        form=PostForm(instance=post)
    return render(request,'edit_post.html',{'form':form,'post':post})

def delete_post(request,pk):
    post = get_object_or_404(Post,pk=pk)
    post.author = request.user
    post.delete()
    return redirect('')
