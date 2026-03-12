from django.urls import path
from . import views

app_name = 'cars'

urlpatterns = [
    # ── List & Search ──────────────────────
    path('', views.car_list, name='car_list'),

    # ── Detail ─────────────────────────────
    path('<int:pk>/', views.car_detail, name='car_detail'),

    # ── Create ─────────────────────────────
    path('add/', views.car_create, name='car_create'),

    # ── Update ─────────────────────────────
    path('<int:pk>/edit/', views.car_update, name='car_update'),

    # ── Delete ─────────────────────────────
    path('<int:pk>/delete/', views.car_delete, name='car_delete'),

    # ── Filter by Brand ────────────────────
    path('brand/<str:brand>/', views.cars_by_brand, name='cars_by_brand'),
]
