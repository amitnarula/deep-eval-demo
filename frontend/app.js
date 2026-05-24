// Configuration
const API_BASE_URL = 'http://localhost:8000';
const POLL_INTERVAL = 500; // ms

// State
let conversationId = null;
let ragEnabled = true;

// DOM Elements
const messageInput = document.getElementById('message-input');
const sendBtn = document.getElementById('send-btn');
const messagesContainer = document.getElementById('messages');
const ragToggle = document.getElementById('rag-toggle');
const newChatBtn = document.getElementById('new-chat-btn');
const statusBar = document.getElementById('status-bar');
const documentsListEl = document.getElementById('documents-list');
const intentDisplayEl = document.getElementById('intent-display');
const sourcesDisplayEl = document.getElementById('sources-display');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    initializeChat();
    setupEventListeners();
    loadDocuments();
    checkBackendHealth();
});

// Event Listeners
function setupEventListeners() {
    sendBtn.addEventListener('click', sendMessage);
    messageInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
    ragToggle.addEventListener('click', toggleRAG);
    newChatBtn.addEventListener('click', startNewChat);
}

// Initialize Chat
async function initializeChat() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/conversations`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });
        const data = await response.json();
        conversationId = data.id;
        console.log('Conversation started:', conversationId);
    } catch (error) {
        console.error('Error initializing chat:', error);
        showStatus('Error: Could not initialize chat', 'error');
    }
}

// Send Message
async function sendMessage() {
    const message = messageInput.value.trim();
    if (!message) return;

    // Clear input
    messageInput.value = '';

    // Add user message to UI
    addMessage(message, 'user');

    // Show loading status
    showStatus('Getting response...', 'loading');

    try {
        const response = await fetch(`${API_BASE_URL}/api/chat`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                message: message,
                conversation_id: conversationId,
                use_rag: ragEnabled
            })
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();

        // Add assistant message
        addMessage(data.response, 'assistant');

        // Update intent display
        updateIntentDisplay(data.intent);

        // Update sources display
        updateSourcesDisplay(data.sources, data.rag_used);

        // Clear status
        showStatus('');
    } catch (error) {
        console.error('Error sending message:', error);
        addMessage(
            'Sorry, I encountered an error processing your request. Please check your API key and try again.',
            'assistant'
        );
        showStatus('Error: ' + error.message, 'error');
    }
}

// Add Message to UI
function addMessage(content, role) {
    const messageEl = document.createElement('div');
    messageEl.className = `message ${role}`;

    const contentEl = document.createElement('div');
    contentEl.className = 'message-content';
    contentEl.textContent = content;

    messageEl.appendChild(contentEl);
    messagesContainer.appendChild(messageEl);

    // Auto-scroll to bottom
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// Update Intent Display
function updateIntentDisplay(intent) {
    const intentTag = document.createElement('span');
    intentTag.className = 'intent-tag';
    intentTag.textContent = intent.replace(/_/g, ' ').toUpperCase();

    intentDisplayEl.innerHTML = '';
    intentDisplayEl.appendChild(intentTag);
}

// Update Sources Display
function updateSourcesDisplay(sources, ragUsed) {
    sourcesDisplayEl.innerHTML = '';

    if (!ragUsed || sources.length === 0) {
        const p = document.createElement('p');
        p.className = 'empty-state';
        p.textContent = ragUsed ? 'No relevant sources found' : 'RAG disabled';
        sourcesDisplayEl.appendChild(p);
        return;
    }

    sources.forEach((source, index) => {
        const sourceEl = document.createElement('div');
        sourceEl.className = 'source-item';

        const nameEl = document.createElement('div');
        nameEl.className = 'source-name';
        nameEl.textContent = `${index + 1}. ${source.document}`;

        const relevanceEl = document.createElement('div');
        relevanceEl.className = 'source-relevance';
        relevanceEl.textContent = `Relevance: ${(source.relevance * 100).toFixed(0)}%`;

        sourceEl.appendChild(nameEl);
        sourceEl.appendChild(relevanceEl);
        sourcesDisplayEl.appendChild(sourceEl);
    });
}

// Load Documents
async function loadDocuments() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/documents`);
        if (!response.ok) throw new Error('Failed to load documents');

        const documents = await response.json();
        documentsListEl.innerHTML = '';

        if (documents.length === 0) {
            const p = document.createElement('p');
            p.className = 'empty-state';
            p.textContent = 'No documents loaded';
            documentsListEl.appendChild(p);
            return;
        }

        documents.forEach((doc) => {
            const docEl = document.createElement('div');
            docEl.className = 'document-item';

            const nameEl = document.createElement('div');
            nameEl.className = 'document-name';
            nameEl.textContent = doc.source;

            const previewEl = document.createElement('div');
            previewEl.className = 'document-preview';
            previewEl.textContent = `${doc.word_count} words`;

            docEl.appendChild(nameEl);
            docEl.appendChild(previewEl);
            documentsListEl.appendChild(docEl);
        });
    } catch (error) {
        console.error('Error loading documents:', error);
        documentsListEl.innerHTML = '<p class="loading">Error loading documents</p>';
    }
}

// Toggle RAG
function toggleRAG() {
    ragEnabled = !ragEnabled;
    ragToggle.textContent = ragEnabled ? 'RAG: ON' : 'RAG: OFF';
    ragToggle.classList.toggle('active');
    showStatus(ragEnabled ? 'RAG enabled' : 'RAG disabled', 'loading');
}

// Start New Chat
async function startNewChat() {
    conversationId = null;
    messagesContainer.innerHTML = `
        <div class="message welcome-message">
            <div class="message-content">
                <strong>Welcome to Banking Assistant</strong>
                <p>I can help you with:</p>
                <ul>
                    <li>Account information and balances</li>
                    <li>Transfer and payment options</li>
                    <li>Security and fraud protection</li>
                    <li>Account types and features</li>
                    <li>Fees and charges</li>
                    <li>Customer support</li>
                </ul>
                <p>Ask me anything about our banking services!</p>
            </div>
        </div>
    `;
    
    await initializeChat();
    messageInput.focus();
    showStatus('New chat started', 'loading');
}

// Show Status Message
function showStatus(message, type = '') {
    statusBar.textContent = message;
    statusBar.className = 'status ' + type;
}

// Check Backend Health
async function checkBackendHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        if (!response.ok) throw new Error('Backend not responding');

        const data = await response.json();
        console.log('Backend status:', data);
        
        if (data.status === 'healthy') {
            showStatus(`Ready. Model: ${data.model}. Documents: ${data.documents_loaded}`);
        }
    } catch (error) {
        console.error('Backend health check failed:', error);
        showStatus(
            '⚠️ Cannot connect to backend. Make sure the server is running on port 8000.',
            'error'
        );
    }
}
