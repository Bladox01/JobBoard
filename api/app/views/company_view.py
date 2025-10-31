class CompanyView:
    """
    Responsable du formatage et de la sérialisation des données entreprise
    """
    
    @staticmethod
    def format_company(company):
        """Formatte une entreprise"""
        if not company:
            return None
        
        return {
            'id': company.get('id'),
            'name': company.get('name'),
            'logo': company.get('logo')
        }
    
    @staticmethod
    def format_companies(companies):
        """Formatte une liste d'entreprises"""
        return [CompanyView.format_company(company) for company in companies]
    
    @staticmethod
    def success_response(data, message=None):
        response = {'success': True, 'data': data}
        if message:
            response['message'] = message
        return response
    
    @staticmethod
    def error_response(message):
        return {'success': False, 'message': message}