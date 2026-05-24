# 🚀 Quick Start Guide

Get the Banking RAG Agent up and running in 5 minutes!

## 1️⃣ Prerequisites

Make sure you have:
- ✅ Python 3.8 or higher
- ✅ OpenAI API key (from https://platform.openai.com/api-keys)

## 2️⃣ Setup (Choose One)

### 🟢 Automatic Setup (Easiest)
```bash
cd banking-rag-agent
python setup.py
```

### 🔵 Manual Setup
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 3️⃣ Configuration

```bash
# Copy example config
copy .env.example .env    # Windows
cp .env.example .env      # macOS/Linux

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-your-key-here
```

## 4️⃣ Run the Application

**Terminal 1 - Backend:**
```bash
python backend/main.py
# Output: Uvicorn running on http://127.0.0.1:8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
python -m http.server 8001
# Output: Serving HTTP on port 8001
```

## 5️⃣ Use It!

Open your browser: **http://localhost:8001**

### Try these prompts:
- "What are your account types?"
- "What fees do you charge?"
- "How do I transfer money?"
- "Tell me about security features"
- "How do I contact customer support?"

---

## 🔧 Verify Everything Works

### Check Backend Health
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "model": "gpt-4-turbo-preview",
  "rag_enabled": true,
  "documents_loaded": 5
}
```

### Test Chat API
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is your bank?",
    "use_rag": true
  }'
```

---

## 📚 Key Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | System health check |
| `/api/chat` | POST | Send message to agent |
| `/api/conversations` | POST | Create new conversation |
| `/api/documents` | GET | List loaded documents |
| `/docs` | GET | Interactive API documentation |

---

## ⚡ Common Issues & Solutions

### ❌ "Cannot connect to backend"
```bash
# Verify backend is running
curl http://localhost:8000/health

# If not, restart it:
python backend/main.py
```

### ❌ "Invalid API Key"
- Check your `.env` file
- Verify key starts with `sk-`
- Get new key at https://platform.openai.com/api-keys

### ❌ "Port 8000 already in use"
```bash
# Use different port in backend/main.py or:
python backend/main.py --port 8001
```

### ❌ "Module not found"
```bash
# Make sure virtual environment is activated
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Then reinstall
pip install -r requirements.txt
```

---

## 🎯 Next Steps

1. **Add Documents**: Place `.txt` files in `data/documents/`
2. **Customize Prompts**: Edit `backend/app/agents/banking_agent.py`
3. **Change Model**: Update `OPENAI_MODEL` in `.env`
4. **Deploy**: See README.md for production deployment

---

## 📖 Full Documentation

See `README.md` for:
- Detailed feature list
- API documentation
- Customization guide
- Troubleshooting
- Production deployment

---

**You're all set! Start chatting with your banking agent! 🏦**
