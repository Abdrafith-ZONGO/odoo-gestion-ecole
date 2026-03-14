from odoo import models, fields, api

class Matiere(models.Model):
    _name = 'gestion_ecole.matiere'
    _description = 'Matière scolaire'
    _rec_name = 'nom_complet'  # ← Ajoute ceci
    _order = 'classe_id, nom'

    nom = fields.Char(string='Nom de la matière', required=True)
    coefficient = fields.Float(string='Coefficient', default=1.0, required=True)
    
    # Relations
    classe_id = fields.Many2one('gestion_ecole.classe', string='Classe', required=True)
    professeur_id = fields.Many2one('gestion_ecole.professeur', string='Professeur')
    
    # Champ calculé pour l'affichage
    nom_complet = fields.Char(string='Matière', compute='_compute_nom_complet', store=True)
    
    @api.depends('nom', 'classe_id')
    def _compute_nom_complet(self):
        for record in self:
            if record.classe_id:
                record.nom_complet = f"{record.nom} ({record.classe_id.name})"
            else:
                record.nom_complet = record.nom