"""
Simplified RAG Response Generator
Basic answer generation using retrieved context
"""

import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import re

logger = logging.getLogger(__name__)

class SimpleRAGGenerator:
    """Simplified response generator for RAG system"""
    
    def __init__(self):
        self.initialized = False
        
    async def initialize(self):
        """Initialize the generator"""
        try:
            logger.info("Initializing Simple RAG Generator...")
            self.initialized = True
            logger.info("RAG Generator initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize RAG Generator: {e}")
            raise
    
    async def generate_answer(
        self,
        question: str,
        context: str,
        sources: List[Dict[str, Any]],
        max_length: int = 500
    ) -> Dict[str, Any]:
        """Generate answer using retrieved context"""
        try:
            logger.info(f"Generating answer for: {question[:50]}...")
            
            if not context.strip():
                return self._generate_fallback_response(question)
            
            # Simple extractive approach - find relevant sentences
            answer = self._extract_relevant_answer(question, context)
            
            return {
                "answer": answer,
                "confidence": 0.8 if answer != "No relevant information found." else 0.1,
                "primary_method": "extractive",
                "sources": sources,
                "context_used": len(context) > 0,
                "timestamp": datetime.now().isoformat(),
                "question": question
            }
            
        except Exception as e:
            logger.error(f"Answer generation failed: {e}")
            return self._generate_fallback_response(question)
    
    def _extract_relevant_answer(self, question: str, context: str) -> str:
        """Extract relevant answer from context"""
        try:
            # Split context into sentences
            sentences = re.split(r'[.!?]+', context)
            sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
            
            # Look for question keywords in sentences
            question_words = set(question.lower().split())
            question_words.discard('what')
            question_words.discard('how')
            question_words.discard('why')
            question_words.discard('when')
            question_words.discard('where')
            question_words.discard('is')
            question_words.discard('are')
            
            best_sentences = []
            for sentence in sentences:
                sentence_words = set(sentence.lower().split())
                overlap = len(question_words.intersection(sentence_words))
                if overlap > 0:
                    best_sentences.append((sentence, overlap))
            
            if best_sentences:
                # Sort by relevance and take top sentences
                best_sentences.sort(key=lambda x: x[1], reverse=True)
                answer = ". ".join([s[0] for s in best_sentences[:3]])
                return answer.strip()
            
            # If no specific match, return first few sentences
            if sentences:
                return ". ".join(sentences[:2]).strip()
            
            return "No relevant information found."
            
        except Exception as e:
            logger.error(f"Answer extraction failed: {e}")
            return "Unable to extract answer from context."
    
    def _generate_fallback_response(self, question: str) -> Dict[str, Any]:
        """Generate fallback response when no context is available"""
        return {
            "answer": "I don't have enough information in my knowledge base to answer this question. Please upload relevant study materials first.",
            "confidence": 0.1,
            "primary_method": "fallback",
            "sources": [],
            "context_used": False,
            "timestamp": datetime.now().isoformat(),
            "question": question,
            "suggestion": "Try uploading documents related to this topic."
        }
    
    async def summarize_content(
        self, 
        content: str, 
        max_length: int = 150,
        summary_type: str = "academic"
    ) -> Dict[str, Any]:
        """Generate basic summaries"""
        try:
            logger.info(f"Generating {summary_type} summary...")
            
            # Simple extractive summarization
            sentences = re.split(r'[.!?]+', content)
            sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
            
            # Take first few sentences as summary
            if len(sentences) <= 3:
                summary_text = ". ".join(sentences)
            else:
                summary_text = ". ".join(sentences[:3])
            
            # Ensure summary is within length limit
            if len(summary_text) > max_length:
                summary_text = summary_text[:max_length] + "..."
            
            return {
                "summary": summary_text,
                "original_length": len(content),
                "summary_length": len(summary_text),
                "compression_ratio": len(summary_text) / len(content) if len(content) > 0 else 0,
                "summary_type": summary_type,
                "method": "extractive"
            }
            
        except Exception as e:
            logger.error(f"Summarization failed: {e}")
            return {
                "summary": "Failed to generate summary",
                "error": str(e),
                "summary_type": summary_type
            }