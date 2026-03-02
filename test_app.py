import requests
import time

# Wait a moment for the server to start
time.sleep(3)

try:
    # Test if the server is running
    response = requests.get('http://localhost:5000', timeout=5)
    if response.status_code == 200:
        print("✅ FinWell application is running successfully!")
        print("🌐 Open your browser and go to: http://localhost:5000")
        print("📱 The application features:")
        print("   - User registration and login")
        print("   - Financial profile management")
        print("   - AI-powered spending predictions")
        print("   - Interactive analytics dashboard")
        print("   - Personalized recommendations")
    else:
        print(f"❌ Server responded with status code: {response.status_code}")
except requests.exceptions.ConnectionError:
    print("❌ Could not connect to the server. Make sure the application is running.")
except Exception as e:
    print(f"❌ Error: {e}")
