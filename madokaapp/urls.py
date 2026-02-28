from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('magicalgirls', views.MagicalGirlList.as_view(), name='magicalgirl_list'),
    path('magicalgirls/new', views.MagicalGirlCreate.as_view(), name='magicalgirl_new'),
    path('magicalgirls/<int:pk>', views.MagicalGirlDetail.as_view(), name='magicalgirl_detail'),
    path('magicalgirls/<int:pk>/edit', views.MagicalGirlUpdate.as_view(), name='magicalgirl_edit'),
    path('magicalgirls/<int:pk>/delete', views.MagicalGirlDelete.as_view(), name='magicalgirl_delete'),
    path('witches', views.WitchList.as_view(), name='witch_list'),
    path('witches/new', views.WitchCreate.as_view(), name='witch_new'),
    path('witches/<int:pk>', views.WitchDetail.as_view(), name='witch_detail'),
    path('witches/<int:pk>/edit', views.WitchUpdate.as_view(), name='witch_edit'),
    path('witches/<int:pk>/delete', views.WitchDelete.as_view(), name='witch_delete'),
    path('familiars', views.FamiliarList.as_view(), name='familiar_list'),
    path('familiars/new', views.FamiliarCreate.as_view(), name='familiar_new'),
    path('familiars/<int:pk>', views.FamiliarDetail.as_view(), name='familiar_detail'),
    path('familiars/<int:pk>/edit', views.FamiliarUpdate.as_view(), name='familiar_edit'),
    path('familiars/<int:pk>/delete', views.FamiliarDelete.as_view(), name='familiar_delete'),
    path('stats', views.stats, name='stats'),
    path('register', views.register, name='register'),
    path('login', LoginView.as_view(template_name='madokaapp/login.html', redirect_authenticated_user=True), name='login'),
    path('logout', LogoutView.as_view(), name='logout'),
]
