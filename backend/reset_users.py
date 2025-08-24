from database import engine, SessionLocal
import models
from auth import get_password_hash

def reset_all_users():
    db = SessionLocal()
    try:
        # Delete all existing users
        users = db.query(models.User).all()
        print(f"Found {len(users)} users to delete")
        
        for user in users:
            print(f"Deleting user: {user.username}")
            db.delete(user)
        
        db.commit()
        print("All users deleted successfully!")
        
        # Create a test user with proper password hash
        test_user = models.User(
            username="testuser",
            email="test@example.com",
            password=get_password_hash("password123")
        )
        db.add(test_user)
        db.commit()
        print("Created test user: testuser / password123")
        
    except Exception as e:
        print(f"Error resetting users: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    reset_all_users()
