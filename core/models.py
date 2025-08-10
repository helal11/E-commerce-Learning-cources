from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=50,unique=True)


    def __str__(self):
        return self.name
    

class Cources(models.Model):
    Level_choices=(
        ('Beginner','Beginner'),
        ('Intermediate','Intermediate'),
        ('Advance','Advance'),
    )
    cat=models.ForeignKey(Category,on_delete=models.SET_NULL,null=True)
    title=models.CharField(max_length=200)
    description=models.TextField()
    level=models.CharField(max_length=20,choices=Level_choices)
    price=models.DecimalField(max_digits=10,decimal_places=2,default=0.0)
    duration=models.PositiveBigIntegerField(help_text='Duration in huhours')
    featured=models.BooleanField(default=False)
    image=models.ImageField(upload_to='cources',null=True,blank=True)

    def __str__(self):
        return f'{self.title}'
       

