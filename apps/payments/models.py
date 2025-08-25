from django.db import models
from apps.core.models import TimeStampedModel

class Invoice(TimeStampedModel):
    student = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='invoices')
    group = models.ForeignKey('groups.Group', on_delete=models.SET_NULL, null=True, blank=True, related_name='invoices')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, default='unpaid')
    issued_at = models.DateTimeField(auto_now_add=True)

class Payment(TimeStampedModel):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='payments')
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid_at = models.DateTimeField(auto_now_add=True)
    method = models.CharField(max_length=20, default='cash')
    note = models.CharField(max_length=255, blank=True)

class DebtSnapshot(TimeStampedModel):
    snapshot_date = models.DateField()
    student = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='debt_snapshots')
    total_debt = models.DecimalField(max_digits=10, decimal_places=2, default=0)
