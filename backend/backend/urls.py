from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from expenses.views import (
    ExpenseViewSet,
    register_view,
    login_view,
    logout_view,
    dashboard_view,
    transactions_view,
    settings_view,
    predict,
    delete_transaction,
    home_view   # ✅ added
)

# DRF Router
router = DefaultRouter()
router.register(r'expenses', ExpenseViewSet, basename='expense')

urlpatterns = [
    path('admin/', admin.site.urls),

    # 🔥 HOME PAGE (CoinNest)
    path('', home_view),

    # API routes (moved under /api/)
    path('api/', include(router.urls)),
    path('predict/', predict),

    # Auth routes
    path('register/', register_view),
    path('login/', login_view),
    path('logout/', logout_view),

    # App pages
    path('dashboard/', dashboard_view),
    path('transactions/', transactions_view),
    path('settings/', settings_view),
    path('delete/<int:id>/', delete_transaction),
]