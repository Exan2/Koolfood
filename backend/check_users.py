from database import SessionLocal
import models

def check_users():
    db = SessionLocal()
    try:
        users = db.query(models.User).all()
        print(f"Found {len(users)} users in database:")
        for user in users:
            print(f"  - Username: {user.username}, Email: {user.email}")
            print(f"    Password hash: {user.password[:20]}...")
    except Exception as e:
        print(f"Error checking users: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    check_users()
