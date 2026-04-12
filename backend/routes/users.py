from flask import Blueprint, request, jsonify
from models import db, User
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import datetime as dt
from config import Config

users_bp = Blueprint('users', __name__)

SECRET_KEY = Config.JWT_SECRET_KEY

def generate_token(user_id, username):
    payload = {
        'user_id': user_id,
        'username': username,
        'exp': dt.datetime.utcnow() + dt.timedelta(days=int(Config.JWT_EXPIRES_IN.replace('d', '')))
    }
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')

def decode_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

@users_bp.route('', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([user.to_dict() for user in users])

@users_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': '用户不存在'}), 404
    return jsonify(user.to_dict())

@users_bp.route('', methods=['POST'])
def create_user():
    data = request.get_json()
    
    required_fields = ['username', 'email', 'password_hash']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'缺少必填字段: {field}'}), 400
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': '用户名已存在'}), 400
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': '邮箱已存在'}), 400
    
    user = User(
        username=data['username'],
        email=data['email'],
        password_hash=data['password_hash'],
        nickname=data.get('nickname'),
        gender=data.get('gender'),
        birthday=datetime.strptime(data['birthday'], '%Y-%m-%d') if data.get('birthday') else None,
        phone=data.get('phone'),
        avatar=data.get('avatar')
    )
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify(user.to_dict()), 201

@users_bp.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404
    
    data = request.get_json()
    
    if 'username' in data and data['username'] != user.username:
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'code': 400, 'message': '用户名已存在'}), 400
    
    if 'email' in data and data['email'] != user.email:
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'code': 400, 'message': '邮箱已存在'}), 400
    
    user.username = data.get('username', user.username)
    user.email = data.get('email', user.email)
    user.password_hash = data.get('password_hash', user.password_hash)
    user.nickname = data.get('nickname', user.nickname)
    user.gender = data.get('gender', user.gender)
    user.birthday = datetime.strptime(data['birthday'], '%Y-%m-%d') if data.get('birthday') else user.birthday
    user.phone = data.get('phone', user.phone)
    user.avatar = data.get('avatar', user.avatar)
    user.location = data.get('location', user.location)
    user.bio = data.get('bio', user.bio)
    
    db.session.commit()
    
    return jsonify({
        'code': 200,
        'message': '更新成功',
        'data': user.to_dict()
    })

@users_bp.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': '用户不存在'}), 404
    
    db.session.delete(user)
    db.session.commit()
    
    return jsonify({'message': '用户删除成功'})

@users_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if not data:
        return jsonify({'code': 400, 'message': '请求数据不能为空'}), 400
    
    required_fields = ['username', 'email', 'password']
    for field in required_fields:
        if field not in data:
            return jsonify({'code': 400, 'message': f'缺少必填字段: {field}'}), 400
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'code': 400, 'message': '用户名已存在'}), 400
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'code': 400, 'message': '邮箱已存在'}), 400
    
    user = User(
        username=data['username'],
        email=data['email'],
        password_hash=generate_password_hash(data['password']),
        nickname=data.get('nickname'),
        gender=data.get('gender'),
        birthday=datetime.strptime(data['birthday'], '%Y-%m-%d') if data.get('birthday') else None,
        phone=data.get('phone'),
        avatar=data.get('avatar'),
        location=data.get('location'),
        bio=data.get('bio')
    )
    
    db.session.add(user)
    db.session.commit()
    
    token = generate_token(user.id, user.username)
    
    return jsonify({
        'code': 200,
        'message': '注册成功',
        'data': {
            'token': token,
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'nickname': user.nickname,
                'avatar': user.avatar,
                'phone': user.phone,
                'location': user.location,
                'bio': user.bio
            }
        }
    }), 200

@users_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({'code': 400, 'message': '用户名和密码不能为空'}), 400
    
    user = User.query.filter_by(username=data['username']).first()
    
    if not user or not check_password_hash(user.password_hash, data['password']):
        return jsonify({'code': 401, 'message': '用户名或密码错误'}), 401
    
    token = generate_token(user.id, user.username)
    
    return jsonify({
        'code': 200,
        'message': '登录成功',
        'data': {
            'token': token,
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'nickname': user.nickname,
                'avatar': user.avatar,
                'phone': user.phone,
                'location': user.location,
                'bio': user.bio
            }
        }
    }), 200

