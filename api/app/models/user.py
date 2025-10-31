import jwt
from datetime import datetime, timedelta
from config.config import Config

class User:
    
    @staticmethod
    def get_all(conn):
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT id, lastname, firstname, username, phone, email, cv  
            FROM users
        """)
        return cursor.fetchall()
    
    @staticmethod
    def get_by_id(conn, user_id):
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT id, lastname, firstname, username, phone, email, cv  
            FROM users WHERE id = %s
        """, (user_id,))
        return cursor.fetchone()
    
    @staticmethod
    def get_by_field(conn, field, value):
        cursor = conn.cursor(dictionary=True)
        allowed_fields = ['firstname', 'lastname', 'username', 'phone', 'email']
        if field not in allowed_fields:
            raise ValueError(f"Invalid field: {field}")
        
        query = f"""
            SELECT id, lastname, firstname, username, phone, email, cv  
            FROM users WHERE {field} = %s
        """
        cursor.execute(query, (value,))
        return cursor.fetchall()
    
    @staticmethod
    def create(conn, bcrypt, data):
        password_hash = bcrypt.generate_password_hash(data['password'])
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO users (lastname, firstname, username, password, phone, email)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            data['lastname'], 
            data['firstname'], 
            data['username'], 
            password_hash, 
            data.get('phone', ''), 
            data['email']
        ))
        conn.commit()
        return cursor.lastrowid
    
    @staticmethod
    def update(conn, user_id, data):
        """Met à jour un utilisateur"""
        fields = []
        values = []
        
        allowed_fields = ['lastname', 'firstname', 'username', 'phone', 'email', 'cv']
        for field in allowed_fields:
            if field in data:
                fields.append(f"{field} = %s")
                values.append(data[field])
        
        if not fields:
            return False
        
        values.append(user_id)
        query = f"UPDATE users SET {', '.join(fields)} WHERE id = %s"
        
        cursor = conn.cursor()
        cursor.execute(query, values)
        conn.commit()
        return True
    
    @staticmethod
    def delete(conn, user_id):
        """Supprime un utilisateur"""
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
        conn.commit()
        return True
    
    @staticmethod
    def authenticate(conn, bcrypt, credentials):
        identifiant = credentials.get('username') or credentials.get('email')
        
        if not identifiant:
            return None
        
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, username, email, firstname, lastname, password
            FROM users
            WHERE username = %s OR email = %s
        """, (identifiant, identifiant))
        
        user = cursor.fetchone()
        
        if not user:
            return None
        
        user_id, username, email, firstname, lastname, password_hash = user
        
        if bcrypt.check_password_hash(password_hash, credentials['password']):
            payload = {
                'user_id': user_id,
                'username': username,
                'email': email,
                'exp': datetime.utcnow() + timedelta(hours=24),
                'iat': datetime.utcnow()
            }
            
            token = jwt.encode(payload, Config.SECRET_KEY, algorithm='HS256')
            
            from app.views.user_view import UserView
            return UserView.format_login_response(token, {
                'id': user_id,
                'username': username,
                'email': email,
                'firstname': firstname,
                'lastname': lastname
            })
        
        return None