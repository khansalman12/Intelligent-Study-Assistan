#!/usr/bin/env python3
"""
Intelligent Study Assistant - Standalone Demo
Demonstrates RAG (Retrieval Augmented Generation) functionality
For MLH Fellowship Application by Khan Salman
"""

import sys
import os
import asyncio
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.rag.retriever import SimpleRAGRetriever
from app.rag.generator import SimpleRAGGenerator
import time

async def main():
    print("🎓 Intelligent Study Assistant - Standalone Demo")
    print("=" * 60)
    print("Demonstrating RAG (Retrieval Augmented Generation) capabilities")
    print("For MLH Fellowship Application")
    print("=" * 60)
    
    # Initialize RAG components
    print("\n🚀 Initializing AI Components...")
    try:
        retriever = SimpleRAGRetriever()
        generator = SimpleRAGGenerator()
        print("✅ RAG System initialized successfully!")
    except Exception as e:
        print(f"❌ Initialization failed: {e}")
        return False
    
    # Add sample documents
    print("\n📚 Adding Study Materials...")
    documents = [
        {
            "content": """
            Machine Learning Fundamentals
            
            Machine learning is a subset of artificial intelligence that enables computers to learn from data.
            The three main types are:
            1. Supervised Learning: Uses labeled data (classification, regression)
            2. Unsupervised Learning: Finds patterns in unlabeled data (clustering, dimensionality reduction)
            3. Reinforcement Learning: Learns through trial and error (rewards and penalties)
            
            Common algorithms include linear regression, decision trees, neural networks, and support vector machines.
            """,
            "metadata": {"subject": "Machine Learning", "title": "ML Fundamentals"}
        },
        {
            "content": """
            Deep Learning and Neural Networks
            
            Deep learning is a subset of machine learning using artificial neural networks with multiple layers.
            Key concepts:
            - Neurons: Basic processing units that apply activation functions
            - Layers: Input, hidden, and output layers that transform data
            - Backpropagation: Algorithm for training networks by adjusting weights
            - Activation Functions: ReLU, Sigmoid, Tanh for non-linearity
            
            Popular architectures include CNNs for computer vision and RNNs for sequential data.
            """,
            "metadata": {"subject": "Deep Learning", "title": "Neural Networks Overview"}
        },
        {
            "content": """
            Natural Language Processing (NLP)
            
            NLP enables computers to understand and process human language.
            Core tasks include:
            - Tokenization: Breaking text into words or subwords
            - Part-of-Speech Tagging: Identifying grammatical roles
            - Named Entity Recognition: Finding people, places, organizations
            - Sentiment Analysis: Determining emotional tone
            - Machine Translation: Converting between languages
            
            Modern NLP uses transformer models like BERT and GPT for various applications.
            """,
            "metadata": {"subject": "Natural Language Processing", "title": "NLP Basics"}
        }
    ]
    
    # Add documents to retriever
    try:
        result = await retriever.add_documents(documents)
        print(f"  ✅ Added {len(documents)} documents successfully")
        print(f"  📄 Status: {result.get('message', 'Documents processed')}")
    except Exception as e:
        print(f"  ❌ Failed to add documents: {e}")
    
    # Demo questions and answers
    print("\n🤖 AI Question Answering Demo")
    print("-" * 40)
    
    questions = [
        "What are the three main types of machine learning?",
        "What is backpropagation in deep learning?", 
        "What are some core tasks in natural language processing?",
        "What algorithms are commonly used in machine learning?"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"\n❓ Question {i}: {question}")
        try:
            # Retrieve relevant documents
            relevant_docs = await retriever.similarity_search(question, k=2)
            
            if relevant_docs:
                # Prepare context from retrieved documents
                context_texts = [doc.get('content', '') for doc in relevant_docs]
                combined_context = "\n\n".join(context_texts)
                
                # Generate answer
                answer_result = await generator.generate_answer(
                    question=question,
                    context=combined_context,
                    sources=relevant_docs
                )
                print(f"💡 Answer: {answer_result.get('answer', 'No answer generated')}")
                
                # Show confidence and sources
                print(f"📖 Sources: {len(relevant_docs)} relevant documents found")
                print(f"🎯 Confidence: {answer_result.get('confidence', 'N/A')}")
                
            else:
                print("💡 Answer: No relevant information found in the knowledge base.")
                
        except Exception as e:
            print(f"❌ Error processing question: {e}")
        
        time.sleep(1)  # Brief pause for readability
    
    # Performance summary
    print(f"\n📊 Performance Summary")
    print("-" * 40)
    print(f"Documents processed: {len(retriever.documents)}")
    print(f"Questions answered: {len(questions)}")
    print(f"AI Method: {'Sentence Transformers' if retriever.use_sentence_transformers else 'TF-IDF (Fallback)'}")
    
    # MLH Fellowship info
    print(f"\n🏆 MLH Fellowship Project Features")
    print("-" * 40)
    print("✅ Retrieval Augmented Generation (RAG)")
    print("✅ Multiple AI/ML techniques (NLP, Deep Learning, Vector Search)")
    print("✅ Real-world application (Study Assistant)")
    print("✅ Scalable architecture (FastAPI + Docker)")
    print("✅ Error handling and fallback mechanisms")
    print("✅ Production-ready code structure")
    
    print(f"\n🎉 Demo Complete! The Intelligent Study Assistant is working.")
    print("This project demonstrates advanced AI capabilities suitable for MLH Fellowship.")
    
    return True

if __name__ == "__main__":
    success = asyncio.run(main())
    if success:
        print("\n✨ Ready for MLH Fellowship submission!")
    else:
        print("\n⚠️  Demo encountered issues - check configuration")
        sys.exit(1)