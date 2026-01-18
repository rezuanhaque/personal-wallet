from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from wallet.models import BankAccount
from django.contrib import messages
from .forms import CustomUserCreationForm, CustomAuthenticationForm 

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Your account has been created successfully!')
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        # Use the custom form here
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('home')
    else:
        # And also here
        form = CustomAuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def manage_bank_accounts_view(request):
    if request.method == 'POST':
        bank_name = request.POST.get('bank_name')
        account_number = request.POST.get('account_number')
        if bank_name and account_number:
            BankAccount.objects.create(
                user=request.user,
                bank_name=bank_name,
                account_number=account_number
            )
            messages.success(request, 'Bank account added successfully!')
        return redirect('manage_bank_accounts')

    accounts = BankAccount.objects.filter(user=request.user)
    return render(request, 'users/manage_bank_accounts.html', {'accounts': accounts})

@login_required
def edit_bank_account_view(request, pk):
    account = get_object_or_404(BankAccount, id=pk, user=request.user)
    if request.method == 'POST':
        account.bank_name = request.POST.get('bank_name')
        account.account_number = request.POST.get('account_number')
        account.save()
        messages.success(request, 'Bank account updated successfully!')
        return redirect('manage_bank_accounts')
    
    # Pass the account to the template to pre-fill the form
    return render(request, 'users/edit_bank_account.html', {'account': account})

# --- ADD THIS NEW VIEW FOR DELETING ---
@login_required
def delete_bank_account_view(request, pk):
    account = get_object_or_404(BankAccount, id=pk, user=request.user)
    account.delete()
    messages.success(request, 'Bank account deleted successfully!')
    return redirect('manage_bank_accounts')