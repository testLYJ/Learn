import datetime

from django.contrib import admin
from django.db import models
from django.utils import timezone


# Create your models here.

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField('date published')

    def __str__(self):
        return self.question_text

    # @admin.display 是一个装饰器，用于自定义模型字段或方法在管理后台中的显示方式。这个装饰器提供了多种选项，
    # 可以让你更灵活地控制字段或方法的显示效果。
    # @admin.display 的参数
    # @admin.display 装饰器可以接受以下参数：
    # boolean：如果设置为 True，则将字段或方法的值显示为布尔值（通常是一个勾选框或未勾选框）。
    # ordering：指定字段或方法的排序依据。
    # description：指定字段或方法在管理后台中的描述文本。

    # empty_value：指定字段或方法为空值时的显示内容。
    @admin.display(
        boolean=True,
        ordering="pub_date",
        description="Published recently?",
    )
    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)
