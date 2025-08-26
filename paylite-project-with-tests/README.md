# Paylite - Simple Payment Backend

This is a Django REST Framework project simulating a minimal payment system.

## Features
- User registration & JWT login
- User profile with balance
- Merchant creation with wallet
- Payment API (transfer user balance to merchant)
- Prevents double charges with idempotency keys
- Atomic transactions for safe concurrent payments

## Setup
```bash
git clone <repo-url>
cd paylite_project
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Usage
- Register: `POST /api/auth/register/`
- Login (JWT): `POST /api/auth/token/`
- Profile: `GET /api/me/`
- Create Merchant: `POST /api/merchants/create/`
- Make Payment: `POST /api/payments/charge/`


## Example curl commands

### Register User
curl -X POST http://127.0.0.1:8000/api/auth/register/ -H "Content-Type: application/json" -d '{"username":"hema","password":"hema123"}'

### Login (JWT Token)
curl -X POST http://127.0.0.1:8000/api/auth/token/ -H "Content-Type: application/json" -d '{"username":"hema","password":"hema123"}'

### View Profile
curl -X GET http://127.0.0.1:8000/api/me/ -H "Authorization: Bearer <ACCESS_TOKEN>"

### Create Merchant
curl -X POST http://127.0.0.1:8000/api/merchants/create/ -H "Authorization: Bearer <ACCESS_TOKEN>" -H "Content-Type: application/json" -d '{"name":"Amazon"}'

### Make Payment
curl -X POST http://127.0.0.1:8000/api/payments/charge/ -H "Authorization: Bearer <ACCESS_TOKEN>" -H "Content-Type: application/json" -d '{"merchant_id":1,"amount":200,"idempotency_key":"tx123"}'
