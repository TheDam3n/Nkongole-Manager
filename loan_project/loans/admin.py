from django.contrib import admin

# Register your models here.
from .models import Borrower, Loan, Payment

@admin.register(Borrower)
class BorrowerAdmin(admin.ModelAdmin):
     search_fields = ("name", "phone_number")
     list_display = ("name", "phone_number", "date_joined")


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
     list_display = (
          "borrower",
          "loan_amount",
          "total_due",
          "total_paid",
          "balance",
          "computed_status",
          "date_due",
     )

     search_fields = ("borrower__name",)
     list_filter = ("date_due",)
     ordering = ("-date_due",)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
     list_display = ("loan", "payment_amount", "date_of_payment", "payment_type")
     list_filter = ("payment_type", "date_of_payment")
     search_fields = ("loan__borrower__name",)

