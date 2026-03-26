from django.db import models

# makemigrations - To create migration file after creating model
# migrate - To apply the migration file to database
# Create your models here.
 
class Contact(models.Model):
    name = models.CharField(max_length=122)
    email = models.CharField(max_length=122)
    phone = models.CharField(max_length=12)
    desc = models.TextField()
    date = models.DateField()

    def __str__(self):
        return self.name