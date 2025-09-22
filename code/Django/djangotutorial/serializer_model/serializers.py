from rest_framework import serializers
from .models import Article

class ArticleSerializer(serializers.Serializer):
    # is_valid() 方法是 serializers.Serializer 类的一个内置方法，它用于验证传入的数据是否符合序列化器中定义的字段规则。
    # 这个方法是自动实现的，你不需要手动编写它。
    # is_valid() 方法的作用
    # is_valid() 方法的主要作用是验证传入的数据是否符合序列化器中定义的字段规则。它会检查以下内容：
    # 字段类型：确保每个字段的值符合其类型（例如，CharField 的值必须是字符串，IntegerField 的值必须是整数）。
    # 字段选项：检查字段的选项（如 max_length、min_length、required 等）是否满足。
    # 自定义验证：如果你在序列化器中定义了自定义验证方法（如 validate_<field_name> 或 validate），这些方法也会被调用。




    # 第一种方法
    # class Meta:
    #     model = Article
    #     fields = '__all__'

    # 第二种方法
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=200)
    content = serializers.CharField()
    author = serializers.CharField(max_length=100)
    published_date = serializers.DateTimeField(read_only=True)

    # 这个方法用于创建一个新的 Article 实例。
    # validated_data 是经过验证的输入数据，是一个字典。
    # 使用 Article.objects.create(**validated_data) 将验证后的数据传递给 Article 模型的 create 方法，
    # 创建一个新的 Article 实例并返回。
    def create(self, validated_data):
        return Article.objects.create(**validated_data)

    # 这个方法用于更新一个已存在的 Article 实例。
    # instance 是要更新的 Article 实例。
    # validated_data 是经过验证的输入数据，是一个字典。
    # 使用 validated_data.get('field_name', instance.field_name) 来更新字段。
    # 如果 validated_data 中没有某个字段，就使用实例当前的值。
    # 调用 instance.save() 保存更新后的实例。
    # 返回更新后的实例。
    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.content = validated_data.get('content', instance.content)
        instance.author = validated_data.get('author', instance.author)
        instance.save()
        return instance
