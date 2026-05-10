import os
import sys
import requests


SHOP_URL = os.environ.get("SHOPIFY_SHOP_URL", "").rstrip("/")
ACCESS_TOKEN = os.environ.get("SHOPIFY_ACCESS_TOKEN", "")
API_VERSION = os.environ.get("SHOPIFY_API_VERSION", "2024-01")


def test_connection():
    if not SHOP_URL or not ACCESS_TOKEN:
        print("ERREUR: Variables d'environnement manquantes.")
        print("  SHOPIFY_SHOP_URL    – ex: https://monshop.myshopify.com")
        print("  SHOPIFY_ACCESS_TOKEN – token d'accès Admin API")
        sys.exit(1)

    url = f"{SHOP_URL}/admin/api/{API_VERSION}/shop.json"
    headers = {"X-Shopify-Access-Token": ACCESS_TOKEN, "Content-Type": "application/json"}

    print(f"Test de connexion → {SHOP_URL}")
    resp = requests.get(url, headers=headers, timeout=10)
    resp.raise_for_status()
    shop = resp.json()["shop"]
    print(f"  Connexion OK — boutique : {shop['name']} ({shop['email']})")
    return headers


def list_two_products(headers):
    url = f"{SHOP_URL}/admin/api/{API_VERSION}/products.json?limit=2&fields=id,title,status,variants"
    resp = requests.get(url, headers=headers, timeout=10)
    resp.raise_for_status()
    products = resp.json()["products"]

    print(f"\n{len(products)} produit(s) récupéré(s) :\n")
    for p in products:
        price = p["variants"][0]["price"] if p.get("variants") else "N/A"
        print(f"  ID      : {p['id']}")
        print(f"  Titre   : {p['title']}")
        print(f"  Statut  : {p['status']}")
        print(f"  Prix    : {price}")
        print()


if __name__ == "__main__":
    headers = test_connection()
    list_two_products(headers)
