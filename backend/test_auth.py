from database import SessionLocal
import models
from auth import verify_password, authenticate_user

def test_auth():
    db = SessionLocal()
    try:
        # Test password verification
        user = db.query(models.User).filter(models.User.username == "testuser").first()
        if user:
            print(f"Found user: {user.username}")
            print(f"Password hash: {user.password}")
            
            # Test password verification
            is_valid = verify_password("password123", user.password)
            print(f"Password verification result: {is_valid}")
            
            # Test full authentication
            auth_result = authenticate_user(db, "testuser", "password123")
            print(f"Authentication result: {auth_result}")
            
            if auth_result:
                print("✅ Authentication successful!")
            else:
                print("❌ Authentication failed!")
        else:
            print("User not found!")
            
    except Exception as e:
        print(f"Error testing auth: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    test_auth()
