from rest_framework.viewsets import ModelViewSet
from .models import Expense
from .serializers import ExpenseSerializer
from django.http import JsonResponse

# 🔥 UPDATED ML IMPORTS
from .ml_model import (
    predict_expense,
    analyze_trend,
    suggest_budget,
    check_overspending,
    auto_categorize
)

# 🔹 Django imports
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required


# =========================
# 🔹 HOME PAGE
# =========================
def home_view(request):
    return render(request, 'index.html')


# =========================
# 🔹 API VIEWSET
# =========================
class ExpenseViewSet(ModelViewSet):
    serializer_class = ExpenseSerializer

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)


# =========================
# 🔹 AI Prediction API
# =========================
@login_required
def predict(request):
    expenses = Expense.objects.filter(user=request.user)
    predicted_value = predict_expense(list(expenses))
    return JsonResponse({'predicted_expense': predicted_value})


# =========================
# 🔹 AUTHENTICATION
# =========================
def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        User.objects.create_user(username=username, password=password)
        return redirect('/login/')
    return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('/dashboard/')
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password'})

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('/login/')


# =========================
# 🔹 DASHBOARD (AI ENABLED 🚀)
# =========================
@login_required
def dashboard_view(request):
    expenses = Expense.objects.filter(user=request.user)
    expense_list = list(expenses)

    total = sum(e.amount for e in expense_list)
    prediction = predict_expense(expense_list)
    trend = analyze_trend(expense_list)
    budget = suggest_budget(expense_list)
    alert = check_overspending(expense_list)

    return render(request, 'dashboard.html', {
        'total': total,
        'prediction': prediction,
        'trend': trend,
        'budget': budget,
        'alert': alert
    })


# =========================
# 🔹 TRANSACTIONS (AUTO AI CATEGORY 🤖)
# =========================
@login_required
def transactions_view(request):
    if request.method == "POST":
        title = request.POST['title']
        amount = request.POST['amount']

        # 🔥 AUTO CATEGORY USING AI
        category = auto_categorize(title)

        Expense.objects.create(
            user=request.user,
            title=title,
            amount=amount,
            category=category
        )

    expenses = Expense.objects.filter(user=request.user)
    return render(request, 'transactions.html', {'expenses': expenses})


# =========================
# 🔹 DELETE TRANSACTION
# =========================
@login_required
def delete_transaction(request, id):
    expense = get_object_or_404(Expense, id=id, user=request.user)
    expense.delete()
    return redirect('/transactions/')


# =========================
# 🔹 SETTINGS
# =========================
@login_required
def settings_view(request):
    return render(request, 'settings.html')