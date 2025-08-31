"""
Simplified RAG (Retrieval Augmented Generation) System
Basic vector-based retrieval with semantic search capabilities
"""

import logging
from typing import List, Dict, Any, Optional
import numpy as np
from datetime import datetime
import json
import pickle
import os

# Basic ML libraries
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)

class SimpleRAGRetriever:
    """Simplified RAG retriever using basic vector similarity"""
    
    def __init__(self):
        """Initialize the RAG retriever with fallback capabilities"""
        self.documents = []
        self.document_embeddings = []
        
        # Try to initialize sentence transformer with local cache
        try:
            import os
            # Set cache dir to project directory to avoid permission issues
            cache_dir = os.path.join(os.path.dirname(__file__), "..", "..", "cache")
            os.makedirs(cache_dir, exist_ok=True)
            os.environ['TRANSFORMERS_CACHE'] = cache_dir
            os.environ['HF_HOME'] = cache_dir
            
            logger.info("Initializing Simple RAG Retriever...")
            # Use a smaller, faster model that might already be available
            self.sentence_model = SentenceTransformer('all-MiniLM-L6-v2', cache_folder=cache_dir)
            self.embedding_model = self.sentence_model  # Alias for compatibility
            self.use_sentence_transformers = True
            logger.info("✅ Sentence transformer initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize RAG Retriever: {e}")
            logger.info("Using TF-IDF as fallback for text similarity")
            self.sentence_model = None
            self.embedding_model = None  # Set to None for fallback
            self.use_sentence_transformers = False
            # Initialize TF-IDF vectorizer as fallback
            self.tfidf = TfidfVectorizer(max_features=1000, stop_words='english')
    
    async def add_documents(self, documents: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Add documents to the knowledge base"""
        try:
            logger.info(f"Adding {len(documents)} documents...")
            
            # Store documents
            for doc in documents:
                self.documents.append({
                    'content': doc.get('content', ''),
                    'metadata': doc.get('metadata', {}),
                    'id': len(self.documents)
                })
            
            # Create embeddings
            if self.embedding_model:
                texts = [doc['content'] for doc in self.documents]
                self.document_vectors = self.embedding_model.encode(texts)
            else:
                # Fallback to TF-IDF
                texts = [doc['content'] for doc in self.documents]
                self.document_vectors = self.vectorizer.fit_transform(texts)
            
            return {
                "documents_added": len(documents),
                "total_documents": len(self.documents),
                "status": "success"
            }
            
        except Exception as e:
            logger.error(f"Failed to add documents: {e}")
            return {"status": "error", "error": str(e)}
    
    async def similarity_search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """Search for similar documents"""
        try:
            if not self.documents:
                return []
            
            # Create query vector
            if self.embedding_model:
                query_vector = self.embedding_model.encode([query])
                # Calculate similarities
                similarities = cosine_similarity(query_vector, self.document_vectors)[0]
            else:
                # Fallback to TF-IDF
                query_vector = self.vectorizer.transform([query])
                similarities = cosine_similarity(query_vector, self.document_vectors)[0]
            
            # Get top k results
            top_indices = np.argsort(similarities)[::-1][:k]
            
            results = []
            for idx in top_indices:
                if similarities[idx] > 0.1:  # Minimum similarity threshold
                    results.append({
                        "content": self.documents[idx]['content'],
                        "metadata": self.documents[idx]['metadata'],
                        "similarity_score": float(similarities[idx]),
                        "rank": len(results) + 1
                    })
            
            return results
            
        except Exception as e:
            logger.error(f"Search failed: {e}")
            return []
    
    async def get_status(self) -> Dict[str, Any]:
        """Get system status"""
        return {
            "total_documents": len(self.documents),
            "embedding_model": "sentence-transformers" if self.embedding_model else "tfidf",
            "status": "operational"
        }