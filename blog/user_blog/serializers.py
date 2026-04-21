from rest_framework import serializers
from .models import user_blog

class BlogSerializer(serializers.ModelSerializer):
    author_name = serializers.ReadOnlyField(source='author.username') # Username dikhane ke liye

    class Meta:
        model = user_blog
        fields = ['id', 'title', 'body', 'author', 'author_name', 'created_at']
        extra_kwargs = {'author':{'read_only':True}}