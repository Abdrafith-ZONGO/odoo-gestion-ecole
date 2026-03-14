from odoo import http

class GestionEcoleController(http.Controller):
    
    # Définition d'une route (URL) accessible depuis un navigateur
    # @http.route : décorateur qui crée une URL
    # '/gestion_ecole/acceuil' : l'URL (localhost:8069/gestion_ecole/acceuil)
    # auth='public' : accessible sans connexion (ou 'user' pour connectés)
    @http.route('/gestion_ecole/acceuil', auth='public')
    def page_acceuil(self, **kwargs):
        """
        PAGE D'ACCUEIL PUBLIQUE
        ------------------------
        Cette fonction est appelée quand un utilisateur visite l'URL.
        Retourne du HTML simple.
        
        **kwargs : paramètres supplémentaires de l'URL (?param=valeur)
        """
        return """
        <html>
            <head>
                <title>Gestion École - Accueil</title>
                <style>
                    body { font-family: Arial, sans-serif; margin: 40px; }
                    h1 { color: #2c3e50; }
                    p { color: #34495e; }
                </style>
            </head>
            <body>
                <h1>🏫 Bienvenue dans Gestion École</h1>
                <p>Module de gestion scolaire complet pour Odoo.</p>
                <p>Fonctionnalités :</p>
                <ul>
                    <li>Gestion des élèves</li>
                    <li>Gestion des examens</li>
                    <li>Gestion financière</li>
                    <li>Administration</li>
                    <li>Configuration</li>
                </ul>
                <p>Connectez-vous à Odoo pour utiliser le module.</p>
            </body>
        </html>
        """
    
    # Autre exemple : route avec authentification requise
    @http.route('/gestion_ecole/info', auth='user')
    def page_info(self, **kwargs):
        """
        PAGE D'INFORMATION (réservée aux utilisateurs connectés)
        """
        return """
        <html>
            <body>
                <h1>Informations du module</h1>
                <p>Cette page n'est accessible qu'aux utilisateurs connectés.</p>
            </body>
        </html>
        """