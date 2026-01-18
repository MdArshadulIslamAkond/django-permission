from django.shortcuts import render
from .models import Category, Post
from blogapp.common_func import checkUserPermission 
# Create your views here.
def categories(request):
    
    
    if not checkUserPermission(request, 'can_view', '/Category'):
        return render(request, 'blogapp/no_permission.html')
    
    
    categories = Category.objects.filter(is_active=True)
    return render(request, 'blogapp/category_list.html', {'categories': categories})


def category_create(request):
    if not checkUserPermission(request, 'can_add', '/Category/create'):
        return render(request, 'blogapp/no_permission.html')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        image = request.FILES.get('image')

        category = Category(
            name=name,
            image=image,
            created_by=request.user
            )
        category.save()
        
        # Redirect to category list or show success message
        return render(request, 'blogapp/category_create.html', {'success': True})
    return render(request, 'blogapp/category_create.html')


def category_detail(request, slug):
    if not checkUserPermission(request, 'can_view', '/Category'):
        return render(request, 'blogapp/no_permission.html')
    
    
    try:
        category = Category.objects.get(slug=slug, is_active=True)
    except Category.DoesNotExist:
        return render(request, 'blogapp/category_not_found.html')
    
    
    return render(request, 'blogapp/category_detail.html', {'category': category})

def category_edit(request, slug):
    if not checkUserPermission(request, 'can_edit', '/Category/edit'):
        return render(request, 'blogapp/no_permission.html')
    
    try:
        category = Category.objects.get(slug=slug, is_active=True)
    except Category.DoesNotExist:
        return render(request, 'blogapp/category_not_found.html')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        image = request.FILES.get('image')

        category.name = name
        if image:
            category.image = image
        category.save()
        
        # Redirect to category detail or show success message
        return render(request, 'blogapp/category_edit.html', {'category': category, 'success': True})
    
    return render(request, 'blogapp/category_edit.html', {'category': category})


def post_list(request):
    if not checkUserPermission(request, 'can_view', '/Post'):
        return render(request, 'blogapp/no_permission.html')
    
    posts = Post.objects.all()
    return render(request, 'post/post_list.html', {'post_list': posts})

def post_create(request):
    if not checkUserPermission(request, 'can_add', '/Post/create'):
        return render(request, 'blogapp/no_permission.html')
    
    
    categories = Category.objects.filter(is_active=True)
    
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        image = request.FILES.get('image')
        

        post = Post(
            title=title,
            content=content,
            category=Category.objects.get(id=category_id),
            image=image,
            )
        post.save() 
        
        
    return render(request, 'post/post_create.html', {'categories': categories})
    # return render(request, 'blogapp/post_create.html')

def post_detail(request, slug):
    if not checkUserPermission(request, 'can_view', '/Post'):
        return render(request, 'blogapp/no_permission.html')
    
    
    try:
        post = Post.objects.get(slug=slug)
    except Post.DoesNotExist:
        return render(request, 'blogapp/post_not_found.html')
    
    
    return render(request, 'post/post_detail.html', {'post': post})


def post_edit(request, slug):
    if not checkUserPermission(request, 'can_edit', '/Post/edit'):
        return render(request, 'blogapp/no_permission.html')

    try:
        post = Post.objects.get(slug=slug)
    except Post.DoesNotExist:
        return render(request, 'blogapp/post_not_found.html')

    categories = Category.objects.filter(is_active=True)

    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        image = request.FILES.get('image')

        post.title = title
        post.content = content
        post.category = Category.objects.get(id=category_id)
        if image:
            post.image = image
        post.save()

        return render(request, 'post/post_edit.html', {'post': post, 'categories': categories, 'success': True})

    return render(request, 'post/post_edit.html', {'post': post, 'categories': categories})