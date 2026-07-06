import json
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_lambda_handler():
    """Simple test to verify lambda function imports correctly"""
    try:
        from lambda_function import lambda_handler
        print("✅ Lambda function imports successfully")
    except Exception as e:
        print(f"❌ Import failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_lambda_handler()