@users_bp.route('/profile', methods=['GET'])
def get_profile():
    auth_header = request.headers.get('Authorization')
    
    if not auth_header:
        return jsonify({'code': 401, 'message': '未授权'}), 401
    
    try:
        token = auth_header.split(' ')[1]
        payload = decode_token(token)
        
        if not payload:
            return jsonify({'code': 401, 'message': 'token无效或已过期'}), 401
        
        user = User.query.get(payload['user_id'])
        
        if not user:
            return jsonify({'code': 404, 'message': '用户不存在'}), 404
        
        return jsonify({
            'code': 200,
            'message': '获取成功',
            'data': user.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'code': 500, 'message': str(e)}), 500

@users_bp.route('/change-password', methods=['POST'])
def change_password():
    auth_header = request.headers.get('Authorization')
    
    if not auth_header:
        return jsonify({'code': 401, 'message': '未授权'}), 401
    
    try:
        token = auth_header.split(' ')[1]
        payload = decode_token(token)
        
        if not payload:
            return jsonify({'code': 401, 'message': 'token无效或已过期'}), 401
        
        user = User.query.get(payload['user_id'])
        
        if not user:
            return jsonify({'code': 404, 'message': '用户不存在'}), 404
        
        data = request.get_json()
        
        if not data or 'old_password' not in data or 'new_password' not in data:
            return jsonify({'code': 400, 'message': '缺少必填字段: old_password, new_password'}), 400
        
        if not check_password_hash(user.password_hash, data['old_password']):
            return jsonify({'code': 400, 'message': '原密码错误'}), 400
        
        user.password_hash = generate_password_hash(data['new_password'])
        db.session.commit()
        
        return jsonify({'code': 200, 'message': '密码修改成功'}), 200
        
    except Exception as e:
        return jsonify({'code': 500, 'message': str(e)}), 500

@users_bp.route('/avatar', methods=['POST'])
def upload_avatar():
    auth_header = request.headers.get('Authorization')
    
    if not auth_header:
        return jsonify({'code': 401, 'message': '未授权'}), 401
    
    try:
        token = auth_header.split(' ')[1]
        payload = decode_token(token)
        
        if not payload:
            return jsonify({'code': 401, 'message': 'token无效或已过期'}), 401
        
        user = User.query.get(payload['user_id'])
        
        if not user:
            return jsonify({'code': 404, 'message': '用户不存在'}), 404
        
        if 'avatar' not in request.files and 'avatar' not in request.form:
            return jsonify({'code': 400, 'message': '缺少头像文件'}), 400
        
        avatar_url = request.form.get('avatar') or request.files['avatar'].filename
        
        import os
        from werkzeug.utils import secure_filename
        
        if 'avatar' in request.files:
            file = request.files['avatar']
            if file.filename != '':
                filename = secure_filename(file.filename)
                upload_folder = 'uploads'
                if not os.path.exists(upload_folder):
                    os.makedirs(upload_folder)
                file_path = os.path.join(upload_folder, filename)
                file.save(file_path)
                avatar_url = filename
        
        user.avatar = avatar_url
        db.session.commit()
        
        from flask import url_for
        avatar_full_url = f'/uploads/{avatar_url}'
        
        return jsonify({
            'code': 200,
            'message': '头像上传成功',
            'data': {'avatar': avatar_full_url}
        }), 200
        
    except Exception as e:
        return jsonify({'code': 500, 'message': str(e)}), 500

