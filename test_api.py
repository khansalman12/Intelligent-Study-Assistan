#!/usr/bin/env python3
"""
Test script for the Intelligent Study Assistant API
"""

import requests
import json
import time

def test_api():
    base_url = "http://localhost:8000"
    
    print("🔍 Testing Intelligent Study Assistant API")
    print("=" * 50)
    
    # Test 1: Status endpoint
    try:
        print("1. Testing status endpoint...")
        response = requests.get(f"{base_url}/api/v1/status")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Status: {data.get('status')}")
            print(f"   📊 Documents processed: {data.get('documents_processed', 0)}")
            print(f"   ❓ Questions answered: {data.get('questions_answered', 0)}")
        else:
            print(f"   ❌ Status check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ Connection failed: {e}")
        return False
    
    # Test 2: Document upload
    try:
        print("\n2. Testing document upload...")
        
        # Create a test document
        test_content = """
        Machine Learning Basics
        
        Machine learning is a subset of artificial intelligence that enables computers to learn and make decisions from data without being explicitly programmed. There are three main types:
        
        1. Supervised Learning: Uses labeled data to train models
        2. Unsupervised Learning: Finds patterns in unlabeled data  
        3. Reinforcement Learning: Learns through trial and error
        
        Common algorithms include linear regression, decision trees, neural networks, and support vector machines.
        """
        
        files = {'file': ('test_document.txt', test_content, 'text/plain')}
        data = {'subject': 'Machine Learning'}
        
        response = requests.post(f"{base_url}/api/v1/upload", files=files, data=data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Upload successful: {result.get('message')}")
            document_id = result.get('document_id')
            print(f"   📄 Document ID: {document_id}")
        else:
            print(f"   ❌ Upload failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"   ❌ Upload test failed: {e}")
        return False
    
    # Test 3: Question answering
    try:
        print("\n3. Testing question answering...")
        
        question_data = {
            "question": "What are the three main types of machine learning?",
            "context_filter": "Machine Learning"
        }
        
        response = requests.post(f"{base_url}/api/v1/ask", data=question_data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Question answered successfully")
            print(f"   ❓ Question: {result.get('question')}")
            print(f"   💡 Answer: {result.get('answer')}")
            print(f"   🎯 Confidence: {result.get('confidence', 'N/A')}")
        else:
            print(f"   ❌ Question answering failed: {response.status_code}")
            print(f"   Response: {response.text}")
            
    except Exception as e:
        print(f"   ❌ Question test failed: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 API Test Complete!")
    return True

if __name__ == "__main__":
    # Wait a moment for server to be ready
    print("Waiting for server to be ready...")
    time.sleep(2)
    
    test_api()