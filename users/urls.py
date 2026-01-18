from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('banks/', views.manage_bank_accounts_view, name='manage_bank_accounts'),
    path('banks/edit/<int:pk>/', views.edit_bank_account_view, name='edit_bank_account'),
    path('banks/delete/<int:pk>/', views.delete_bank_account_view, name='delete_bank_account'),
]