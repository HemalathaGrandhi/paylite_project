from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Merchant, Transaction, UserProfile

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username','password']

    def create(self, validated_data):
        user = User(username=validated_data['username'])
        user.set_password(validated_data['password'])
        user.save()
        return user

class ProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    class Meta:
        model = UserProfile
        fields = ['username','balance']

class MerchantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Merchant
        fields = ['id','name','wallet']

class TransactionSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source='user.username', read_only=True)
    merchant = serializers.CharField(source='merchant.name', read_only=True)
    class Meta:
        model = Transaction
        fields = ['id','user','merchant','amount','status','created_at','idempotency_key']
