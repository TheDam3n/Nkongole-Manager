from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),

    # Borrowers
    path("borrowers/", views.borrower_list, name="borrowers"),
    path("borrowers/add/", views.borrower_add, name="borrower_add"),
    path("borrowers/<int:pk>/", views.borrower_detail, name="borrower_detail"),

    # Loans
    path("loans/<int:pk>/", views.loan_detail, name="loan_detail"),
    path("borrowers/<int:borrower_id>/loans/add/", views.loan_add, name="loan_add"),

    # Payments
    path("loans/<int:loan_id>/payments/add/", views.payment_add, name="payment_add"),
]