from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns=[
 path("",views.dashboard,name="dashboard"),
 path("entrar/",auth_views.LoginView.as_view(template_name="registration/login.html"),name="login"),
 path("sair/",auth_views.LogoutView.as_view(),name="logout"),
 path("cadastro/",views.signup,name="signup"),
 path("quadro-de-quartos/",views.room_board,name="room_board"),
 path("<str:kind>/",views.listing,name="listing"),
 path("<str:kind>/novo/",views.create,name="create"),
 path("<str:kind>/<int:pk>/editar/",views.update,name="update"),
 path("<str:kind>/<int:pk>/excluir/",views.delete,name="delete"),
]
