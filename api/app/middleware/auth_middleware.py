import jwt
from functools import wraps
from flask import request, jsonify
from config.config import Config
from app.utils.database import Database

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        
        if not token:
            return jsonify({'success': False, 'message': 'Token manquant'}), 401
        
        try:
            payload = jwt.decode(token, Config.SECRET_KEY, algorithms=['HS256'])
            request.user = payload
            return f(*args, **kwargs)
        except jwt.ExpiredSignatureError:
            return jsonify({'success': False, 'message': 'Token expiré'}), 403
        except jwt.InvalidTokenError:
            return jsonify({'success': False, 'message': 'Token invalide'}), 403
    
    return decorated

def owner_required(f):
    @wraps(f)
    def decorated(user_id, *args, **kwargs):
        # Récupérer l'ID depuis le JWT (stocké par token_required)
        current_user_id = request.user.get('user_id')
        
        # Convertir en int si nécessaire
        if isinstance(current_user_id, str):
            current_user_id = int(current_user_id)
        
        # Vérifier que c'est bien le propriétaire
        if current_user_id != user_id:
            return jsonify({
                'success': False,
                'message': 'Accès refusé - Vous ne pouvez accéder qu\'à votre propre profil'
            }), 403
        
        return f(user_id, *args, **kwargs)
    
    return decorated

def admin_required(f):
    @wraps(f)
    @token_required
    def decorated(*args, **kwargs):
        user_id = request.user.get('user_id')
        conn = Database.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM admins WHERE user_id = %s", (user_id,))
        admin = cursor.fetchone()
        
        if not admin:
            return jsonify({'success': False, 'message': 'Accès non autorisé'}), 403
        
        return f(*args, **kwargs)
    
    return decorated