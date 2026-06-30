from django.db import models


class Form (models.Model):
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)

    email = models.EmailField()
    phone_no = models.IntegerField()
    message = models.TextField()
    image = models.ImageField(upload_to='slider_images/')

    def __init__(self):
        return self.first_name





