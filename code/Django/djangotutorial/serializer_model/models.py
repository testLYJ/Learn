from django.db import models

# Create your models here.
class Article(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    author = models.CharField(max_length=100)
    published_date = models.DateTimeField(auto_now_add=True)

    # 用于定义模型实例的字符串表示。
    # 如果没有定义 __str__ 方法，Django 默认会返回类似 <Article object (1)> 的字符串，这在有多个实例时很难区分。
    def __str__(self):
        return self.title
