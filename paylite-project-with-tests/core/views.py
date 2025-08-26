from decimal import Decimal
from django.db import transaction
from django.db.models import F
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response

from .models import Merchant, Transaction, UserProfile
from .serializers import RegisterSerializer, ProfileSerializer, MerchantSerializer, TransactionSerializer

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    ser = RegisterSerializer(data=request.data)
    if not ser.is_valid():
        return Response(ser.errors, status=400)
    user = ser.save()
    return Response({'message':'registered','username':user.username}, status=201)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_profile(request):
    ser = ProfileSerializer(request.user.profile)
    return Response(ser.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_merchant(request):
    ser = MerchantSerializer(data=request.data)
    if ser.is_valid():
        merchant = ser.save()
        return Response(MerchantSerializer(merchant).data, status=201)
    return Response(ser.errors, status=400)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def make_payment(request):
    merchant_id = request.data.get('merchant_id')
    amount = request.data.get('amount')
    idem_key = request.data.get('idempotency_key')
    if not merchant_id or not amount:
        return Response({'error':'merchant_id and amount required'}, status=400)

    try:
        amount = Decimal(str(amount))
    except:
        return Response({'error':'invalid amount'}, status=400)

    with transaction.atomic():
        profile = UserProfile.objects.select_for_update().get(user=request.user)
        merchant_locked = Merchant.objects.select_for_update().get(id=merchant_id)

        if profile.balance < amount:
            txn = Transaction.objects.create(
                user=request.user, merchant=merchant_locked, amount=amount,
                status='FAILED', idempotency_key=idem_key
            )
            return Response(TransactionSerializer(txn).data, status=400)

        profile.balance = F('balance') - amount
        merchant_locked.wallet = F('wallet') + amount
        profile.save(update_fields=['balance'])
        merchant_locked.save(update_fields=['wallet'])

        txn = Transaction.objects.create(
            user=request.user, merchant=merchant_locked, amount=amount,
            status='SUCCESS', idempotency_key=idem_key
        )
    return Response(TransactionSerializer(txn).data, status=201)
