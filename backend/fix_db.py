from database import engine, SessionLocal
import models
from auth import get_password_hash

def fix_database():
    db = SessionLocal()
    try:
        # Get all users
        users = db.query(models.User).all()
        print(f"Found {len(users)} users in database")
        
        for user in users:
            print(f"Checking user: {user.username}")
            # Check if password hash is malformed by trying to verify with a dummy password
            try:
                from auth import verify_password
                # This will fail if the hash is malformed
                verify_password("dummy", user.password)
                print(f"  ✓ User {user.username} has valid password hash")
            except Exception as e:
                print(f"  ✗ User {user.username} has malformed password hash: {e}")
                # Reset the password to a default one
                user.password = get_password_hash("password123")
                print(f"  → Reset password for {user.username} to 'password123'")
                # Mark that we need to commit changes
                needs_commit = True
        
        db.commit()
        print("Database fix completed!")
        
    except Exception as e:
        print(f"Error fixing database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    fix_database()
