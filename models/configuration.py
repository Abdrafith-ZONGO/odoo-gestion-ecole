from odoo import models, fields

class Configuration(models.Model):

    _name = 'gestion_ecole.configuration'
    _description = 'Paramètre de configuration'
    name = fields.Char(
        string='Nom du paramètre',
        required=True,
        help='Identifiant technique du paramètre'
    )
    valeur = fields.Char(
        string='Valeur',
        help='Valeur associée au paramètre'
    )
    description = fields.Text(
        string='Description',
        help='Explication de ce paramètre'
    )
    categorie = fields.Selection([
        ('general', 'Général'),
        ('scolaire', 'Scolaire'),
        ('financier', 'Financier'),
        ('securite', 'Sécurité'),
        ('autre', 'Autre')
    ], string='Catégorie', default='general')