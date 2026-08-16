# Setup Guide

## Prerequisites

- Python 3.9+
- PostgreSQL 13+
- Node.js 16+ (for frontend)
- Docker & Docker Compose (optional)

## Backend Setup

### 1. Clone Repository

```bash
git clone https://github.com/vytrinh116-debug/to-n.git
cd to-n
```

### 2. Create Virtual Environment

```bash
cd backend
python -m venv venv

# On Linux/Mac
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

```bash
cp .env.example .env
# Edit .env and add your configuration
```

### 5. Run Application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

## Frontend Setup (Optional)

### 1. Navigate to Frontend Directory

```bash
cd ../frontend
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Start Development Server

```bash
npm start
```

The frontend will be available at `http://localhost:3000`

## Docker Setup

### 1. Build and Run with Docker Compose

```bash
docker-compose up -d
```

This will start:
- Backend API (port 8000)
- Frontend (port 3000)
- PostgreSQL (port 5432)

### 2. View Logs

```bash
docker-compose logs -f backend
```

### 3. Stop Services

```bash
docker-compose down
```

## Testing

### Run Backend Tests

```bash
cd backend
pytest tests/ -v
```

### Run with Coverage

```bash
pytest tests/ --cov=app --cov-report=html
```

## Database Migrations (if using Alembic)

```bash
alembic upgrade head
```

## Troubleshooting

### Port Already in Use

```bash
# Find process using port 8000
lsof -i :8000

# Kill process
kill -9 <PID>
```

### Database Connection Error

- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Verify credentials

### OpenAI API Not Working

- Verify OPENAI_API_KEY is set in .env
- Check API key is valid on OpenAI dashboard
