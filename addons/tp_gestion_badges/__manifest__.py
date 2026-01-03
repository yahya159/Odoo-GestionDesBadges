{
    "name": "TP - Gestion des badges",
    "version": "17.0.1.0.0",
    "category": "Tools",
    "summary": "Gestion des badges et attribution de badges aux personnes",
    "depends": ["base", "contacts"],
    "data": [
        "security/ir.model.access.csv",
        "views/badge_views.xml",
        "views/assignment_views.xml",
        "views/menu.xml",
        "data/init_data.xml",
    ],
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}

