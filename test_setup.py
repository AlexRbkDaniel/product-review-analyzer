#!/usr/bin/env python3
"""Test script to verify OpenAI API key and connection"""

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
import sys

# Load environment variables
load_dotenv('.env.local')


def test_api_key():
    """Test if API key is loaded"""
    api_key = os.getenv('OPENAI_API_KEY')

    if not api_key:
        print("❌ No API key found in .env.local")
        print("Please add your OpenAI API key to .env.local file")
        return False

    if api_key.startswith('your-openai'):
        print("⚠️  API key not configured")
        print("Please replace the placeholder with your actual OpenAI API key in .env.local")
        return False

    print(f"✅ API key loaded (starts with: {api_key[:10]}...)")
    return True


def test_openai_connection():
    """Test OpenAI API connection"""
    try:
        print("\n🔄 Testing OpenAI connection...")
        llm = ChatOpenAI(model='gpt-3.5-turbo', temperature=0.2)

        # Make a simple test call
        response = llm.invoke("Say 'Hello! API is working.'")
        print(f"✅ OpenAI API connected successfully!")
        print(f"📝 Test response: {response.content}")
        return True

    except Exception as e:
        print(f"❌ OpenAI API connection failed")
        print(f"Error: {str(e)}")
        return False


if __name__ == '__main__':
    print("=" * 60)
    print("Setup Test")
    print("=" * 60)

    # Test 1: API Key
    if not test_api_key():
        sys.exit(1)

    # Test 2: OpenAI Connection
    if not test_openai_connection():
        sys.exit(1)

    print("\n" + "=" * 60)
    print("🎉 All tests passed!")
    print("=" * 60)
