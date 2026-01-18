# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.db.models import Sum
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    transactions = Transaction.objects.filter(user=request.user)
    
    # --- Filter logic remains the same ---
    search_query = request.GET.get('q')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    selected_payment_methods = request.GET.getlist('payment_methods')
    min_amount = request.GET.get('min_amount')
    max_amount = request.GET.get('max_amount')
    
    if search_query:
        transactions = transactions.filter(description__icontains=search_query)
    if start_date:
        transactions = transactions.filter(date__gte=start_date)
    if end_date:
        transactions = transactions.filter(date__lte=end_date)
    if selected_payment_methods:
        transactions = transactions.filter(payment_method__in=selected_payment_methods)
    if min_amount:
        transactions = transactions.filter(amount__gte=min_amount)
    if max_amount:
        transactions = transactions.filter(amount__lte=max_amount)
        
    # --- Balance calculation is simplified ---
    total_income = transactions.filter(transaction_type='income').aggregate(total=Sum('amount'))['total'] or 0
    total_expenses = transactions.filter(transaction_type='expense').aggregate(total=Sum('amount'))['total'] or 0
    balance = total_income - total_expenses
    
    bank_accounts = BankAccount.objects.filter(user=request.user)
    
    context = {
        'transactions': transactions, # Pass 'transactions' again instead of 'combined_list'
        'bank_accounts': bank_accounts,
        'total_income': total_income,
        'total_expenses': total_expenses,
        'balance': balance,
        'payment_methods': Transaction.PAYMENT_METHOD_CHOICES,
        'filter_values': request.GET
    }
    return render(request, 'wallet/home.html', context)

# --- Rename this function back to add_transaction ---
@login_required
def add_transaction(request):
    if request.method == 'POST':
        # Removed the logic for handling debts/loans
        bank_account_id = request.POST.get('bank_account')
        bank_account = None
        if request.POST.get('payment_method') == 'bank' and bank_account_id:
            bank_account = get_object_or_404(BankAccount, id=bank_account_id, user=request.user)
        
        Transaction.objects.create(
            user=request.user,
            description=request.POST.get('description'),
            amount=request.POST.get('amount'),
            transaction_type=request.POST.get('transaction_type'),
            date=request.POST.get('date'),
            payment_method=request.POST.get('payment_method'),
            bank_account=bank_account
        )
    return redirect('home')

@login_required
def add_record(request):
    if request.method == 'POST':
        record_type = request.POST.get('record_type')

        if record_type in ['income', 'expense']:
            bank_account_id = request.POST.get('bank_account')
            bank_account = None
            if request.POST.get('payment_method') == 'bank' and bank_account_id:
                bank_account = get_object_or_404(BankAccount, id=bank_account_id, user=request.user)
            
            Transaction.objects.create(
                user=request.user,
                description=request.POST.get('description'),
                amount=request.POST.get('amount'),
                transaction_type=record_type,
                date=request.POST.get('date'),
                payment_method=request.POST.get('payment_method'),
                bank_account=bank_account
            )
        # elif record_type in ['debt', 'loan']:
        #     DebtLoan.objects.create(
        #         user=request.user,
        #         person_name=request.POST.get('person_name'),
        #         transaction_type=record_type,
        #         amount=request.POST.get('amount'),
        #         due_date=request.POST.get('date') # No longer optional
        #     )
    return redirect('home')

@login_required
def edit_transaction(request, pk):
    transaction = get_object_or_404(Transaction, id=pk, user=request.user)
    if request.method == 'POST':
        transaction.description = request.POST.get('description')
        transaction.amount = request.POST.get('amount')
        transaction.transaction_type = request.POST.get('transaction_type')
        transaction.date = request.POST.get('date')
        transaction.payment_method = request.POST.get('payment_method')
        bank_account_id = request.POST.get('bank_account')
        if transaction.payment_method == 'bank' and bank_account_id:
            transaction.bank_account = get_object_or_404(BankAccount, id=bank_account_id, user=request.user)
        else:
            transaction.bank_account = None
        transaction.save()
        return redirect('home')
    else:
        bank_accounts = BankAccount.objects.filter(user=request.user)
        context = {
            'transaction': transaction,
            'payment_methods': Transaction.PAYMENT_METHOD_CHOICES,
            'bank_accounts': bank_accounts
        }
        return render(request, 'wallet/edit_transaction.html', context)

@login_required
def delete_transaction(request, pk):
    transaction = get_object_or_404(Transaction, id=pk, user=request.user)
    transaction.delete()
    return redirect('home')
    
@login_required
def manage_debts_loans(request):
    debts_loans_query = DebtLoan.objects.filter(user=request.user, is_settled=False)

    search_query = request.GET.get('q')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    record_type = request.GET.get('record_type')

    if search_query:
        debts_loans_query = debts_loans_query.filter(person_name__icontains=search_query)
    if start_date:
        debts_loans_query = debts_loans_query.filter(due_date__gte=start_date)
    if end_date:
        debts_loans_query = debts_loans_query.filter(due_date__lte=end_date)
    if record_type in ['debt', 'loan']:
        debts_loans_query = debts_loans_query.filter(transaction_type=record_type)

    if request.method == 'POST':
        DebtLoan.objects.create(
            user=request.user,
           # description=request.POST.get('description'),
            person_name=request.POST.get('person_name'),
            transaction_type=request.POST.get('transaction_type'),
            amount=request.POST.get('amount'),
            description=request.POST.get('description'),
            due_date=request.POST.get('due_date') # No longer optional
        )
        return redirect('manage_debts_loans')

    debts_i_owe = debts_loans_query.filter(transaction_type='debt')
    loans_i_gave = debts_loans_query.filter(transaction_type='loan')
    
    total_debts = DebtLoan.objects.filter(user=request.user, transaction_type='debt', is_settled=False).aggregate(total=Sum('amount'))['total'] or 0
    total_loans = DebtLoan.objects.filter(user=request.user, transaction_type='loan', is_settled=False).aggregate(total=Sum('amount'))['total'] or 0

    context = {
        'debts_i_owe': debts_i_owe,
        'loans_i_gave': loans_i_gave,
        'total_debts': total_debts,
        'total_loans': total_loans,
        'filter_values': request.GET
    }
    return render(request, 'wallet/manage_debts_loans.html', context)


@login_required
def edit_debt_loan(request, pk):
    record = get_object_or_404(DebtLoan, id=pk, user=request.user)
    next_url = request.GET.get('next', 'home')

    if request.method == 'POST':
        record.description = request.POST.get('description')
        record.person_name = request.POST.get('person_name')
        record.amount = request.POST.get('amount')
        record.transaction_type = request.POST.get('transaction_type')
        record.due_date = request.POST.get('date')
        record.save()
        
        return redirect(next_url)
        
    context = {
        'record': record,
        'next_url': next_url 
    }
    return render(request, 'wallet/edit_debt_loan.html', context)


@login_required
def delete_debt_loan(request, pk):
    record = get_object_or_404(DebtLoan, id=pk, user=request.user)
    record.delete()
    return redirect('home')

@login_required
def settle_debt_loan(request, pk):
    record = get_object_or_404(DebtLoan, id=pk, user=request.user)
    record.is_settled = True
    record.save()
    return redirect('manage_debts_loans')