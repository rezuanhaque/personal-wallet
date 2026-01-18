from django.db import models
#from django.utils import timezone
from django.contrib.auth.models import User

class BankAccount(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    bank_name = models.CharField(max_length=100)
    account_number = models.CharField(max_length=50)
    balance = models.DecimalField(max_digits=20, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.bank_name} ({self.user.username})"

class Transaction(models.Model):
    TRANSACTION_TYPE_CHOICES = (
        ('income', 'Income'),
        ('expense', 'Expense'),
    )
    
    PAYMENT_METHOD_CHOICES = (
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('bank', 'Bank'),
        ('bkash', 'bKash'),
        ('rocket', 'Rocket'),
        ('nagad', 'Nagad'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE,default=None)
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    transaction_type = models.CharField(max_length=7, choices=TRANSACTION_TYPE_CHOICES)
    date = models.DateField()
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    bank_account = models.ForeignKey(BankAccount, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.description} - {self.amount}"
    
class DebtLoan(models.Model):
    DEBT_LOAN_CHOICES = (
        ('debt', 'Debt (I Owe)'),
        ('loan', 'Loan (I am Owed)'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    person_name = models.CharField(max_length=100)
    transaction_type = models.CharField(max_length=6, choices=DEBT_LOAN_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=255, blank=True, null=True)
    due_date = models.DateField(default=None)
    is_settled = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.person_name} - {self.description} - {self.get_transaction_type_display()} - {self.amount}"