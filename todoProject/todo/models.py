from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.

class todo(models.Model):

    todoType = [
        ('RG','REGULAR'),
        ('EDU','EDUCATION'),
        ('OFF','OFFICE'),
        ('GK','GENERAL KNOWLEDGE')
    ]

    taskName = models.CharField(max_length=100)
    taskDescription = models.CharField(max_length=250)
    image = models.ImageField(upload_to='todo/')
    assignedTo = models.CharField(max_length=100,default="unknown")
    taskType = models.CharField(max_length=3,choices=todoType)
    createdAt= models.DateTimeField(default=timezone.now)
    completedTo = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.taskName



class Product(models.Model):
    name =models.CharField(max_length=100)
    description = models.TextField(max_length=250)
    price = models.DecimalField(max_digits=10, decimal_places=2)    
    createdAt = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name

#One to Many Relationship

class ProductReview(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    comment = models.TextField(max_length=250)
    ratings = models.IntegerField()
    createdAt = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.user.username} has reviewed on {self.product.name}'


#Many to Many Relationship

class ProductStore(models.Model):
    product = models.ManyToManyField(Product, related_name='stores')
    storeName = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.storeName

#One to One Relationship

class ProductCertificates(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name='certificate')
    certificateNumber = models.CharField(max_length=100)
    issuedBy = models.CharField(max_length=100)
    issuedDate = models.DateTimeField(default=timezone.now)
    validUntil = models.DateTimeField()

    def __str__(self):
        return f'Certificate for {self.product.name} issued by {self.issuedBy}'


