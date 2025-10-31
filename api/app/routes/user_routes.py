from flask import Blueprint, request
from app.controllers.user_controller import UserController
from app.middleware.auth_middleware import token_required, admin_required, owner_required

user_bp = Blueprint('users', __name__)

@user_bp.route('/', methods=['GET'])
@admin_required
def get_users():
    return UserController.get_all_users()

@user_bp.route('/', methods=['POST'])
def create_user():
    data = request.get_json()
    from app import bcrypt
    return UserController.create_user(bcrypt, data)

@user_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    from app import bcrypt
    return UserController.login(bcrypt, data)

@user_bp.route('/<int:user_id>', methods=['GET'])
@token_required
@owner_required
def get_user(user_id):
    return UserController.get_user_by_id(user_id)

@user_bp.route('/me', methods=['GET'])
@token_required
def get_current_user():
    current_user_id = request.user.get('user_id')
    return UserController.get_user_by_id(current_user_id)

@user_bp.route('/firstname/<firstname>', methods=['GET'])
@token_required
def get_by_firstname(firstname):
    return UserController.get_user_by_field('firstname', firstname)

@user_bp.route('/lastname/<lastname>', methods=['GET'])
@token_required
def get_by_lastname(lastname):
    return UserController.get_user_by_field('lastname', lastname)

@user_bp.route('/username/<username>', methods=['GET'])
@token_required
def get_by_username(username):
    return UserController.get_user_by_field('username', username)

@user_bp.route('/email/<email>', methods=['GET'])
@token_required
def get_by_email(email):
    return UserController.get_user_by_field('email', email)

@user_bp.route('/phone/<phone>', methods=['GET'])
@token_required
def get_by_phone(phone):
    return UserController.get_user_by_field('phone', phone)

@user_bp.route('/<int:id>', methods=['PUT'])
@owner_required
def update_user(id):
    """
    Mettre à jour une annonce (admin uniquement)
    PUT /user/123
    """
    data = request.get_json()
    return UserController.update_user(id, data)