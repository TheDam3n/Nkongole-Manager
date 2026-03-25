from django.db import models, transaction
from dateutil.relativedelta import relativedelta
from django.utils import timezone
from django.db.models import Sum
from django.core.exceptions import ValidationError
from decimal import Decimal

# Create your models here.

# Borrowers Model
class Borrower(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    date_joined = models.DateField(auto_now_add=True)  #Automatically sets date when borrower is created
    company = models.CharField(max_length=100, blank=True, null=True)
    referred_by_borrower = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='referrals'
    )

    referred_by_external = models.CharField(max_length=100, blank=True, null=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.phone_number})"
    

# Loan Model
class Loan(models.Model):
        borrower = models.ForeignKey("Borrower", on_delete=models.PROTECT)
        loan_amount = models.DecimalField(max_digits=10, decimal_places=2)
        date_given = models.DateField(blank=True, null=True)
        date_due = models.DateField(blank=True, null=True)
        interest_rate = models.IntegerField(default=20)
        purpose = models.CharField(max_length=255, blank=True)
        notes = models.TextField(blank=True)
        is_active = models.BooleanField(default=True)
        created_at = models.DateTimeField(auto_now_add=True)
        updated_at = models.DateTimeField(auto_now=True)

        class Meta:
            ordering = ["-date_given"]

        
        def save(self, *args, **kwargs):
            #  If date_given is not set, set it to now
            if not self.date_given:
                 self.date_given = timezone.now().date()
        
        
             #If no due date is given, default/assume 1 month from date_given.
            if not self.date_due:
                 self.date_due = self.date_given + relativedelta(months=1)
            
            super().save(*args, **kwargs)

    #    Computed Values for Loan Status
        @property
        def total_due(self):
             interest_amount = self.loan_amount * (Decimal(self.interest_rate)/ Decimal(100))
             return self.loan_amount + interest_amount  

        @property
        def total_paid(self):
             result = self.payments.aggregate(total=Sum("payment_amount"))
             return result["total"] or Decimal("0.00")  
        
        @property
        def balance(self):
             return self.total_due - self.total_paid
        
     #    def update_status(self):
     #         today = timezone.now().date()

     #         if self.total_paid >= self.total_due:
     #              self.status = "paid"

     #         elif today > self.date_due and self.balance > 0:
     #              self.status = "overdue"

     #         else:
     #              self.status = "active"

     #         self.save(update_fields=["status"])

        @property
        def computed_status(self):
             today = timezone.now().date()

             if self.total_paid >= self.total_due:
                  return "paid"
             if self.date_due and today > self.date_due and self.balance > 0:
                  return "overdue"
             return "active"


    # String Representation
        def __str__(self):
            return f"{self.borrower} | K{self.loan_amount} | due: {self.date_due} | {self.computed_status}"
        

class Payment(models.Model):
     
     PAYMENT_TYPES = [
          ("normal payment", " Normal Payment"),
          ("adjustment", "Adjustment"),
          ("reversal", "Reversal"),
     ]
     
     loan = models.ForeignKey("Loan", on_delete=models.PROTECT, related_name="payments")
     payment_amount = models.DecimalField(max_digits=10, decimal_places=2)
     date_of_payment = models.DateField()
     comment = models.CharField(max_length=255, blank=True)
     payment_type = models.CharField(
          max_length=20,
          choices = PAYMENT_TYPES,
          default="normal payment"
     )

     is_active = models.BooleanField(default=True)
     created_at = models.DateTimeField(auto_now_add=True)
     updated_at = models.DateTimeField(auto_now=True)

     def clean(self):
        # 1. Payment must be > 0
        if self.payment_amount <= Decimal("0.00"):
             raise ValidationError({
                  "payment_amount": "Payment amount must be greater tha zero."
             })
        
        # 2. Cannot add payment to a fully paid loan
        if self.loan and self.loan.computed_status == "paid":
             raise ValidationError(
                  "This loan is already fully paid"
             )
        
        # Error Handling: Payments cannot be edited.
        if self.pk:
             raise ValidationError("Payments cannot be edited. Create another payment as an adjustment instead.")
        


     def save(self, *args, **kwargs):
        with transaction.atomic():
             self.full_clean() #runs clean() and all validations
             if not self.date_of_payment:
               self.date_of_payment = timezone.now().date()  
             super().save(*args, **kwargs)

     def __str__(self):
            return f"{self.loan} | K{self.payment_amount} | date: {self.date_of_payment} | {self.comment}"


     

             