# AI Error Detection System - Hệ Thống Phát Hiện Lỗi Sai Bằng AI

## 📋 Mô Tả Dự Án

Hệ thống AI tự động phát hiện và phân tích lỗi sai trong các bài toán lập trình, logic và toán học.

### Tính Năng Chính
- 🔍 Phát hiện lỗi logic, cú pháp, thuật toán
- 📊 Phân tích độ nghiêm trọng của lỗi
- 💡 Đưa ra gợi ý sửa lỗi
- 📈 Học từ feedback của người dùng
- 🚀 API REST dễ sử dụng

## 🛠️ Tech Stack

- **Backend**: Python 3.9+ (FastAPI)
- **AI/ML**: OpenAI GPT-4, Hugging Face Transformers
- **Database**: PostgreSQL
- **Frontend**: React.js (optional)
- **Deployment**: Docker, AWS/GCP/Azure
- **Testing**: PyTest, Jest
- **CI/CD**: GitHub Actions

## 📁 Project Structure

```
to-n/
├── backend/                    # Backend code
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI main app
│   │   ├── config.py          # Configuration
│   │   ├── models/            # Database models
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── routers/           # API routes
│   │   ├── services/          # Business logic
│   │   ├── ai/                # AI/ML modules
│   │   └── utils/             # Utilities
│   ├── tests/                 # Tests
│   ├── requirements.txt       # Python dependencies
│   ├── .env.example           # Environment variables example
│   └── Dockerfile             # Docker configuration
├── frontend/                  # Frontend code (React)
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── Dockerfile
├── database/                  # Database migrations
│   ├── migrations/
│   └── seeds/
├── docs/                      # Documentation
│   ├── API.md
│   ├── SETUP.md
│   └── ARCHITECTURE.md
├── .github/
│   └── workflows/             # GitHub Actions
├── docker-compose.yml         # Docker Compose
├── .gitignore
├── .env.example
├── LICENSE
└── CONTRIBUTING.md
```

## 🚀 Cài Đặt Nhanh

### Yêu Cầu
- Python 3.9+
- Docker & Docker Compose
- Node.js 16+ (nếu dùng frontend)
- PostgreSQL 13+

### Setup

```bash
# Clone repository
git clone https://github.com/vytrinh116-debug/to-n.git
cd to-n

# Tạo virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Cài đặt dependencies
cd backend
pip install -r requirements.txt

# Tạo file .env
cp .env.example .env

# Chạy migrations
alembic upgrade head

# Chạy server
uvicorn app.main:app --reload
```

### Chạy với Docker

```bash
docker-compose up -d
```

## 📚 API Endpoints

### Phát Hiện Lỗi
```
POST /api/v1/errors/detect
Content-Type: application/json

{
  "title": "Kiểm tra số chẵn",
  "description": "Hàm kiểm tra số chẵn",
  "code": "def is_even(n):\n    return n % 2 == 1",
  "language": "python"
}

Response:
{
  "status": "success",
  "errors": [
    {
      "type": "logic",
      "severity": "high",
      "line": 2,
      "message": "Logic error: Should return n % 2 == 0",
      "suggestion": "Thay đổi điều kiện từ == 1 thành == 0"
    }
  ],
  "analysis": "..."
}
```

## 🧪 Testing

```bash
# Chạy tests
pytest backend/tests -v

# Với coverage
pytest backend/tests --cov=app --cov-report=html
```

## 📖 Documentation

- [API Documentation](docs/API.md)
- [Setup Guide](docs/SETUP.md)
- [Architecture](docs/ARCHITECTURE.md)

## 🤝 Contributing

Xem [CONTRIBUTING.md](CONTRIBUTING.md) để biết thêm chi tiết.

## 📝 License

MIT License - xem [LICENSE](LICENSE)

## 👤 Author

**vytrinh116-debug** - [GitHub Profile](https://github.com/vytrinh116-debug)

## 📞 Support

Nếu bạn có câu hỏi, vui lòng:
- Tạo Issue trên GitHub
- Liên hệ qua email
- Xem discussions
