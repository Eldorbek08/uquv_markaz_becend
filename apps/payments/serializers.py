from rest_framework import serializers
from .models import Invoice, Payment, DebtSnapshot

class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = "__all__"

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = "__all__"

class DebtSnapshotSerializer(serializers.ModelSerializer):
    class Meta:
        model = DebtSnapshot
        fields = "__all__"
