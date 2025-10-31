class AdvertisementView:
    """
    Responsable du formatage et de la sérialisation des données d'annonce
    """
    
    @staticmethod
    def format_advertisement(ad):
        """Formatte une annonce"""
        if not ad:
            return None
        
        print(ad)
        
        return {
            'id': ad.get('id'),
            'title': ad.get('title'),
            'salary': float(ad.get('salary', 0)),
            'description': ad.get('description'),
            'city': ad.get('city'),
            'postal_code': ad.get('postal_code'),
            'job_type': ad.get('job_type'),
            'education': ad.get('education'),
            'company_id': ad.get('company_id'),
            'company_name': ad.get('company_name'),
            'company_logo': ad.get('company_logo'),
            'location': f"{ad.get('city', '')}, {ad.get('postal_code', '')}".strip(', ')
        }
    
    @staticmethod
    def format_advertisements(ads):
        """Formatte une liste d'annonces"""
        return [AdvertisementView.format_advertisement(ad) for ad in ads]
    
    @staticmethod
    def format_advertisement_detailed(ad, company=None):
        """Formatte une annonce avec les détails de l'entreprise"""
        formatted_ad = AdvertisementView.format_advertisement(ad)
        
        if company:
            from app.views.company_view import CompanyView
            formatted_ad['company'] = CompanyView.format_company(company)
        
        return formatted_ad
    
    @staticmethod
    def format_advertisement_summary(ad):
        """Formatte un résumé d'annonce (pour les listes)"""
        if not ad:
            return None
        
        return {
            'id': ad.get('id'),
            'title': ad.get('title'),
            'company_id': ad.get('company_id'),
            'job_type': ad.get('job_type'),
            'city': ad.get('city'),
            'salary': float(ad.get('salary', 0))
        }
    
    @staticmethod
    def success_response(data, message=None):
        response = {'success': True, 'data': data}
        if message:
            response['message'] = message
        return response
    
    @staticmethod
    def error_response(message):
        return {'success': False, 'message': message}
    
    @staticmethod
    def paginated_response(ads, page, per_page, total):
        """Réponse paginée"""
        return {
            'success': True,
            'data': AdvertisementView.format_advertisements(ads),
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': total,
                'pages': (total + per_page - 1) // per_page
            }
        }