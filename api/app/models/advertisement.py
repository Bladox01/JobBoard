class Advertisement:
    
    @staticmethod
    def get_all(conn):
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
SELECT 
    a.id, 
    a.title, 
    a.salary, 
    a.description, 
    a.city, 
    a.postal_code,
    a.job_type, 
    a.education, 
    a.company_id,
    c.name AS company_name,
    c.logo AS company_logo
FROM advertisements a
LEFT JOIN companies c ON a.company_id = c.id
ORDER BY a.id DESC        """)
        return cursor.fetchall()
    
    @staticmethod
    def get_by_id(conn, ad_id):
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT id, title, salary, description, city, postal_code, 
                   job_type, education, company_id
            FROM advertisements 
            WHERE id = %s
        """, (ad_id,))
        return cursor.fetchone()
    
    @staticmethod
    def get_by_field(conn, field, value):
        cursor = conn.cursor(dictionary=True)
        allowed_fields = ['title', 'company_id', 'job_type', 'postal_code', 
                         'education', 'city']
        
        if field not in allowed_fields:
            raise ValueError(f"Invalid field: {field}")
        
        # Pour les champs texte, utiliser LIKE, sinon =
        text_fields = ['title', 'city', 'education', 'job_type']
        
        if field in text_fields:
            query = f"""
                SELECT id, title, salary, description, city, postal_code, 
                       job_type, education, company_id
                FROM advertisements 
                WHERE {field} LIKE %s 
                ORDER BY id DESC
            """
            cursor.execute(query, (f"%{value}%",))
        else:
            query = f"""
                SELECT id, title, salary, description, city, postal_code, 
                       job_type, education, company_id
                FROM advertisements 
                WHERE {field} = %s 
                ORDER BY id DESC
            """
            cursor.execute(query, (value,))
        
        return cursor.fetchall()
    
    @staticmethod
    def create(conn, data):
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO advertisements 
            (title, salary, description, city, postal_code, job_type, education, company_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            data['title'],
            data.get('salary', 0.0),
            data['description'],
            data.get('city', ''),
            data.get('postal_code', ''),
            data.get('job_type', ''),
            data.get('education', ''),
            data['company_id']
        ))
        conn.commit()
        return cursor.lastrowid
    
    @staticmethod
    def update(conn, ad_id, data):
        fields = []
        values = []
        
        allowed_fields = ['title', 'salary', 'description', 'city', 
                         'postal_code', 'job_type', 'education']
        
        for field in allowed_fields:
            if field in data:
                fields.append(f"{field} = %s")
                values.append(data[field])
        
        if not fields:
            return False
        
        values.append(ad_id)
        query = f"UPDATE advertisements SET {', '.join(fields)} WHERE id = %s"
        
        cursor = conn.cursor()
        cursor.execute(query, values)
        conn.commit()
        return True
    
    @staticmethod
    def delete(conn, ad_id):
        cursor = conn.cursor()
        cursor.execute("DELETE FROM advertisements WHERE id = %s", (ad_id,))
        conn.commit()
        return True
    
    @staticmethod
    def search(conn, filters):
        """
        Recherche avancée avec filtres multiples
        filters = {
            'job_type': 'Full-time',
            'city': 'Paris',
            'education': 'Bachelor Degree',
            'min_salary': 30000,
            'max_salary': 50000
        }
        """
        cursor = conn.cursor(dictionary=True)
        
        query = """
            SELECT id, title, salary, description, city, postal_code, 
                   job_type, education, company_id
            FROM advertisements 
            WHERE 1=1
        """
        params = []
        
        if 'job_type' in filters:
            query += " AND job_type LIKE %s"
            params.append(f"%{filters['job_type']}%")
        
        if 'city' in filters:
            query += " AND city LIKE %s"
            params.append(f"%{filters['city']}%")
        
        if 'education' in filters:
            query += " AND education LIKE %s"
            params.append(f"%{filters['education']}%")
        
        if 'postal_code' in filters:
            query += " AND postal_code = %s"
            params.append(filters['postal_code'])
        
        if 'company_id' in filters:
            query += " AND company_id = %s"
            params.append(filters['company_id'])
        
        if 'min_salary' in filters:
            query += " AND salary >= %s"
            params.append(filters['min_salary'])
        
        if 'max_salary' in filters:
            query += " AND salary <= %s"
            params.append(filters['max_salary'])
        
        query += " ORDER BY id DESC"
        
        cursor.execute(query, params)
        return cursor.fetchall()