from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),

    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),

    path('dashboard/', views.dashboard),

    path('challenge1/', views.challenge1),
    path('challenge2/', views.challenge2),
    path('challenge3/', views.challenge3),
    path('challenge4/', views.challenge4),
    path('challenge5/', views.challenge5),
    path('challenge6/', views.challenge6),
    path('challenge7/', views.challenge7),
    path('challenge8/', views.challenge8),
    path('challenge9/', views.challenge9),
    path('challenge10/', views.challenge10),
    path('challenge11/', views.challenge11),
    path('challenge12/', views.challenge12),
    path('challenge13/', views.challenge13),
    path('challenge14/', views.challenge14),
    path('challenge15/', views.challenge15),
    
    path('leaderboard/', views.leaderboard),
    path('stats/', views.stats),
    path('certificate/', views.certificate),
    path('finalboss/', views.finalboss),
    path('logout/', views.logout_view),

    path('admin-panel/', views.admin_panel),
    path('secret/', views.secret),
    path('hidden-page/', views.hidden_page),
    path('login-backup/', views.login_backup),
    path('robots.txt', views.robots),
    path('ultimate-secret/', views.ultimate_secret),
    path('api-secret/', views.api_secret),
]