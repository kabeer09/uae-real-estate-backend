# UAE Real Estate Backend API

A production-ready FastAPI backend for a UAE Real Estate Platform inspired by Bayut and Property Finder.

---

# Features

## Authentication & Authorization

- JWT Authentication
- User Registration
- User Login
- Role Based Access
  - Admin
  - Agent
  - Buyer

## Property Management

- Create Property
- Update Property
- Delete Property
- Property Details
- Property Listing
- Property Search
- Property Filtering

## Lead Management

- Property Inquiry System
- Agent Lead Dashboard
- Inquiry Status Tracking

## Favorites

- Save Property
- Remove Property
- View Favorite Properties

## Property Media

- Upload Property Images
- Multiple Images Per Property
- File Storage Support

## Database

- PostgreSQL
- SQLAlchemy ORM
- Alembic Migrations

## Deployment

- Docker
- Docker Compose

---

# Technology Stack

| Layer | Technology |
|---------|-----------|
| Backend | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Authentication | JWT |
| Password Security | Passlib |
| Migration | Alembic |
| Containerization | Docker |
| API Docs | Swagger UI |

---

# Project Architecture

```text
uae-estate/
│
├── app/
│   │
│   ├── api/
│   │   ├── auth.py
│   │   ├── users.py
│   │   ├── properties.py
│   │   ├── favorites.py
│   │   ├── inquiries.py
│   │   └── property_images.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── dependencies.py
│   │
│   ├── db/
│   │   ├── database.py
│   │   └── base.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── property.py
│   │   ├── favorite.py
│   │   ├── inquiry.py
│   │   └── property_image.py
│   │
│   ├── schemas/
│   │   ├── user.py
│   │   ├── property.py
│   │   ├── inquiry.py
│   │   └── favorite.py
│   │
│   └── main.py
│
├── alembic/
├── uploads/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── alembic.ini
└── README.md
```

---

# System Architecture

```text
                Client
                   │
                   ▼
            FastAPI Backend
                   │
     ┌─────────────┼─────────────┐
     ▼             ▼             ▼
 Authentication Properties   Inquiries
     │             │             │
     └─────────────┼─────────────┘
                   │
                   ▼
             SQLAlchemy ORM
                   │
                   ▼
              PostgreSQL
```

---

# Database Schema

## Users

| Column | Type |
|----------|--------|
| id | Integer |
| name | String |
| email | String |
| password | String |
| role | String |
| created_at | DateTime |

---

## Properties

| Column | Type |
|----------|--------|
| id | Integer |
| title | String |
| description | Text |
| property_type | String |
| city | String |
| community | String |
| price | Float |
| bedrooms | Integer |
| bathrooms | Integer |
| area | Float |
| purpose | String |
| owner_id | Integer |

---

## Favorites

| Column | Type |
|----------|--------|
| id | Integer |
| user_id | Integer |
| property_id | Integer |

---

## Inquiries

| Column | Type |
|----------|--------|
| id | Integer |
| property_id | Integer |
| buyer_id | Integer |
| agent_id | Integer |
| buyer_name | String |
| buyer_email | String |
| buyer_phone | String |
| message | Text |
| status | String |
| created_at | DateTime |
| updated_at | DateTime |

---

## Property Images

| Column | Type |
|----------|--------|
| id | Integer |
| property_id | Integer |
| image_url | String |

---

# Authentication Flow

```text
Register
   │
   ▼
User Created
   │
   ▼
Login
   │
   ▼
JWT Token Generated
   │
   ▼
Authorization Header
   │
   ▼
Protected Endpoints
```

---

# API Endpoints

## Authentication

| Method | Endpoint |
|----------|------------|
| POST | /auth/register |
| POST | /auth/login |

---

## Users

| Method | Endpoint |
|----------|------------|
| GET | /users/me |

---

## Properties

| Method | Endpoint |
|----------|------------|
| POST | /properties |
| GET | /properties |
| GET | /properties/{id} |
| PUT | /properties/{id} |
| DELETE | /properties/{id} |

---

## Favorites

| Method | Endpoint |
|----------|------------|
| GET | /favorites |
| POST | /favorites |
| DELETE | /favorites/{property_id} |

---

## Inquiries

| Method | Endpoint |
|----------|------------|
| GET | /inquiries |
| POST | /inquiries |
| GET | /inquiries/agent |
| PUT | /inquiries/{id}/status |

---

## Property Images

| Method | Endpoint |
|----------|------------|
| POST | /property-images/{property_id} |

---

# Local Development

## Clone

```bash
git clone https://github.com/yourusername/uae-real-estate-backend.git

cd uae-real-estate-backend
```

## Run

```bash
docker compose up --build
```

## Database Migration

```bash
docker compose exec backend alembic upgrade head
```

---

# Swagger Documentation

```text
http://localhost:8000/docs
```

---

# Future Improvements

## Phase 2

- Property Pagination
- Sorting
- Search Optimization
- Agent Profiles
- Admin Dashboard
- Property Approval Workflow
- Image Gallery

## Phase 3

- Redis Cache
- Elasticsearch
- AWS S3 Storage
- Email Notifications
- SMS Notifications
- Payment Gateway
- Mortgage Calculator
- AI Property Recommendation Engine

## Phase 4

- Kubernetes
- CI/CD Pipeline
- Monitoring
- Load Balancing
- Multi Region Deployment

---

# Author

Kabeer Ahmed

AI/ML Engineer | Backend Developer

FastAPI • PostgreSQL • Docker • SQLAlchemy • JWT