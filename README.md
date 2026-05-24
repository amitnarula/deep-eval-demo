# 🏦 Banking RAG Agent

A **Retrieval-Augmented Generation (RAG)** based banking customer service agent powered by **OpenAI APIs**. This system answers user queries about banking services using real banking documents and intelligent intent routing.

## 🚀 Features

✅ **RAG System**: Retrieves relevant documents using TF-IDF embeddings for context-aware responses  
✅ **Banking Intent Detection**: Automatically detects user intent (balance, transfers, security, etc.)  
✅ **OpenAI Integration**: Uses GPT-4 for natural language understanding and generation  
✅ **Conversation Memory**: Maintains chat history for context-aware responses  
✅ **REST API**: FastAPI backend with clean, documented endpoints  
✅ **Modern Web UI**: Real-time chat interface with source attribution  
✅ **Document Management**: Easily add/update banking documents  
✅ **Feature Toggles**: Enable/disable RAG and select intent routing  

## 📋 Technology Stack

- **Backend**: Python FastAPI with OpenAI SDK
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **LLM**: OpenAI GPT-4 Turbo
- **RAG**: TF-IDF embeddings (scikit-learn)
- **Configuration**: Pydantic settings with .env
- **Server**: Uvicorn (ASGI)

## 📁 Project Structure

```
banking-rag-agent/
├── backend/                    # FastAPI backend
│   ├── main.py                # Application entry point
│   └── app/
│       ├── core/
│       │   ├── config.py       # Configuration management
│       │   ├── llm_service.py  # OpenAI API integration
│       │   └── chat_service.py # Chat orchestration
│       ├── rag/
│       │   └── retrieval.py    # RAG retrieval system
│       └── agents/
│           └── banking_agent.py # Banking intent routing
├── frontend/                   # Web UI
│   ├── index.html             # HTML interface
│   ├── styles.css             # Styling
│   └── app.js                 # Client-side logic
├── data/documents/            # Banking documents (RAG corpus)
│   ├── account_types.txt
│   ├── transfers_payments.txt
│   ├── security.txt
│   ├── fees.txt
│   └── customer_support.txt
├── requirements.txt           # Python dependencies
├── .env.example              # Configuration template
├── .env                      # Configuration (create from .env.example)
└── setup.py                  # Quick setup script
```

## ⚙️ Installation

### 1. Prerequisites

