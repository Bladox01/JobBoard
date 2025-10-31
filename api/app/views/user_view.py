from datetime import datetime

class UserView:
    """
    Responsable du formatage et de la sérialisation des données utilisateur
    """
    
    @staticmethod
    def format_user(user):
        """Formatte un seul utilisateur pour la réponse API"""
        if not user:
            return None
        
        return {
            'id': user.get('id'),
            'lastname': user.get('lastname'),
            'firstname': user.get('firstname'),
            'username': user.get('username'),
            'email': user.get('email'),
            'phone': user.get('phone'),
            'cv': user.get('cv'),
            'full_name': f"{user.get('firstname')} {user.get('lastname')}"
        }
    
    @staticmethod
    def format_users(users):
        """Formatte une liste d'utilisateurs"""
        return [UserView.format_user(user) for user in users]
    
    @staticmethod
    def format_user_profile(user, include_sensitive=False):
        """Formatte le profil complet d'un utilisateur"""
        data = UserView.format_user(user)
        
        if include_sensitive:
            # Ajouter des infos sensibles si nécessaire
            data['created_at'] = user.get('created_at')
            data['updated_at'] = user.get('updated_at')
        
        return data
    
    @staticmethod
    def format_login_response(token, user):
        """Formatte la réponse de connexion"""
        return {
            'success': True,
            'token': token,
            'user': {
                'id': user['id'],
                'username': user['username'],
                'email': user['email'],
                'firstname': user['firstname'],
                'lastname': user['lastname']
            }
        }
    
    @staticmethod
    def success_response(data, message=None):
        """Réponse de succès standardisée"""
        response = {
            'success': True,
            'data': data
        }
        if message:
            response['message'] = message
        return response
    
    @staticmethod
    def error_response(message, code=None):
        """Réponse d'erreur standardisée"""
        response = {
            'success': False,
            'message': message
        }
        if code:
            response['error_code'] = code
        return response
    
    @staticmethod
    def paginated_response(users, page, per_page, total):
        """Réponse paginée"""
        return {
            'success': True,
            'data': UserView.format_users(users),
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': total,
                'pages': (total + per_page - 1) // per_page
            }
        }