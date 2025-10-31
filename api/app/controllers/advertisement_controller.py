from flask import jsonify
from app.models.advertisement import Advertisement
from app.models.company import Company
from app.views.advertisement_view import AdvertisementView
from app.utils.database import Database

class AdvertisementController:
    """
    Gère la logique métier liée aux annonces
    """
    
    @staticmethod
    def get_all_advertisements():
        conn = Database.get_connection()
        ads = Advertisement.get_all(conn)
        formatted_ads = AdvertisementView.format_advertisements(ads)
        return AdvertisementView.success_response(formatted_ads)
    
    @staticmethod
    def get_advertisement_by_id(ad_id):
        conn = Database.get_connection()
        ad = Advertisement.get_by_id(conn, ad_id)
        
        if not ad:
            return jsonify(AdvertisementView.error_response('Annonce non trouvée')), 404
        
        # Récupérer aussi l'entreprise associée
        company = None
        if ad.get('company_id'):
            company = Company.get_by_id(conn, ad['company_id'])
        
        formatted_ad = AdvertisementView.format_advertisement_detailed(ad, company)
        return jsonify(AdvertisementView.success_response(formatted_ad)), 200
    
    @staticmethod
    def get_advertisements_by_field(field, value):
        conn = Database.get_connection()
        ads = Advertisement.get_by_field(conn, field, value)
        formatted_ads = AdvertisementView.format_advertisements(ads)
        return AdvertisementView.success_response(formatted_ads)
    
    @staticmethod
    def create_advertisement(data):
        # Validation des données
        required_fields = ['title', 'description', 'company_id']
        for field in required_fields:
            if field not in data:
                return jsonify(AdvertisementView.error_response(f'Le champ {field} est requis')), 400
        
        conn = Database.get_connection()
        
        # Vérifier que l'entreprise existe
        company = Company.get_by_id(conn, data['company_id'])
        if not company:
            return jsonify(AdvertisementView.error_response('Entreprise non trouvée')), 404
        
        try:
            ad_id = Advertisement.create(conn, data)
            return jsonify(AdvertisementView.success_response(
                {'id': ad_id},
                'Annonce créée avec succès'
            )), 201
        except Exception as e:
            return jsonify(AdvertisementView.error_response('Erreur lors de la création')), 500
    
    @staticmethod
    def update_advertisement(ad_id, data):
        conn = Database.get_connection()
        
        # Vérifier que l'annonce existe
        ad = Advertisement.get_by_id(conn, ad_id)
        if not ad:
            return jsonify(AdvertisementView.error_response('Annonce non trouvée')), 404
        
        try:
            Advertisement.update(conn, ad_id, data)
            updated_ad = Advertisement.get_by_id(conn, ad_id)
            formatted_ad = AdvertisementView.format_advertisement(updated_ad)
            return jsonify(AdvertisementView.success_response(
                formatted_ad,
                'Annonce mise à jour avec succès'
            )), 200
        except Exception as e:
            return jsonify(AdvertisementView.error_response('Erreur lors de la mise à jour')), 500
    
    @staticmethod
    def delete_advertisement(ad_id):
        conn = Database.get_connection()
        
        ad = Advertisement.get_by_id(conn, ad_id)
        if not ad:
            return jsonify(AdvertisementView.error_response('Annonce non trouvée')), 404
        
        try:
            Advertisement.delete(conn, ad_id)
            return jsonify(AdvertisementView.success_response(
                None,
                'Annonce supprimée avec succès'
            )), 200
        except Exception as e:
            return jsonify(AdvertisementView.error_response('Erreur lors de la suppression')), 500
    
    @staticmethod
    def search_advertisements(filters):
        """
        Recherche avancée d'annonces avec filtres multiples
        filters = {
            'job_type': 'CDI',
            'city': 'Paris',
            'education': 'Bac+5',
            'min_salary': 30000
        }
        """
        conn = Database.get_connection()
        ads = Advertisement.search(conn, filters)
        formatted_ads = AdvertisementView.format_advertisements(ads)
        return jsonify(AdvertisementView.success_response(formatted_ads)), 200