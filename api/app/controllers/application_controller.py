from flask import jsonify
from app.models.application import Application
from app.views.application_view import ApplicationView
from app.utils.database import Database

class ApplicationController:
    """
    Gère la logique métier liée aux candidatures
    """

    @staticmethod
    def get_all_applications():
        conn = Database.get_connection()
        applications = Application.get_all(conn)
        formatted_applications = ApplicationView.format_applications(applications)
        return jsonify(ApplicationView.success_response(formatted_applications)), 200

    @staticmethod
    def get_application_by_id(application_id):
        conn = Database.get_connection()
        application = Application.get_by_id(conn, application_id)
        
        if not application:
            return jsonify(ApplicationView.error_response("Candidature non trouvée")), 404
        
        formatted_application = ApplicationView.format_application(application)
        return jsonify(ApplicationView.success_response(formatted_application)), 200

    @staticmethod
    def create_application(data):
        # Validation des champs requis
        required_fields = ["firstname", "lastname", "email", "phone", "advertisement_id"]
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify(ApplicationView.error_response(f"Le champ '{field}' est requis")), 400

        conn = Database.get_connection()

        try:
            application_id = Application.create(conn, data)
            return jsonify(ApplicationView.success_response(
                {"id": application_id},
                "Candidature créée avec succès"
            )), 201
        except Exception as e:
            print("❌ Erreur lors de la création d'une candidature :", e)
            return jsonify(ApplicationView.error_response("Erreur lors de la création de la candidature")), 500

    @staticmethod
    def update_application(application_id, data):
        conn = Database.get_connection()
        
        # Vérifie que la candidature existe
        application = Application.get_by_id(conn, application_id)
        if not application:
            return jsonify(ApplicationView.error_response("Candidature non trouvée")), 404

        try:
            Application.update(conn, application_id, data)
            updated_application = Application.get_by_id(conn, application_id)
            formatted = ApplicationView.format_application(updated_application)
            return jsonify(ApplicationView.success_response(
                formatted,
                "Candidature mise à jour avec succès"
            )), 200
        except Exception as e:
            print("❌ Erreur lors de la mise à jour :", e)
            return jsonify(ApplicationView.error_response("Erreur lors de la mise à jour")), 500

    @staticmethod
    def delete_application(application_id):
        conn = Database.get_connection()
        application = Application.get_by_id(conn, application_id)
        
        if not application:
            return jsonify(ApplicationView.error_response("Candidature non trouvée")), 404

        try:
            Application.delete(conn, application_id)
            return jsonify(ApplicationView.success_response(
                None,
                "Candidature supprimée avec succès"
            )), 200
        except Exception as e:
            print("❌ Erreur lors de la suppression :", e)
            return jsonify(ApplicationView.error_response("Erreur lors de la suppression")), 500

    @staticmethod
    def get_applications_by_user(user_id):
        conn = Database.get_connection()
        applications = Application.get_by_field(conn, "user_id", user_id)
        formatted = ApplicationView.format_applications(applications)
        return jsonify(ApplicationView.success_response(formatted)), 200

    @staticmethod
    def get_applications_by_advertisement(advertisement_id):
        conn = Database.get_connection()
        applications = Application.get_by_field(conn, "advertisement_id", advertisement_id)
        formatted = ApplicationView.format_applications(applications)
        return jsonify(ApplicationView.success_response(formatted)), 200
