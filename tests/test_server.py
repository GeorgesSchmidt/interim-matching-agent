"""Tests des outils du serveur MCP (sans appel au modèle de langage)."""
import pytest

from mcp_server import server


def test_liste_missions_contient_les_champs_attendus():
    missions = server.liste_missions()
    assert len(missions) > 0
    for mission in missions:
        assert {"id", "poste", "ville", "competences"} <= mission.keys()


def test_liste_cvs_renvoie_les_identifiants():
    assert "cv_001" in server.liste_cvs()


def test_lire_cv():
    assert "Karim" in server.lire_cv("cv_001")


@pytest.mark.parametrize("cv_id", ["../../.env", "cv_1", "cv_001.md", ""])
def test_lire_cv_refuse_un_identifiant_invalide(cv_id):
    with pytest.raises(ValueError):
        server.lire_cv(cv_id)


def test_lire_cv_refuse_un_cv_inexistant():
    with pytest.raises(ValueError):
        server.lire_cv("cv_999")


def test_enregistrer_matching(tmp_path, monkeypatch):
    monkeypatch.setattr(server, "DOSSIER_RESULTATS", tmp_path)
    message = server.enregistrer_matching("cv_001", "# Rapport de test")
    assert (tmp_path / "matching_cv_001.md").read_text(encoding="utf-8") == "# Rapport de test"
    assert "matching_cv_001.md" in message
