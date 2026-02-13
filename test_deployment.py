
import sys
import os

# Add local directory to path
sys.path.append(os.getcwd())

try:
    from api.index import app
    print("Flask app imported successfully.")
    
    with app.test_client() as client:
        response = client.get('/')
        if response.status_code == 200:
            print("Home route test passed.")
        else:
            print(f"Home route failed with status {response.status_code}")
            
        # Test Quantum API
        try:
            res_q = client.post('/api/quantum')
            if res_q.status_code == 200:
                print("Quantum API test passed.")
            else:
                print(f"Quantum API failed: {res_q.status_code}")
        except Exception as e:
            print(f"Quantum API error: {e}")

except ImportError as e:
    print(f"Import Error: {e}")
    print("Please install requirements using: pip install -r requirements.txt")
except Exception as e:
    print(f"General Error: {e}")
