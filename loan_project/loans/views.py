from django.shortcuts import redirect, render, get_object_or_404
from .models import Borrower, Loan, Payment
from .forms import BorrowerForm, LoanForm, PaymentForm
from django.db.models import Sum
from django.utils import timezone


# Dashboard
def dashboard(request):
    loans = Loan.objects.all()
    total_loans = loans.count()
    total_outstanding = sum([loan.balance for loan in loans])
    total_overdue = sum([loan.balance for loan in loans if loan.computed_status == "overdue"])
    
    context = {
        "loans": loans,
        "total_loans": total_loans ,
        "total_outstanding": total_outstanding,
        "total_overdue": total_overdue,
    }
    return render(request, "dashboard.html", context)


# Borrower Views
def borrower_list(request):
    borrowers = Borrower.objects.all()
    return render(request, "borrower_list.html", {"borrowers": borrowers})


def borrower_detail(request, pk):
    borrower = get_object_or_404(Borrower, pk=pk)
    loans = borrower.loan_set.all()
    return render(request, "borrower_detail.html", {
        "borrower": borrower,
        "loans": loans,
    })

def borrower_add(request):
    if request.method == "POST":
        form = BorrowerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("borrower_list")
    else:
        form = BorrowerForm()
    return render(request, "borrower_add.html", {"form": form})


# Loan Views
def loan_detail(request, pk):
    loan = get_object_or_404(Loan, pk=pk)
    payments = loan.payments.all().order_by("-date_of_payment")
    return render(request, "loan_detail.html", {
        "loan": loan,
        "payments": payments,
    })

def loan_add(request, borrower_id):
    borrower = get_object_or_404(Borrower, pk=borrower_id)
    if request.method == "POST":
        form = LoanForm(request.POST)
        if form.is_valid():
            loan = form.save(commit=False)
            loan.borrower = borrower
            loan.save()
            return redirect("borrower_detail", pk=borrower.id)
    else:
        form = LoanForm()
    return render(request, "loan_add.html", {"form": form, "borrower": borrower})
    
# ---------- Payment Views ----------
def payment_add(request, loan_id):
    loan = get_object_or_404(Loan, pk=loan_id)
    if request.method == "POST":
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.loan = loan
            payment.save()
            return redirect("loan_detail", pk=loan.id)
    else:
        form = PaymentForm()
    return render(request, "payment_add.html", {"form": form, "loan": loan})   