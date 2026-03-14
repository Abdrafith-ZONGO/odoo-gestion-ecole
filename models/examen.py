from odoo import models, fields, api

class Examen(models.Model):
    _name = 'gestion_ecole.examen'
    _description = 'Examen'
    _order = 'date desc, classe_id, matiere_id'

    name = fields.Char(string="Nom de l'examen", required=True)
    type_examen = fields.Selection([
        ('devoir', 'Devoir'),
        ('composition', 'Composition'),
        ('examen', 'Examen final'),
        ('tp', 'TP'),
    ], string='Type', required=True, default='devoir')
    
    date = fields.Date(string='Date', required=True, default=fields.Date.today)
    coefficient = fields.Float(string='Coefficient', default=1.0, required=True)
    note_max = fields.Float(string='Note maximale', default=20)
    
    # Relations
    matiere_id = fields.Many2one('gestion_ecole.matiere', string='Matière', required=True)
    classe_id = fields.Many2one('gestion_ecole.classe', string='Classe', required=True)
    
    # Champ calculé pour l'affichage
    nom_complet = fields.Char(string='Examen', compute='_compute_nom_complet', store=True)
    
    @api.depends('name', 'matiere_id', 'classe_id')
    def _compute_nom_complet(self):
        for record in self:
            if record.matiere_id and record.classe_id:
                record.nom_complet = f"{record.name} - {record.matiere_id.nom} ({record.classe_id.name})"
            else:
                record.nom_complet = record.name