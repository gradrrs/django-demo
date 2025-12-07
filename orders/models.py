from django.db import models

class Order(models.Model):
    order_number = models.IntegerField(primary_key=True) 
    items_text = models.TextField()
    order_date = models.DateField()                       
    delivery_date = models.DateField()                   
    pickup_address = models.CharField(max_length=100)     
    customer_name = models.CharField(max_length=100)     
    pickup_code = models.CharField(max_length=10)         
    status = models.CharField(max_length=20)             
    
    items_text = models.TextField()  
    
    def __str__(self):
        return f"Заказ {self.order_number}"