"""Serveur MCP qui expose les missions d'intérim et les CV (données fictives)
à un agent IA.

Outils proposés à l'agent :
- liste_missions : les missions ouvertes ;
- liste_cvs : les identifiants des CV disponibles ;
- lire_cv : le contenu d'un CV ;
- enregistrer_matching : écrit le rapport de matching d'un CV.

L'agent ne lit et n'écrit que dans le dossier du projet : les identifiants
reçus sont vérifiés avant tout accès au disque.
"""
import json
import re
from pathlib import Path

from mcp.server.mcpserver import MCPServer

RACINE = Path(__file__).resolve().parent.parent
DOSSIER_DONNEES = RACINE / "data"
DOSSIER_CVS = DOSSIER_DONNEES / "cvs"
DOSSIER_RESULTATS = RACINE / "resultats"
FORMAT_ID_CV = re.compile(r"^cv_\d{3}$")

mcp = MCPServer("interim-matching")


def _verifier_id_cv(cv_id: str) -> Path:
    """Chemin du CV, après contrôle de l'identifiant (ex. "cv_001").

    Refuse tout identifiant hors format pour empêcher l'agent de lire
    un autre fichier du disque (ex. "../../.env").
    """
    if not FORMAT_ID_CV.match(cv_id):
        raise ValueError(f"Identifiant de CV invalide : {cv_id!r}")
    chemin = DOSSIER_CVS / f"{cv_id}.md"
    if not chemin.exists():
        raise ValueError(f"CV introuvable : {cv_id}")
    return chemin


@mcp.tool()
def liste_missions() -> list[dict]:
    """Missions d'intérim ouvertes : poste, secteur, ville, horaires,
    compétences demandées, permis requis et durée."""
    with open(DOSSIER_DONNEES / "missions.json", encoding="utf-8") as fichier:
        return json.load(fichier)


@mcp.tool()
def liste_cvs() -> list[str]:
    """Identifiants des CV disponibles (ex. ["cv_001", "cv_002"])."""
    return sorted(chemin.stem for chemin in DOSSIER_CVS.glob("cv_*.md"))


@mcp.tool()
def lire_cv(cv_id: str) -> str:
    """Contenu d'un CV, à partir de son identifiant (ex. "cv_001")."""
    return _verifier_id_cv(cv_id).read_text(encoding="utf-8")


@mcp.tool()
def enregistrer_matching(cv_id: str, rapport: str) -> str:
    """Enregistre le rapport de matching d'un CV dans resultats/.

    Le rapport est une proposition : un recruteur le valide avant
    tout contact avec le candidat ou le client.
    """
    _verifier_id_cv(cv_id)
    DOSSIER_RESULTATS.mkdir(exist_ok=True)
    chemin = DOSSIER_RESULTATS / f"matching_{cv_id}.md"
    chemin.write_text(rapport, encoding="utf-8")
    return f"Rapport enregistré : resultats/{chemin.name}"


if __name__ == "__main__":
    mcp.run()
