from rest_framework import serializers
from .models import User, Post

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class PostSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(write_only=True, required=False)

    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'image', 'created_at']

    def create(self, validated_data):
        image_file = validated_data.pop('image', None)
        post = Post.objects.create(**validated_data)

        if image_file:
            post.image = image_file.read()
            post.save()

        return post

    def update(self, instance, validated_data):
        image_file = validated_data.pop('image', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if image_file:
            instance.image = image_file.read()

        instance.save()
        return instance