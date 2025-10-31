class Application:
    """
    Modèle Application — représente une candidature à une offre d'emploi.
    """
    
    @staticmethod
    def get_all(conn):
        """
        Récupère toutes les candidatures.
        """
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT 
                a.id,
                a.firstname,
                a.lastname,
                a.email,
                a.phone,
                a.motivation_letter,
                a.advertisement_id,
                adv.title AS job_title,
                adv.city AS job_city,
                adv.company_id,
                c.name AS company_name
            FROM applications a
            LEFT JOIN advertisements adv ON a.advertisement_id = adv.id
            LEFT JOIN companies c ON adv.company_id = c.id
            ORDER BY a.id DESC
        """)
        return cursor.fetchall()

    @staticmethod
    def get_by_id(conn, app_id):
        """
        Récupère une candidature par son ID.
        """
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT 
                id, firstname, lastname, email, phone, motivation_letter, advertisement_id
            FROM applications
            WHERE id = %s
        """, (app_id,))
        return cursor.fetchone()

    @staticmethod
    def get_by_advertisement(conn, advertisement_id):
        """
        Récupère toutes les candidatures pour une annonce donnée.
        """
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT 
                id, firstname, lastname, email, phone, motivation_letter
            FROM applications
            WHERE advertisement_id = %s
            ORDER BY id DESC
        """, (advertisement_id,))
        return cursor.fetchall()

    @staticmethod
    def create(conn, data):
        """
        Crée une nouvelle candidature.
        data = {
            "firstname": "Luk",
            "lastname": "Dupont",
            "email": "luk@luk",
            "phone": "1234",
            "motivation_letter": "Je suis très motivé pour ce poste",
            "advertisement_id": 12
        }
        """
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO applications 
            (firstname, lastname, email, phone, motivation_letter, advertisement_id)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            data.get('firstname'),
            data.get('lastname'),
            data.get('email'),
            data.get('phone'),
            data.get('motivation_letter'),
            data['advertisement_id']
        ))
        conn.commit()
        return cursor.lastrowid

    @staticmethod
    def delete(conn, app_id):
        """
        Supprime une candidature.
        """
        cursor = conn.cursor()
        cursor.execute("DELETE FROM applications WHERE id = %s", (app_id,))
        conn.commit()
        return True

    @staticmethod
    def search(conn, filters):
        """
        Recherche avancée de candidatures (ex: par email, nom, annonce…)
        filters = {
            "email": "luk@luk",
            "advertisement_id": 3
        }
        """
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM applications WHERE 1=1"
        params = []

        if 'email' in filters:
            query += " AND email LIKE %s"
            params.append(f"%{filters['email']}%")
        
        if 'firstname' in filters:
            query += " AND firstname LIKE %s"
            params.append(f"%{filters['firstname']}%")
        
        if 'lastname' in filters:
            query += " AND lastname LIKE %s"
            params.append(f"%{filters['lastname']}%")

        if 'advertisement_id' in filters:
            query += " AND advertisement_id = %s"
            params.append(filters['advertisement_id'])

        query += " ORDER BY id DESC"

        cursor.execute(query, params)
        return cursor.fetchall()
