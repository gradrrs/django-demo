# import_data.py - БЕЗ PANDAS:
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from products.models import Product
from orders.models import Order

# Просто создаем тестовые данные
skus = ['K1001', 'K1002', 'K1003', 'K1004', 'K1005']

for sku in skus:
    Product.objects.get_or_create(
        sku=sku,
        defaults={
            'name': f'Товар {sku}',
            'price': 100.00,
            'category': 'Канцтовары',
            'description': f'Товар артикул {sku}'
        }
    )

# Тестовый заказ
Order.objects.create(
    order_number=1,
    items_text='K1001, 5',
    order_date='2025-04-10',
    delivery_date='2025-04-15',
    pickup_address='ул. Примерная, 3',
    customer_name='Тестовый Клиент',
    pickup_code='551',
    status='completed'
)

print("Тестовые данные созданы!")