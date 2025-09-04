from django.contrib.auth import authenticate
from rest_framework import serializers
from .models import *
class ActorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = "__all__"

class MovieSerializers(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = "__all__"


class CommitMovieSerializers(serializers.ModelSerializer):
    class Meta:
        model = CommitMovie
        fields = ['id','title','author','movie']
        read_only_fields = ["author"]


class LoginSerializers(serializers.Serializer):
  username = serializers.CharField()
  password = serializers.CharField()


  def validate(self, attrs):
      username = attrs.get('username')
      password = attrs.get('password')


      try:
          user = User.objects.get(username=username)
      except User.DoesNotExist:
          raise serializers.ValidationError(
              {
                  "success": False,
                  "detail": "Username not found."
              }
          )


      auth_user = authenticate(username=username, password=password)
      if not auth_user:
          raise serializers.ValidationError(
              {
                  "success": False,
                  "detail": "Incorrect username or password."
              }
          )

      attrs['user'] = auth_user
      return attrs
