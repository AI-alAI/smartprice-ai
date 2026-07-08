# SmartPrice AI

AI-powered price comparison platform.

## Project Structure

```
smartprice-ai/
├── backend/          # FastAPI backend
│   ├── app/
│   │   ├── api/      # API endpoints
│   │   ├── core/     # Configuration, security, dependencies
│   │   ├── models/   # SQLAlchemy models
│   │   ├── schemas/  # Pydantic schemas
│   │   ├── services/ # Business logic
│   │   ├── repositories/ # Database operations
│   │   ├── scrapers/ # Web scrapers
│   │   ├── ai/       # AI integration
│   │   ├── database/ # Database configuration
│   │   └── utils/    # Utilities
│   ├── requirements.txt
│   └── .env.example
└── frontend/         # Next.js frontend
    ├── app/          # Next.js App Router
    ├── components/   # React components
    ├── hooks/        # Custom hooks
    ├── lib/          # Utilities
    ├── types/        # TypeScript types
    └── services/     # API services
```

## Technology Stack

### Backend
- Python 3.12
- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL
- Pydantic
- JWT Authentication
- Docker

### Frontend
- Next.js 15
- React
- TypeScript
- Tailwind CSS
- Shadcn UI
- TanStack Query
- Axios

### Scraping
- Playwright
- BeautifulSoup
- Requests

### AI
- OpenAI API

## Getting Started

### Backend Setup

1. Create a virtual environment:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Set up the database:
```bash
alembic upgrade head
```

5. Run the server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup

1. Install dependencies:
```bash
cd frontend
npm install
```

2. Configure environment variables:
```bash
cp .env.example .env.local
# Edit .env.local with your configuration
```

3. Run the development server:
```bash
npm run dev
```

## API Documentation

Once the backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Features

### Version 1 (MVP)
- User authentication (register, login, JWT)
- Product search with filtering and sorting
- Price comparison from multiple stores
- User favorites
- Price alerts
- Admin dashboard

### Future Versions
- AI recommendations
- Price prediction
- Historical prices
- Price charts
- Email notifications
- WhatsApp notifications
- Mobile application
- Multi-language support
- Affiliate links
- Payments
- Premium subscriptions

## Architecture

The project follows clean architecture principles with clear separation of concerns:

- **Models**: Database entities
- **Schemas**: Request/response validation
- **Repositories**: Database access layer
- **Services**: Business logic layer
- **API**: HTTP endpoints
- **Scrapers**: Web scraping logic
- **AI**: AI integration layer

## License

Proprietary - All rights reserved
