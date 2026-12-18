from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.lista_posts, name='lista_posts'),
    path('post/<int:id>/', views.detalle_post, name='detalle_post'),
    path('post/crear/', views.crear_post, name='crear_post'),
    path('post/<int:id>/editar/', views.editar_post, name='editar_post'),
    path('post/<int:id>/eliminar/', views.eliminar_post, name='eliminar_post'),
    path('registro/', views.registro, name='registro'),
    path('login/', auth_views.LoginView.as_view(template_name='blog/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('perfil/', views.perfil, name='perfil'),
]