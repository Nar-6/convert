import requests
import sys

def get_exchange_rates():
    """
    Récupère les taux de change actuels avec base USD depuis open.er-api.com
    """
    url = "https://open.er-api.com/v6/latest/USD"
    response = requests.get(url)

    if response.status_code != 200:
        print("❌ Erreur de connexion à l'API :", response.status_code)
        sys.exit(1)

    data = response.json()
    if data.get("result") != "success":
        print("❌ Erreur API :", data)
        sys.exit(1)

    return data.get("rates", {}), data.get("time_last_update_utc")


def convert_currency_to_xof(currency_code):
    """
    Convertit 1 unité de la devise donnée en Franc CFA (XOF)
    """
    rates, update_time = get_exchange_rates()

    if "XOF" not in rates:
        print("❌ Le Franc CFA (XOF) n'est pas disponible dans les taux.")
        sys.exit(1)

    if currency_code not in rates:
        print(f"❌ Devise inconnue ou non prise en charge : {currency_code}")
        sys.exit(1)

    # 1 currency = (XOF / USD_to_currency)
    usd_to_xof = rates["XOF"]
    usd_to_currency = rates[currency_code]
    converted = usd_to_xof / usd_to_currency

    print(f"\nTaux mis à jour le : {update_time}")
    print(f"💱 1 {currency_code} = {converted:.2f} XOF\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("🔹 Utilisation : python convert_to_xof.py <CODE_DEVISE>")
        print("   Exemple : python convert_to_xof.py USD")
        sys.exit(0)

    currency_code = sys.argv[1].upper()
    convert_currency_to_xof(currency_code)
