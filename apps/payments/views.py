from rest_framework import viewsets, permissions
from .models import Invoice, Payment, DebtSnapshot
from .serializers import InvoiceSerializer, PaymentSerializer, DebtSnapshotSerializer
from django.db.models import Sum, F

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related('student','group').all().order_by("-id")
    serializer_class = InvoiceSerializer
    permission_classes = [permissions.IsAuthenticated]

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.select_related('invoice').all().order_by("-id")
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]

class DebtSnapshotViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DebtSnapshot.objects.select_related('student').all().order_by("-snapshot_date")
    serializer_class = DebtSnapshotSerializer
    permission_classes = [permissions.IsAuthenticated]
