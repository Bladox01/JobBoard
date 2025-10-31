class ApplicationView:
    """
    Gère la mise en forme des données et des réponses pour les candidatures
    """

    @staticmethod
    def format_application(application):
        return {
            "id": application.get("id"),
            "firstname": application.get("firstname"),
            "lastname": application.get("lastname"),
            "email": application.get("email"),
            "phone": application.get("phone"),
            "motivation_letter": application.get("motivation_letter"),
            "advertisement_id": application.get("advertisement_id"),
            "created_at": application.get("created_at")
        }

    @staticmethod
    def format_applications(applications):
        return [ApplicationView.format_application(app) for app in applications]

    @staticmethod
    def success_response(data=None, message="Succès"):
        return {
            "success": True,
            "message": message,
            "data": data
        }

    @staticmethod
    def error_response(message="Erreur"):
        return {
            "success": False,
            "message": message
        }
