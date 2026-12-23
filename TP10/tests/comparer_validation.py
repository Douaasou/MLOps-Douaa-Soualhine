"""Compare le traitement local d'un montant non numérique (étape 2)."""

import logging
import unittest

from fastapi.testclient import TestClient

from fastapi_app import app as fastapi_app
from flask_app import app as flask_app


class ValidationMontantTest(unittest.TestCase):
    def test_montant_non_numerique(self):
        donnees = {"montant": "abc", "anciennete": 30, "freq_24h": 4, "nuit": 1}
        with self.assertLogs(flask_app.logger, level=logging.ERROR):
            flask_response = flask_app.test_client().post("/predict", json=donnees)

        with TestClient(fastapi_app) as client:
            fastapi_response = client.post("/predict", json=donnees)

        self.assertEqual(flask_response.status_code, 500)
        self.assertEqual(fastapi_response.status_code, 422)
        self.assertEqual(fastapi_response.json()["detail"][0]["loc"], ["body", "montant"])


if __name__ == "__main__":
    unittest.main()
