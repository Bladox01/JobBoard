from flask import jsonify
from app.models.company import Company
from app.views.company_view import CompanyView
from app.utils.database import Database

class CompanyController:
    """
    Gère la logique métier liée aux entreprises
    """
    
    @staticmethod
    def get_all_companies():
        conn = Database.get_connection()
        companies = Company.get_all(conn)
        formatted_companies = CompanyView.format_companies(companies)
        return jsonify(CompanyView.success_response(formatted_companies)), 200
    
    @staticmethod
    def get_company_by_id(company_id):
        conn = Database.get_connection()
        company = Company.get_by_id(conn, company_id)
        
        if not company:
            return jsonify(CompanyView.error_response('Entreprise non trouvée')), 404
        
        formatted_company = CompanyView.format_company(company)
        return jsonify(CompanyView.success_response(formatted_company)), 200
    
    @staticmethod
    def create_company(data):
        # Validation des données
        required_fields = ['name', 'email']
        for field in required_fields:
            if field not in data:
                return jsonify(CompanyView.error_response(f'Le champ {field} est requis')), 400
        
        conn = Database.get_connection()
        
        try:
            company_id = Company.create(conn, data)
            return jsonify(CompanyView.success_response(
                {'id': company_id},
                'Entreprise créée avec succès'
            )), 201
        except Exception as e:
            return jsonify(CompanyView.error_response('Erreur lors de la création')), 500
    
    @staticmethod
    def update_company(company_id, data):
        conn = Database.get_connection()
        
        # Vérifier que l'entreprise existe
        company = Company.get_by_id(conn, company_id)
        if not company:
            return jsonify(CompanyView.error_response('Entreprise non trouvée')), 404
        
        try:
            Company.update(conn, company_id, data)
            updated_company = Company.get_by_id(conn, company_id)
            formatted_company = CompanyView.format_company(updated_company)
            return jsonify(CompanyView.success_response(
                formatted_company,
                'Entreprise mise à jour avec succès'
            )), 200
        except Exception as e:
            return jsonify(CompanyView.error_response('Erreur lors de la mise à jour')), 500
    
    @staticmethod
    def delete_company(company_id):
        conn = Database.get_connection()
        
        company = Company.get_by_id(conn, company_id)
        if not company:
            return jsonify(CompanyView.error_response('Entreprise non trouvée')), 404
        
        try:
            Company.delete(conn, company_id)
            return jsonify(CompanyView.success_response(
                None,
                'Entreprise supprimée avec succès'
            )), 200
        except Exception as e:
            return jsonify(CompanyView.error_response('Erreur lors de la suppression')), 500
    
    @staticmethod
    def get_company_by_name(name):
        conn = Database.get_connection()
        companies = Company.get_by_field(conn, 'name', name)
        formatted_companies = CompanyView.format_companies(companies)
        return jsonify(CompanyView.success_response(formatted_companies)), 200
    
    @staticmethod
    def get_company_by_city(city):
        conn = Database.get_connection()
        companies = Company.get_by_field(conn, 'city', city)
        formatted_companies = CompanyView.format_companies(companies)
        return jsonify(CompanyView.success_response(formatted_companies)), 200