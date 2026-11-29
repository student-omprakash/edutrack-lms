from django.db import models
from django.conf import settings
import uuid


class FeeCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class FeeInvoice(models.Model):
    STATUS_CHOICES = [
        ('Unpaid', 'Unpaid'),
        ('Paid', 'Paid in Full'),
        ('Partial', 'Partially Paid'),
    ]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='fee_invoices')
    category = models.ForeignKey(FeeCategory, on_delete=models.SET_NULL, null=True, related_name='invoices')
    title = models.CharField(max_length=200)
    invoice_number = models.CharField(max_length=50, unique=True, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='Unpaid')
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.invoice_number:
            self.invoice_number = f"INV-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    def total_paid(self):
        return sum(p.amount_paid for p in self.payments.all())

    def remaining_due(self):
        return max(0, float(self.amount) - float(self.total_paid()))

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.invoice_number} - {self.student.username} (₹{self.amount})"


class Payment(models.Model):
    PAYMENT_METHODS = [
        ('UPI', 'UPI / QR Code'),
        ('Card', 'Debit / Credit Card'),
        ('NetBanking', 'Internet Banking'),
        ('Cash', 'Cash at Cashier Desk'),
    ]
    invoice = models.ForeignKey(FeeInvoice, on_delete=models.CASCADE, related_name='payments')
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='payments')
    transaction_id = models.CharField(max_length=60, unique=True, blank=True)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS, default='UPI')
    payment_date = models.DateTimeField(auto_now_add=True)
    notes = models.CharField(max_length=255, blank=True)

    def save(self, *args, **kwargs):
        if not self.transaction_id:
            self.transaction_id = f"TXN-{uuid.uuid4().hex[:10].upper()}"
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-payment_date']

    def __str__(self):
        return f"{self.transaction_id} - ₹{self.amount_paid} ({self.payment_method})"
