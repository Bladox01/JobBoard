from flask import Blueprint, request
from app.controllers.application_controller import ApplicationController

ap_bp = Blueprint('ap_bp', __name__)

@ap_bp.route('/', methods=['GET'])
def get_all_applications():
    return ApplicationController.get_all_applications()

@ap_bp.route('/<int:application_id>', methods=['GET'])
def get_application_by_id(application_id):
    return ApplicationController.get_application_by_id(application_id)

@ap_bp.route('/', methods=['POST'])
def create_application():
    data = request.get_json()
    return ApplicationController.create_application(data)

@ap_bp.route('/<int:application_id>', methods=['PUT'])
def update_application(application_id):
    data = request.get_json()
    return ApplicationController.update_application(application_id, data)

@ap_bp.route('/<int:application_id>', methods=['DELETE'])
def delete_application(application_id):
    return ApplicationController.delete_application(application_id)

@ap_bp.route('/by_user/<int:user_id>', methods=['GET'])
def get_applications_by_user(user_id):
    return ApplicationController.get_applications_by_user(user_id)

@ap_bp.route('/by_advertisement/<int:advertisement_id>', methods=['GET'])
def get_applications_by_advertisement(advertisement_id):
    return ApplicationController.get_applications_by_advertisement(advertisement_id)
