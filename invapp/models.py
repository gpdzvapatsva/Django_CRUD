from django.db import models

# Create your models here.
class Products(models.Model):
    id=models.CharField(max_length=10, primary_key=True)
    product_name=models.CharField(max_length=50)
    type=models.CharField(max_length=50)
    quantity=models.IntegerField()

    def __str__(self):
        return (f'ID : {self.id},'
                f'Product_name: {self.product_name},'
                f'Type: {self.type},'
                f'Quantity :{self.quantity}')
