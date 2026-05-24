from pathlib import Path
from typing import List, Tuple, Dict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from backend.app.core.config import settings


class RAGRetrieval:
    """Retrieval Augmented Generation system using TF-IDF embeddings."""
    
    def __init__(self):
        self.documents = []
        self.doc_sources = []
        self.vectorizer = None
        self.tfidf_matrix = None
        self._load_documents()
    
    def _load_documents(self):
        """Load documents from the data/documents directory."""
        root_dir = Path(__file__).resolve().parents[3]
        doc_dir = root_dir / "data" / "documents"
        if not doc_dir.exists():
            doc_dir.mkdir(parents=True, exist_ok=True)
            return
        
        for filepath in sorted(doc_dir.glob("*.txt")):
            try:
                with filepath.open("r", encoding="utf-8") as f:
                    content = f.read().strip()
                    if content:
                        self.documents.append(content)
                        self.doc_sources.append(filepath.name)
            except Exception as e:
                print(f"Error loading {filepath.name}: {e}")
        
        # Build TF-IDF matrix if documents exist
        if self.documents:
            self._build_tfidf_matrix()
    
    def _build_tfidf_matrix(self):
        """Build TF-IDF matrix from documents."""
        self.vectorizer = TfidfVectorizer(
            max_features=500,
            stop_words="english",
            lowercase=True,
            ngram_range=(1, 2)
        )
        self.tfidf_matrix = self.vectorizer.fit_transform(self.documents)
    
    def retrieve(self, query: str, top_k: int = None) -> List[Tuple[str, float, str]]:
        """
        Retrieve top-k relevant documents for a query.
        
        Returns:
            List of tuples: (document_content, similarity_score, source_filename)
        """
        if top_k is None:
            top_k = settings.top_k_documents
        
        if not self.documents or self.tfidf_matrix is None:
            return []
        
        try:
            # Transform query
            query_tfidf = self.vectorizer.transform([query])
            
            # Calculate cosine similarity
            similarities = cosine_similarity(query_tfidf, self.tfidf_matrix)[0]
            
            # Get top-k indices
            top_indices = np.argsort(similarities)[::-1][:top_k]
            
            # Filter by similarity threshold and build results
            results = []
            for idx in top_indices:
                score = float(similarities[idx])
                if score >= settings.similarity_threshold:
                    results.append((
                        self.documents[idx],
                        score,
                        self.doc_sources[idx]
                    ))
            
            return results
        except Exception as e:
            print(f"Error retrieving documents: {e}")
            return []
    
    def get_context(self, query: str, top_k: int = None) -> str:
        """Get formatted context from retrieved documents."""
        results = self.retrieve(query, top_k)
        
        if not results:
            return ""
        
        context_parts = ["--- Banking Documents Context ---"]
        for i, (doc, score, source) in enumerate(results, 1):
            context_parts.append(f"\n[Document {i} - {source}] (Relevance: {score:.2f})")
            context_parts.append(doc[:500])  # Limit to 500 chars per document
        
        return "\n".join(context_parts)
    
    def get_document_list(self) -> List[Dict]:
        """Get list of all loaded documents."""
        return [
            {
                "source": source,
                "content_preview": doc[:200],
                "word_count": len(doc.split())
            }
            for source, doc in zip(self.doc_sources, self.documents)
        ]


# Global instance
rag_retrieval = RAGRetrieval()
