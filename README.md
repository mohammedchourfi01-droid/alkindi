# SoukFlow — Modern Moroccan/International Marketplace

SoukFlow is an original, premium full-stack B2B/B2C marketplace starter platform built with **Expo React Native + FastAPI + MySQL**.

## 1) Project Architecture

```
.
├── backend/
│   ├── app/
│   │   ├── api/v1        # Route modules
│   │   ├── core          # Config, security
│   │   ├── db            # SQLAlchemy engine/session
│   │   ├── models        # ORM entities
│   │   ├── repositories  # Data access pattern
│   │   ├── schemas       # DTOs with Pydantic
│   │   └── services      # Business logic layer
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── api
│   │   ├── components
│   │   ├── navigation
│   │   ├── screens       # public/auth/customer/vendor/admin
│   │   ├── slices
│   │   ├── store
│   │   └── theme
│   └── Dockerfile
├── docker-compose.yml
└── .env.example
```

## 2) Backend (FastAPI)

- JWT authentication, role-ready authorization (`super_admin`, `vendor`, `customer`)
- Service + Repository + DTO architecture
- OpenAPI docs at `/docs`
- Pagination/search on products

### API Routes (v1)
- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/products?skip=0&limit=20&search=`
- `POST /api/v1/products` (vendor/admin)

## 3) Database Schema (MySQL)

Core tables included or prepared by architecture:
- `users`
- `vendors` (extendable)
- `stores` (extendable)
- `categories`
- `products`
- `product_images`
- `carts` (extendable)
- `orders` / `order_items` (extendable)
- `quotations` (extendable)
- `reviews` (extendable)
- `notifications` (extendable)
- `messages` (extendable)

Indexes/constraints:
- unique email on users
- indexed product/vendor/category fields
- FK relations between products/categories/users/images

## 4) Frontend (Expo React Native)

- React Navigation root stack
- Redux Toolkit session state
- Axios API client
- Custom light/dark theme provider
- Reusable premium `PrimaryCard` UI component

## 5) Features Coverage

### Authentication
- Register/Login complete
- Password hashing (bcrypt)
- Token issuing (JWT)
- Forgot/reset/email verification/social login: architecture ready (add endpoints/providers)

### Roles
- Super Admin, Vendor, Customer roles implemented in model + RBAC middleware

### Customer/Vendor/Admin
- Base structure and dashboard folders prepared for all required pages
- Product listing + creation implemented as baseline marketplace flow

### Additional Enterprise Features (structure-ready)
- Real-time notifications: add WebSocket gateway module
- Email system: add SMTP worker in `backend/app/workers`
- Chat: add message endpoints + websocket room
- AI recommendations: add `recommendation_service.py`
- i18n (AR/FR/EN): frontend locale context + backend localized content model
- File upload/image optimization: add object storage adapter in `utils`

## 6) Run with Docker

```bash
cp .env.example .env
docker compose up --build
```

- Backend: `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`
- Expo: `http://localhost:19000`

## 7) Local Development

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run start
```

## 8) Environment Variables

See `.env.example`:
- `SECRET_KEY`
- `DATABASE_URL`
- `ACCESS_TOKEN_EXPIRE_MINUTES`
- `FRONTEND_API_URL`
- SMTP settings

## 9) Production Readiness Checklist

- Add Alembic migrations
- Add test suite (pytest + RN testing)
- Add CI pipeline and linting
- Add rate limiting, audit logs, S3, CDN, and observability stack

