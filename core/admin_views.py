from django.views.generic import TemplateView
from django.db.models import Sum, F
from django.db.models.functions import TruncDate
from django.contrib.admin.views.decorators import staff_member_required
from django.utils.decorators import method_decorator
from orders.models import Order
from products.models import Product

@method_decorator(staff_member_required, name='dispatch')
class AdminDashboardView(TemplateView):
    template_name = 'admin/cockpit.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Sales Overview (Truncated by date for Chart.js)
        # Using .filter(status='PAID') to ensure we only show real revenue
        sales_data = Order.objects.filter(status='PAID').annotate(
            date=TruncDate('created_at')
        ).values('date').annotate(
            total=Sum('total_amount')
        ).order_by('date')

        # Stock Alerts (Items where stock is at or below threshold)
        low_stock_items = Product.objects.filter(stock_quantity__lte=F('low_stock_threshold'))
        
        context['sales_data_json'] = list(sales_data)
        context['low_stock_items'] = low_stock_items
        context['total_sales'] = Order.objects.filter(status='PAID').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
        context['total_orders'] = Order.objects.count()
        context['pending_orders'] = Order.objects.filter(status='PENDING').count()

        return context
