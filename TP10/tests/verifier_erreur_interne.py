"""Vérifie que la réponse publique ne divulgue pas une erreur interne."""

import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from api import main_securisee


class ErreurInterneTest(unittest.TestCase):
    def test_exception_du_modele(self):
        marqueur = "panne simulée du modèle"
        headers = {"X-API-Key": main_securisee.CLE_API.decode("utf-8")}
        transaction = {"montant": 1800, "anciennete": 30, "freq_24h": 4, "nuit": 1}

        with TestClient(main_securisee.app, raise_server_exceptions=False) as client:
            with patch.object(main_securisee.modele, "predict_proba", side_effect=RuntimeError(marqueur)):
                response = client.post("/v1/predict", headers=headers, json=transaction)

        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.text, "Internal Server Error")


if __name__ == "__main__":
    unittest.main()
