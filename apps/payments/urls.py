from rest_framework.routers import DefaultRouter
from .views import InvoiceViewSet, PaymentViewSet, DebtSnapshotViewSet

router = DefaultRouter()
router.register(r'invoices', InvoiceViewSet, basename='invoice')
router.register(r'payments', PaymentViewSet, basename='payment')
router.register(r'debts', DebtSnapshotViewSet, basename='debtsnapshot')
urlpatterns = router.urls
