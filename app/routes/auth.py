from flask import Blueprint, request
from app.models.user import User
from app.extensions import db
from flask_jwt_extended import create_access_token
from app.utils.responses import success_response, error_response

auth = Blueprint('auth', __name__)

@auth.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    
    if not data or not data.get('username') or not data.get('email') or not data.get('password'):
        return error_response('Username, email and password are required', 400)
        
    if User.query.filter_by(username=data['username']).first():
        return error_response('Username already exists', 400)
        
    if User.query.filter_by(email=data['email']).first():
        return error_response('Email already exists', 400)
        
    new_user = User(
        username=data['username'],
        email=data['email']
    )
    new_user.set_password(data['password'])
    
    db.session.add(new_user)
    db.session.commit()
    
    return success_response(message='User created successfully', data={'user': new_user.to_dict()}, status_code=201)

@auth.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return error_response('Email and password are required', 400)
        
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not user.check_password(data['password']):
        return error_response('Invalid credentials', 401)
        
    access_token = create_access_token(identity=user.id)
    return success_response(message='Login successful', data={'access_token': access_token, 'user': user.to_dict()})
