from app import create_app
from extensions import db
from models.user import User

# 创建应用上下文
app = create_app()

with app.app_context():
    print(">>> 开始重置密码...")

    # 1. 重置管理员密码
    admin = User.query.filter_by(username='admin').first()
    if admin:
        admin.set_password('123456') # 这会使用你本机的加密算法重新生成哈希
        print(f"✅ 用户 [admin] 密码已重置为: 123456")
    else:
        print("❌ 未找到用户 [admin]")

    # 2. 重置读者密码 (如果你有这个账号的话)
    reader = User.query.filter_by(username='reader').first()
    if reader:
        reader.set_password('123456')
        print(f"✅ 用户 [reader] 密码已重置为: 123456")
    
    # 3. 提交更改到数据库
    try:
        db.session.commit()
        print(">>> 数据库更新成功！现在请尝试登录。")
    except Exception as e:
        db.session.rollback()
        print(f"Error: {e}")