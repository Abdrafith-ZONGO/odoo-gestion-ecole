from odoo import models, fields, api

class Note(models.Model):
    _name = 'gestion_ecole.note'
    _description = 'Note d\'examen'
    _rec_name = 'display_name'

    # Champs de sélection (pour faciliter la saisie)
    classe_id = fields.Many2one('gestion_ecole.classe', string='Classe')
    matiere_id = fields.Many2one('gestion_ecole.matiere', string='Matière')
    examen_id = fields.Many2one('gestion_ecole.examen', string='Examen', required=True)
    
    # Champs principaux
    eleve_id = fields.Many2one('gestion_ecole.eleve', string='Élève', required=True)
    note = fields.Float(string='Note', required=True)
    appreciation = fields.Text(string='Appréciation')
    
    # Champs informatifs
    date = fields.Date(related='examen_id.date', string='Date')
    
    # Champ calculé pour l'affichage
    display_name = fields.Char(string='Note', compute='_compute_display_name')
    
    @api.depends('eleve_id', 'examen_id', 'note')
    def _compute_display_name(self):
        for record in self:
            if record.eleve_id and record.examen_id:
                record.display_name = f"{record.eleve_id.nom_complet} - {record.examen_id.name} ({record.note})"
            else:
                record.display_name = "Note"
    
    # Filtres dynamiques
    @api.onchange('classe_id')
    def _onchange_classe_id(self):
        if self.classe_id:
            return {
                'domain': {
                    'matiere_id': [('classe_id', '=', self.classe_id.id)],
                    'examen_id': [('classe_id', '=', self.classe_id.id)],
                    'eleve_id': [('classe_id', '=', self.classe_id.id)]
                }
            }
        else:
            return {
                'domain': {
                    'matiere_id': [],
                    'examen_id': [],
                    'eleve_id': []
                }
            }
    
    @api.onchange('matiere_id')
    def _onchange_matiere_id(self):
        if self.matiere_id and self.classe_id:
            return {
                'domain': {
                    'examen_id': [
                        ('classe_id', '=', self.classe_id.id),
                        ('matiere_id', '=', self.matiere_id.id)
                    ]
                }
            }
    
    @api.constrains('note')
    def _check_note(self):
        for record in self:
            if record.note < 0:
                raise models.ValidationError("La note ne peut pas être négative.")
            if record.examen_id and record.note > record.examen_id.note_max:
                raise models.ValidationError(f"La note ne peut pas dépasser {record.examen_id.note_max}.")