import requests
import json

# Configuration
API_BASE_URL = "https://test-misp.mameribj.com/"
# API_BASE_URL = "http://127.0.0.1:8000/"
API_TOKEN = "ryoZjfgI3qmKkq8fztraeEkrUoypdkIOPbDsuwkSmUatmksUbjJ02I8Zm8pYRBmG"  # Remplacez par votre token
# API_TOKEN = "IpMRvhBspnoyV32Nb9kmgBQj9BUcjKZpK6iOu0NGdfUwZ1gpoH0RgjtPTr2DjgSi"
# En-têtes
headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}

# Données à envoyer
data = {
    "titre": "Mon testtsttst",
    "type": "Registre Doc",
    "identifiant": "REF-0",
    "url_document": "https://u44437597.ct.sendgrid.net/ls/click?upn=u001.wGrgkZmmP4lshqQzAXZJktiRdRjYgOb5oyvkgBE3do3yzMrkLLYw4A2-2FzdxzpfpQGbRxE0adftv1neDPghz2veDqGpD6FiZ3Iu-2Bq1KCOV1tu-2FM5JQcZhf-2FO9NewozwkAsW1Q_1DubgTyQ-2F9j6NxWLuheRrV9qdhmQ94Oso-2B4OF0j8SWEn70u-2B6YfaSbGEjliQ8wIeFktKRAC3JLnv-2Fy2-2FtVuxrVfMoTWkRKZgenB7Aq5sBc5aiFPKYLiKemVvH54UOTlNTj1Dk1cNuHa7rrPTfAb8grHoG-2F4YYyy6ZS4-2FBL3axW9NRdR6yVQ89b93M-2BVT-2FCmGHM6oi5gbx0lQJr3wmiIMCg-3D-3D",
    "metadonnes": json.dumps({
        "auteur": "John Doe",
        "date_creation": "2025-10-23",
        "categorie": "Test"
    })
}

# Envoi de la requête
try:
    response = requests.post(
        f"{API_BASE_URL}/api/documents-store",
        headers=headers,
        json=data
    )
    
    # Affichage des résultats
    print(f"Status Code: {response.status_code}")
    print(f"\nRéponse:")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    
    # Vérification du succès
    if response.status_code in [200, 201]:
        print("\n✓ Requête réussie!")
    else:
        print(f"\n✗ Erreur: {response.status_code}")
        
except requests.exceptions.RequestException as e:
    print(f"Erreur lors de la requête: {e}")
except json.JSONDecodeError:
    print(f"Réponse reçue (non-JSON): {response.text}")