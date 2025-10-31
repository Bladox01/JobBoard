from flask import Blueprint, request
from app.controllers.company_controller import CompanyController
from app.middleware.auth_middleware import token_required, admin_required

company_bp = Blueprint('companies', __name__)

# Routes publiques
@company_bp.route('/', methods=['GET'])
def get_companies():
    """
    Récupérer toutes les entreprises
    GET /companies
    """
    return CompanyController.get_all_companies()

@company_bp.route('/<int:company_id>', methods=['GET'])
def get_company(company_id):
    """
    Récupérer une entreprise par son ID
    GET /companies/123
    """
    return CompanyController.get_company_by_id(company_id)

@company_bp.route('/name/<name>', methods=['GET'])
def get_by_name(name):
    """
    Rechercher des entreprises par nom
    GET /companies/name/Google
    """
    return CompanyController.get_company_by_name(name)

@company_bp.route('/', methods=['POST'])
@admin_required
def create_company():
    """
    Créer une nouvelle entreprise (admin uniquement)
    POST /companies
    Body: {
        "name": "Google",
        "logo": "https://..."
    }
    """
    data = request.get_json()
    return CompanyController.create_company(data)

@company_bp.route('/<int:company_id>', methods=['PUT'])
@admin_required
def update_company(company_id):
    """
    Mettre à jour une entreprise (admin uniquement)
    PUT /companies/123
    Body: {
        "name": "Google Inc.",
        "logo": "https://..."
    }
    """
    data = request.get_json()
    return CompanyController.update_company(company_id, data)

@company_bp.route('/<int:company_id>', methods=['DELETE'])
@admin_required
def delete_company(company_id):
    """
    Supprimer une entreprise (admin uniquement)
    DELETE /companies/123
    """
    return CompanyController.delete_company(company_id)