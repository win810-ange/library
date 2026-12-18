from django.db import models





# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=300)


    def __str__(self):
        return self.name



class Book(models.Model):
    title = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.IntegerField()
    file_book = models.FileField(upload_to='book')
    slug = models.SlugField()


    def save(self, *args, **kwargs):
        pass

    def __str__(self):
        return self.title