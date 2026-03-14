{
    'name': 'Gestion Ecole',
    'version': '1.0',
    'category': 'Education',
    'summary': 'Gestion école',
    
    'depends': ['base'],
    
    'data': [
        'data/sequence_data.xml',
        'security/gestion_ecole_security.xml',
        'security/ir.model.access.csv',

        'views/accueil_views.xml',
        'views/eleve_views.xml',
        'views/classe_views.xml',
        'views/parent_views.xml',
        'views/examen_views.xml',
        'views/finance_views.xml',
        'views/administration_views.xml',
        'views/configuration_views.xml',
        'views/config_generale_views.xml',
        'views/professeur_views.xml',
        'views/matiere_views.xml',
        'views/note_views.xml',

        'views/menu_views.xml',
    ],
    
    'installable': True,
    'application': True,
}