from app import create_app
from models import db, User

app = create_app()

with app.app_context():
    # 检查用户表结构
    with db.engine.connect() as conn:
        result = conn.execute(db.text("DESCRIBE users"))
        columns = result.fetchall()
        print("Users table columns:")
        for col in columns:
            print(f"  {col[0]}: {col[1]}")
        
        # 检查是否有 location 和 bio 列
        column_names = [col[0] for col in columns]
        if 'location' not in column_names:
            print("\nERROR: 'location' column is missing!")
        if 'bio' not in column_names:
            print("ERROR: 'bio' column is missing!")
        
        # 检查是否有数据
        users = User.query.all()
        print(f"\nTotal users: {len(users)}")
        if users:
            print("First user:")
            user = users[0]
            print(f"  ID: {user.id}")
            print(f"  Username: {user.username}")
            print(f"  Email: {user.email}")
