# Outils (serveur MCP `interim-matching`)

| Outil | Rôle |
|---|---|
| `liste_missions()` | Missions ouvertes (poste, secteur, ville, horaires, compétences, permis, durée) |
| `liste_cvs()` | Identifiants des CV (`cv_001`, `cv_002`…) |
| `lire_cv(cv_id)` | Contenu d'un CV |
| `enregistrer_matching(cv_id, rapport)` | Écrit le rapport dans `resultats/matching_<cv_id>.md` |

Les identifiants de CV sont contrôlés par le serveur : seul le format `cv_XXX` est accepté.