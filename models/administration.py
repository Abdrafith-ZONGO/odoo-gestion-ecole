from odoo import models, fields


class Administration(models.Model):
    _name = 'gestion_ecole.administration'
    _description = 'Document administratif'
    
    name = fields.Char(string='Titre du document', required=True)
    description = fields.Text(
        string='Description',
        help='Contenu détaillé du document'
    )
    date_document = fields.Date(
        string='Date du document',
        default=fields.Date.today
    )
    type_document = fields.Selection([
        ('circulaire', 'Circulaire'),
        ('arrete', 'Arrêté'),
        ('note_service', 'Note de service'),
        ('rapport', 'Rapport'),
        ('autre', 'Autre')
    ], string='Type de document')