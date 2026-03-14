from odoo import models, fields

class ConfigGenerale(models.Model):
    _name = 'gestion_ecole.config_generale'
    _description = 'Configuration générale de l\'école'
    _rec_name = 'nom_ecole'

    nom_ecole = fields.Char(string="Nom de l'école", required=True, default="Mon École")
    slogan = fields.Char(string="Slogan / Devise")
    logo = fields.Binary(string="Logo")
    adresse = fields.Text(string="Adresse complète")
    telephone = fields.Char(string="Téléphone")
    fax = fields.Char(string="Fax")
    email = fields.Char(string="Email de contact")
    site_web = fields.Char(string="Site web")