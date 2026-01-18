from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_transaction, name='add_transaction'),
    path('transaction/edit/<int:pk>/', views.edit_transaction, name='edit_transaction'),
    path('transaction/delete/<int:pk>/', views.delete_transaction, name='delete_transaction'),
    path('debts-loans/', views.manage_debts_loans, name='manage_debts_loans'),
    path('debt-loan/edit/<int:pk>/', views.edit_debt_loan, name='edit_debt_loan'),
    path('debt-loan/delete/<int:pk>/', views.delete_debt_loan, name='delete_debt_loan'),
    path('debt-loan/settle/<int:pk>/', views.settle_debt_loan, name='settle_debt_loan'),
]