from flask import Blueprint, request, jsonify
from models import db, Place
from datetime import datetime

places_bp = Blueprint('places', __name__)

@places_bp.route('', methods=['GET'])
def get_places():
    places = Place.query.all()
    return jsonify([place.to_dict() for place in places])

@places_bp.route('/<int:place_id>', methods=['GET'])
def get_place(place_id):
    place = Place.query.get(place_id)
    if not place:
        return jsonify({'error': '场所不存在'}), 404
    return jsonify(place.to_dict())

@places_bp.route('', methods=['POST'])
def create_place():
    data = request.get_json()
    
    required_fields = ['name']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'缺少必填字段: {field}'}), 400
    
    place = Place(
        name=data['name'],
        description=data.get('description'),
        address=data.get('address'),
        phone=data.get('phone'),
        website=data.get('website'),
        opening_hours=data.get('opening_hours'),
        price=data.get('price'),
        rating=data.get('rating', 0.0),
        image=data.get('image'),
        latitude=data.get('latitude'),
        longitude=data.get('longitude'),
        category=data.get('category')
    )
    
    db.session.add(place)
    db.session.commit()
    
    return jsonify(place.to_dict()), 201

@places_bp.route('/<int:place_id>', methods=['PUT'])
def update_place(place_id):
    place = Place.query.get(place_id)
    if not place:
        return jsonify({'error': '场所不存在'}), 404
    
    data = request.get_json()
    
    place.name = data.get('name', place.name)
    place.description = data.get('description', place.description)
    place.address = data.get('address', place.address)
    place.phone = data.get('phone', place.phone)
    place.website = data.get('website', place.website)
    place.opening_hours = data.get('opening_hours', place.opening_hours)
    place.price = data.get('price', place.price)
    place.rating = data.get('rating', place.rating)
    place.image = data.get('image', place.image)
    place.latitude = data.get('latitude', place.latitude)
    place.longitude = data.get('longitude', place.longitude)
    place.category = data.get('category', place.category)
    
    db.session.commit()
    
    return jsonify(place.to_dict())

@places_bp.route('/<int:place_id>', methods=['DELETE'])
def delete_place(place_id):
    place = Place.query.get(place_id)
    if not place:
        return jsonify({'error': '场所不存在'}), 404
    
    db.session.delete(place)
    db.session.commit()
    
    return jsonify({'message': '场所删除成功'})
