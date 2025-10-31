from flask import jsonify
from app.models.user import User
from app.views.user_view import UserView
from app.utils.database import Database

class UserController:
    """
    Gère la logique métier liée aux utilisateurs
    """
    
    @staticmethod
    def get_all_users():
        conn = Database.get_connection()
        users = User.get_all(conn)
        formatted_users = UserView.format_users(users)
        return jsonify(UserView.success_response(formatted_users)), 200
    
    @staticmethod
    def get_user_by_id(user_id):
        conn = Database.get_connection()
        user = User.get_by_id(conn, user_id)
        
        if not user:
            return jsonify(UserView.error_response('Utilisateur non trouvé')), 404
        
        formatted_user = UserView.format_user(user)
        return jsonify(UserView.success_response(formatted_user)), 200
    
    @staticmethod
    def get_user_by_field(field, value):
        conn = Database.get_connection()
        users = User.get_by_field(conn, field, value)
        formatted_users = UserView.format_users(users)
        return jsonify(UserView.success_response(formatted_users)), 200
    
    @staticmethod
    def create_user(bcrypt, data):
        # Validation des données
        required_fields = ['lastname', 'firstname', 'username', 'password', 'email']
        for field in required_fields:
            if field not in data:
                return jsonify(UserView.error_response(f'Le champ {field} est requis')), 400
        
        conn = Database.get_connection()
        
        try:
            user_id = User.create(conn, bcrypt, data)
            return jsonify(UserView.success_response(
                {'id': user_id}, 
                'Utilisateur créé avec succès'
            )), 201
        except Exception as e:
            return jsonify(UserView.error_response(
                'Username ou email déjà utilisé',
                'DUPLICATE_USER'
            )), 409
    
    @staticmethod
    def login(bcrypt, credentials):
        if 'password' not in credentials:
            return jsonify(UserView.error_response('Le mot de passe est requis')), 400
        
        if 'username' not in credentials and 'email' not in credentials:
            return jsonify(UserView.error_response('Username ou email requis')), 400
        
        conn = Database.get_connection()
        result = User.authenticate(conn, bcrypt, credentials)
        
        if result:
            return jsonify(result), 200
        else:
            return jsonify(UserView.error_response('Identifiants invalides')), 401
    
    @staticmethod
    def update_user(user_id, data):
        conn = Database.get_connection()
        
        # Vérifier que l'utilisateur existe
        user = User.get_by_id(conn, user_id)
        if not user:
            return jsonify(UserView.error_response('Utilisateur non trouvé')), 404
        
        # Mettre à jour
        try:
            User.update(conn, user_id, data)
            updated_user = User.get_by_id(conn, user_id)
            formatted_user = UserView.format_user(updated_user)
            return jsonify(UserView.success_response(
                formatted_user,
                'Utilisateur mis à jour avec succès'
            )), 200
        except Exception as e:
            return jsonify(UserView.error_response('Erreur lors de la mise à jour')), 500
    
    @staticmethod
    def delete_user(user_id):
        conn = Database.get_connection()
        
        user = User.get_by_id(conn, user_id)
        if not user:
            return jsonify(UserView.error_response('Utilisateur non trouvé')), 404
        
        try:
            User.delete(conn, user_id)
            return jsonify(UserView.success_response(
                None,
                'Utilisateur supprimé avec succès'
            )), 200
        except Exception as e:
            return jsonify(UserView.error_response('Erreur lors de la suppression')), 500