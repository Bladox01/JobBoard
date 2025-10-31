from flask import Blueprint, request, render_template
from app.controllers.advertisement_controller import AdvertisementController
from app.middleware.auth_middleware import token_required, admin_required

ad_bp = Blueprint('advertisements', __name__)

# Routes publiques
@ad_bp.route('/', methods=['GET'])
def get_advertisements():
    """
    Récupérer toutes les annonces
    GET /advertisements
    """
    return AdvertisementController.get_all_advertisements()

@ad_bp.route('/<int:ad_id>', methods=['GET'])
def get_advertisement(ad_id):
    """
    Récupérer une annonce par son ID (avec détails de l'entreprise)
    GET /advertisements/123
    """
    return AdvertisementController.get_advertisement_by_id(ad_id)

@ad_bp.route('/title/<title>', methods=['GET'])
def get_by_title(title):
    """
    Rechercher des annonces par titre
    GET /advertisements/title/Developer
    """

    data_ad = AdvertisementController.get_advertisements_by_field('title', title)
    return render_template('advertisements.html', data=data_ad['data'])


@ad_bp.route('/title/', methods=['GET'])
def get_by_all():
    """
    Rechercher des annonces par titre
    GET /advertisements/title/Developer
    """

    data_ad = AdvertisementController.get_all_advertisements()

    return render_template('advertisements.html', data=data_ad['data'])

@ad_bp.route('/company_id/<int:company_id>', methods=['GET'])
def get_by_company(company_id):
    """
    Récupérer toutes les annonces d'une entreprise
    GET /advertisements/company_id/1
    """
    return AdvertisementController.get_advertisements_by_field('company_id', company_id)

@ad_bp.route('/job_type/<job_type>', methods=['GET'])
def get_by_job_type(job_type):
    """
    Rechercher des annonces par type de poste
    GET /advertisements/job_type/Full-time
    """
    return AdvertisementController.get_advertisements_by_field('job_type', job_type)

@ad_bp.route('/postal_code/<postal_code>', methods=['GET'])
def get_by_postal_code(postal_code):
    """
    Rechercher des annonces par code postal
    GET /advertisements/postal_code/75001
    """
    return AdvertisementController.get_advertisements_by_field('postal_code', postal_code)

@ad_bp.route('/education/<education>', methods=['GET'])
def get_by_education(education):
    """
    Rechercher des annonces par niveau d'éducation requis
    GET /advertisements/education/Bachelor Degree
    """
    return AdvertisementController.get_advertisements_by_field('education', education)

@ad_bp.route('/city/<city>', methods=['GET'])
def get_by_city(city):
    """
    Rechercher des annonces par ville
    GET /advertisements/city/Paris
    """
    return AdvertisementController.get_advertisements_by_field('city', city)

@ad_bp.route('/search', methods=['POST'])
def search_advertisements():
    """
    Recherche avancée d'annonces avec filtres multiples
    POST /advertisements/search
    Body: {
        "job_type": "Full-time",
        "city": "Paris",
        "education": "Bachelor Degree",
        "min_salary": 40000,
        "max_salary": 60000
    }
    """
    filters = request.get_json()
    return AdvertisementController.search_advertisements(filters)

# Routes protégées
@ad_bp.route('/', methods=['POST'])
@admin_required
def create_advertisement():
    """
    Créer une nouvelle annonce (admin uniquement)
    POST /advertisements
    Body: {
        "title": "Full Stack Developer",
        "salary": 45000.00,
        "description": "We are looking for...",
        "city": "Paris",
        "postal_code": "75001",
        "job_type": "Full-time",
        "education": "Bachelor Degree",
        "company_id": 1
    }
    """
    data = request.get_json()
    return AdvertisementController.create_advertisement(data)

@ad_bp.route('/<int:ad_id>', methods=['PUT'])
@admin_required
def update_advertisement(ad_id):
    """
    Mettre à jour une annonce (admin uniquement)
    PUT /advertisements/123
    """
    data = request.get_json()
    return AdvertisementController.update_advertisement(ad_id, data)

@ad_bp.route('/<int:ad_id>', methods=['DELETE'])
@admin_required
def delete_advertisement(ad_id):
    """
    Supprimer une annonce (admin uniquement)
    DELETE /advertisements/123
    """
    return AdvertisementController.delete_advertisement(ad_id)