- Python 3.8+
- OpenAI API key (get from https://platform.openai.com/api-keys)
- Git (optional)

### 2. Setup

**Option A: Automatic Setup (Recommended)**

```bash
cd banking-rag-agent
python setup.py
```

**Option B: Manual Setup**

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-api-key-here
   OPENAI_MODEL=gpt-4-turbo-preview
   ```

3. (Optional) Customize other settings:
   ```
   RAG_ENABLED=True           # Enable RAG retrieval
   TOP_K_DOCUMENTS=3          # Number of documents to retrieve
   SIMILARITY_THRESHOLD=0.3   # Minimum similarity score
   ```

## 🏃 Running the Application

### Start Backend Server


```bash
# From the project root directory
uvicorn backend.main:app --reload
```

The backend will start on `http://localhost:8000`

**Verify it's working:**
```bash
curl http://localhost:8000/health
```

### Start Frontend Server

In a **new terminal**, run:

```bash
# From the project root
cd frontend
python -m http.server 8001
```

The frontend will be available at `http://localhost:8001`

### Access the Application

Open your browser and go to:
```
http://localhost:8001
```

## 📚 API Endpoints

### Chat Endpoint
```
POST /api/chat
Content-Type: application/json

{
  "message": "What is my account balance?",
  "conversation_id": "optional-uuid",
  "use_rag": true
}

Response:
{
  "response": "Assistant's response...",
  "intent": "account_balance",
  "sources": [
    {
      "document": "account_types.txt",
      "relevance": 0.85,
      "preview": "Document preview..."
    }
  ],
  "rag_used": true,
  "conversation_id": "uuid",
  "timestamp": "2024-05-24T10:30:00"
}
```

### Conversation Management
```
POST /api/conversations              # Create new conversation
GET /api/conversations/{id}          # Get conversation history
DELETE /api/conversations/{id}       # Clear conversation
```

### Documents
```
GET /api/documents                   # List loaded documents
```

### Health Check
```
GET /health                          # System health and status
```

## 🤖 Banking Intents

The agent automatically detects and routes queries to these intents:

| Intent | Keywords | Description |
|--------|----------|-------------|
| `account_balance` | balance, funds, how much | Account balance inquiries |
| `transaction_history` | history, statement, transactions | Past transactions |
| `transfer` | transfer, send money, wire | Money transfers |
| `account_types` | account features, savings, checking | Account information |
| `security` | fraud, safe, hacking | Security concerns |
| `fees` | fees, cost, charges | Fee information |
| `support` | help, contact, customer service | Support contact info |
| `general` | Any other query | General banking questions |

## 📖 Adding Custom Documents

Add new banking documents to enhance RAG performance:

1. Create a `.txt` file in `data/documents/`:
   ```bash
   data/documents/my_policy.txt
   ```

2. Add your content to the file

3. Restart the backend - documents load automatically

Example:
```
INVESTMENT SERVICES

Our bank offers...
- Stock trading
- Mutual funds
- Retirement accounts
...
```

## 🧪 Testing

### Test via cURL

```bash
# Create conversation
curl -X POST http://localhost:8000/api/conversations

# Send message
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What are your account types?",
    "conversation_id": "your-conv-id",
    "use_rag": true
  }'

# Check health
curl http://localhost:8000/health

# List documents
curl http://localhost:8000/api/documents
```

### Test via Python

```python
import requests
import json

BASE_URL = "http://localhost:8000"

# Create conversation
resp = requests.post(f"{BASE_URL}/api/conversations")
conv_id = resp.json()["id"]

# Send message
data = {
    "message": "Tell me about your security features",
    "conversation_id": conv_id,
    "use_rag": True
}

resp = requests.post(f"{BASE_URL}/api/chat", json=data)
result = resp.json()

print(f"Intent: {result['intent']}")
print(f"Response: {result['response']}")
print(f"Sources: {len(result['sources'])} documents used")
```

## 🎨 Customization

### Modify System Prompts
Edit `backend/app/agents/banking_agent.py`:
```python
def get_system_prompt(self, intent: BankingIntent) -> str:
    """Customize prompts for each intent"""
```

### Adjust RAG Parameters
Edit `.env`:
```
TOP_K_DOCUMENTS=5           # Retrieve more documents
SIMILARITY_THRESHOLD=0.5    # Higher threshold = stricter matching
```

### Change LLM Model
Edit `.env`:
```
OPENAI_MODEL=gpt-3.5-turbo  # Use cheaper model
OPENAI_MODEL=gpt-4          # Use GPT-4
```

## 🐛 Troubleshooting

### "Cannot connect to backend"
- Verify backend is running: `http://localhost:8000/health`
- Check firewall settings
- Ensure port 8000 is available

### "Invalid API Key"
- Verify your OpenAI API key in `.env`
- Check API key has correct permissions
- Test key: `curl https://api.openai.com/v1/models -H "Authorization: Bearer $OPENAI_API_KEY"`

### "No documents loaded"
- Ensure `.txt` files exist in `data/documents/`
- Check file encoding is UTF-8
- Restart backend after adding documents

### "Slow responses"
- Reduce `TOP_K_DOCUMENTS` in `.env`
- Use faster model: `gpt-3.5-turbo`
- Check OpenAI API status

### CORS Errors
- Verify frontend URL in `.env` matches your frontend address
- Check both backend and frontend URLs are correct

## 📊 Performance Tips

1. **Optimize Document Retrieval**
   - Reduce `TOP_K_DOCUMENTS` for faster retrieval
   - Increase `SIMILARITY_THRESHOLD` to filter irrelevant docs

2. **Faster Responses**
   - Use `gpt-3.5-turbo` instead of `gpt-4-turbo-preview`
   - Reduce `max_tokens` in `chat_service.py`

3. **Lower Costs**
   - Use `gpt-3.5-turbo` model
   - Disable RAG for simple queries
   - Implement conversation compression

## 🚀 Production Deployment

### Environment Setup
```bash
# Production environment
DEBUG=False
OPENAI_MODEL=gpt-4-turbo-preview
RAG_ENABLED=True
```

### Backend Deployment (Example: Heroku)
```bash
# Create Procfile
echo "web: python -m uvicorn backend.main:app --host 0.0.0.0 --port \$PORT" > Procfile

# Deploy
heroku create banking-rag-agent
heroku config:set OPENAI_API_KEY=your_key_here
git push heroku main
```

### Frontend Deployment (Example: GitHub Pages)
```bash
# Build for production
cd frontend
# Deploy static files to GitHub Pages or any CDN
```

## 📝 License

This project is provided as-is for educational and commercial use.

## 🙋 Support

For issues and questions:
1. Check troubleshooting section above
2. Review API documentation at `http://localhost:8000/docs`
3. Check OpenAI API documentation: https://platform.openai.com/docs

## 🔮 Future Enhancements

- [ ] Advanced embedding models (OpenAI embeddings)
- [ ] Multi-turn conversation optimization
- [ ] Document similarity caching
- [ ] User feedback loop for model improvement
- [ ] Admin dashboard for document management
- [ ] Analytics and conversation insights
- [ ] Support for multiple languages
- [ ] Integration with banking APIs
- [ ] Voice input/output support
- [ ] Mobile app version

---

## 🧪 Evaluation & Testing

### Run DeepEval RAG Evaluation

To generate an evaluation report for your RAG pipeline:

```bash
# From the project root
python backend/app/rag/evaluate_rag.py
```

- The HTML report will be saved to `eval/eval_report.html`.
- You can also use the UI: open `frontend/deepeval.html` in your browser and click "Run Evaluation".

### Run Automated Tests

To run all tests (including DeepEval and API tests):

```bash
# From the project root
pytest
```

- Make sure you have pytest installed: `pip install pytest`
- Tests are located in the `tests/` directory.

---

**Happy banking! 🏦**