@users_bp.route('/stats', methods=['GET'])
def get_user_stats():
    auth_header = request.headers.get('Authorization')
    
    if not auth_header:
        return jsonify({'code': 401, 'message': '未授权'}), 401
    
    try:
        token = auth_header.split(' ')[1]
        payload = decode_token(token)
        
        if not payload:
            return jsonify({'code': 401, 'message': 'token无效或已过期'}), 401
        
        user = User.query.get(payload['user_id'])
        
        if not user:
            return jsonify({'code': 404, 'message': '用户不存在'}), 404
        
        total_diaries = len(user.diaries)
        published_diaries = len([d for d in user.diaries if d.publish_status == 'published'])
        total_places = len(set([d.place_id for d in user.diaries if d.place_id]))
        
        from datetime import datetime
        total_days = 0
        for diary in user.diaries:
            if diary.created_at:
                total_days += 1
        
        stats = {
            'total_diaries': total_diaries,
            'published_diaries': published_diaries,
            'draft_diaries': total_diaries - published_diaries,
            'total_places': total_places,
            'total_days': total_days
        }
        
        return jsonify({
            'code': 200,
            'message': '获取成功',
            'data': stats
        }), 200
        
    except Exception as e:
        return jsonify({'code': 500, 'message': str(e)}), 500

@users_bp.route('/logout', methods=['POST'])
def logout():
    auth_header = request.headers.get('Authorization')
    
    if not auth_header:
        return jsonify({'code': 401, 'message': '未授权'}), 401
    
    try:
        token = auth_header.split(' ')[1]
        payload = decode_token(token)
        
        if not payload:
            return jsonify({'code': 401, 'message': 'token无效或已过期'}), 401
        
        return jsonify({
            'code': 200,
            'message': '登出成功'
        }), 200
        
    except Exception as e:
        return jsonify({'code': 500, 'message': str(e)}), 500

@users_bp.route('/trips', methods=['GET'])
def get_user_trips():
    auth_header = request.headers.get('Authorization')
    
    if not auth_header:
        return jsonify({'code': 401, 'message': '未授权'}), 401
    
    try:
        token = auth_header.split(' ')[1]
        payload = decode_token(token)
        
        if not payload:
            return jsonify({'code': 401, 'message': 'token无效或已过期'}), 401
        
        user = User.query.get(payload['user_id'])
        
        if not user:
            return jsonify({'code': 404, 'message': '用户不存在'}), 404
        
        trips = []
        for diary in user.diaries:
            trips.append({
                'id': diary.id,
                'destination': diary.place.name if diary.place else '未知地点',
                'date': str(diary.created_at)[:10],
                'days': 1,
                'budget': '未知',
                'companions': 1
            })
        
        return jsonify({
            'code': 200,
            'message': '获取成功',
            'data': trips
        }), 200
        
    except Exception as e:
        return jsonify({'code': 500, 'message': str(e)}), 500

@users_bp.route('/diaries', methods=['GET'])
def get_user_diaries():
    auth_header = request.headers.get('Authorization')
    
    if not auth_header:
        return jsonify({'code': 401, 'message': '未授权'}), 401
    
    try:
        token = auth_header.split(' ')[1]
        payload = decode_token(token)
        
        if not payload:
            return jsonify({'code': 401, 'message': 'token无效或已过期'}), 401
        
        user = User.query.get(payload['user_id'])
        
        if not user:
            return jsonify({'code': 404, 'message': '用户不存在'}), 404
        
        diaries = [diary.to_dict() for diary in user.diaries]
        
        return jsonify({
            'code': 200,
            'message': '获取成功',
            'data': diaries
        }), 200
        
    except Exception as e:
        return jsonify({'code': 500, 'message': str(e)}), 500

@users_bp.route('/favorites', methods=['GET'])
def get_user_favorites():
    auth_header = request.headers.get('Authorization')
    
    if not auth_header:
        return jsonify({'code': 401, 'message': '未授权'}), 401
    
    try:
        token = auth_header.split(' ')[1]
        payload = decode_token(token)
        
        if not payload:
            return jsonify({'code': 401, 'message': 'token无效或已过期'}), 401
        
        user = User.query.get(payload['user_id'])
        
        if not user:
            return jsonify({'code': 404, 'message': '用户不存在'}), 404
        
        favorites = []
        for diary in user.diaries:
            if diary.publish_status == 'published':
                favorites.append({
                    'id': diary.id,
                    'title': diary.title,
                    'image': diary.place.image if diary.place else '',
                    'category': diary.place.category if diary.place else '日记',
                    'date': str(diary.created_at)[:10]
                })
        
        return jsonify({
            'code': 200,
            'message': '获取成功',
            'data': favorites
        }), 200
        
    except Exception as e:
        return jsonify({'code': 500, 'message': str(e)}), 500
