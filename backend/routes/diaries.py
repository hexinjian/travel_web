from flask import Blueprint, request, jsonify
from models import db, Diary
from datetime import datetime

diaries_bp = Blueprint('diaries', __name__)

@diaries_bp.route('', methods=['GET'])
def get_diaries():
    diaries = Diary.query.all()
    return jsonify([diary.to_dict() for diary in diaries])

@diaries_bp.route('/<int:diary_id>', methods=['GET'])
def get_diary(diary_id):
    diary = Diary.query.get(diary_id)
    if not diary:
        return jsonify({'error': '日记不存在'}), 404
    return jsonify(diary.to_dict())

@diaries_bp.route('', methods=['POST'])
def create_diary():
    data = request.get_json()
    
    required_fields = ['title', 'content', 'user_id']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'缺少必填字段: {field}'}), 400
    
    diary = Diary(
        title=data['title'],
        content=data['content'],
        user_id=data['user_id'],
        place_id=data.get('place_id'),
        images=data.get('images'),
        video=data.get('video'),
        publish_status=data.get('publish_status', 'draft')
    )
    
    db.session.add(diary)
    db.session.commit()
    
    return jsonify(diary.to_dict()), 201

@diaries_bp.route('/<int:diary_id>', methods=['PUT'])
def update_diary(diary_id):
    diary = Diary.query.get(diary_id)
    if not diary:
        return jsonify({'error': '日记不存在'}), 404
    
    data = request.get_json()
    
    diary.title = data.get('title', diary.title)
    diary.content = data.get('content', diary.content)
    diary.place_id = data.get('place_id', diary.place_id)
    diary.images = data.get('images', diary.images)
    diary.video = data.get('video', diary.video)
    diary.publish_status = data.get('publish_status', diary.publish_status)
    
    db.session.commit()
    
    return jsonify(diary.to_dict())

@diaries_bp.route('/<int:diary_id>', methods=['DELETE'])
def delete_diary(diary_id):
    diary = Diary.query.get(diary_id)
    if not diary:
        return jsonify({'error': '日记不存在'}), 404
    
    db.session.delete(diary)
    db.session.commit()
    
    return jsonify({'message': '日记删除成功'})
