class Company:
    
    @staticmethod
    def get_all(conn):
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, name, logo FROM companies ORDER BY id")
        return cursor.fetchall()
    
    @staticmethod
    def get_by_id(conn, company_id):
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, name, logo FROM companies WHERE id = %s", (company_id,))
        return cursor.fetchone()
    
    @staticmethod
    def get_by_field(conn, field, value):
        cursor = conn.cursor(dictionary=True)
        allowed_fields = ['name']
        
        if field not in allowed_fields:
            raise ValueError(f"Invalid field: {field}")
        
        query = f"SELECT id, name, logo FROM companies WHERE {field} LIKE %s"
        cursor.execute(query, (f"%{value}%",))
        return cursor.fetchall()
    
    @staticmethod
    def create(conn, data):
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO companies (name, logo)
            VALUES (%s, %s)
        """, (
            data['name'],
            data.get('logo', '')
        ))
        conn.commit()
        return cursor.lastrowid
    
    @staticmethod
    def update(conn, company_id, data):
        fields = []
        values = []
        
        allowed_fields = ['name', 'logo']
        
        for field in allowed_fields:
            if field in data:
                fields.append(f"{field} = %s")
                values.append(data[field])
        
        if not fields:
            return False
        
        values.append(company_id)
        query = f"UPDATE companies SET {', '.join(fields)} WHERE id = %s"
        
        cursor = conn.cursor()
        cursor.execute(query, values)
        conn.commit()
        return True
    
    @staticmethod
    def delete(conn, company_id):
        cursor = conn.cursor()
        cursor.execute("DELETE FROM companies WHERE id = %s", (company_id,))
        conn.commit()
        return True