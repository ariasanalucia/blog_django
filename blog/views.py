from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm, RegistroForm


def lista_posts(request):
    posts = Post.objects.all().order_by('-fecha_creacion')
    return render(request, 'blog/lista_posts.html', {'posts': posts})


def detalle_post(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'blog/detalle_post.html', {'post': post})


@login_required
def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.autor = request.user
            post.save()
            return redirect('lista_posts')
    else:
        form = PostForm()

    return render(request, 'blog/crear_post.html', {'form': form})
@login_required
def editar_post(request, id):
    post = get_object_or_404(Post, id=id, autor=request.user)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)

        if form.is_valid():
            form.save()
            return redirect('detalle_post', id=post.id)
    else:
        form = PostForm(instance=post)

    return render(request, 'blog/editar_post.html', {'form': form})
@login_required
def eliminar_post(request, id):
    post = get_object_or_404(Post, id=id, autor=request.user)

    if request.method == 'POST':
        post.delete()
        return redirect('lista_posts')

    return render(request, 'blog/eliminar_post.html', {'post': post})

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('lista_posts')
    else:
        form = RegistroForm()

    return render(request, 'blog/registro.html', {'form': form})
@login_required
def perfil(request):
    return render(request, 'blog/perfil.html')