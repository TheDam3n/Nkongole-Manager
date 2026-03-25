from django import forms
from .models import Borrower, Loan, Payment
from django.utils import timezone
from decimal import Decimal

# ----------------------
# Borrower Form
# ----------------------
class BorrowerForm(forms.ModelForm):
    class Meta:
        model = Borrower
        fields = ['name', 'phone_number', 'company', 'referred_by_borrower', 'referred_by_external']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Full Name'}),
            'phone_number': forms.TextInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Phone Number'}),
            'company': forms.TextInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Company (optional)'}),
            'referred_by_borrower': forms.Select(attrs={'class': 'border rounded p-2 w-full'}),
            'referred_by_external': forms.TextInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'External Referral (optional)'}),
        }

# ----------------------
# Loan Form
# ----------------------
class LoanForm(forms.ModelForm):
    class Meta:
        model = Loan
        fields = ['borrower', 'loan_amount', 'date_given', 'date_due', 'interest_rate']
        widgets = {
            'borrower': forms.Select(attrs={'class': 'border rounded p-2 w-full'}),
            'loan_amount': forms.NumberInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Loan Amount'}),
            'date_given': forms.DateInput(attrs={'class': 'border rounded p-2 w-full', 'type': 'date'}),
            'date_due': forms.DateInput(attrs={'class': 'border rounded p-2 w-full', 'type': 'date'}),
            'interest_rate': forms.NumberInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Interest %'}),
        }

    # Optional: enforce default date_given if empty
    def clean_date_given(self):
        date_given = self.cleaned_data.get('date_given')
        if not date_given:
            date_given = timezone.now().date()
        return date_given

# ----------------------
# Payment Form
# ----------------------
class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['loan', 'payment_amount', 'date_of_payment', 'comment', 'payment_type']
        widgets = {
            'loan': forms.Select(attrs={'class': 'border rounded p-2 w-full'}),
            'payment_amount': forms.NumberInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Amount Paid'}),
            'date_of_payment': forms.DateInput(attrs={'class': 'border rounded p-2 w-full', 'type': 'date'}),
            'comment': forms.TextInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Optional comment'}),
            'payment_type': forms.Select(attrs={'class': 'border rounded p-2 w-full'}),
        }

    # Extra validation: enforce positive payment
    def clean_payment_amount(self):
        amount = self.cleaned_data.get('payment_amount')
        if amount <= Decimal("0.00"):
            raise forms.ValidationError("Payment must be greater than 0")
        return amount