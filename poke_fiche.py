import requests
import json
from md_to_html import convert  # Assure-toi que ton autre fonction est dans md_to_html.py

# 1. Convertir l'input en entier (int) pour l'API
try:
    i = int(input("Quel numéro de pokemon ? "))
except ValueError:
    print("Veuillez entrer un nombre valide (ex: 25).")
    i = 1

def download_poke(id: int) -> dict:
    """Download the data of a pokemon from the pokeapi"""
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{id}")
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        return None

def poke_to_md(dico: dict):
    """Extrait les informations du Pokémon sous forme de valeurs simples (sans listes)"""
    if dico is None:
        return None, None, None, None, None
        
    nom = dico["name"]
    pv = dico["stats"][0]["base_stat"] 
    taille = dico["height"] / 10  # En mètres
    poids = dico["weight"] / 10   # En kg (attention, l'API donne le poids en hectogrammes)
    sorte = dico["types"][0]["type"]["name"]
    
    return nom, pv, taille, poids, sorte

def fiche_pokemon(id: int) -> None:
    dico = download_poke(id)
    if dico is None:
        return
        
    nom, pv, taille, poids, sorte = poke_to_md(dico)
    
    # Écriture du fichier Markdown
    with open("test.md", "w", encoding="utf-8") as fichier_cara:
        fichier_cara.write(f"## Présentation du Pokémon {nom} :\n\n")
        fichier_cara.write(f"- Points de vie : {pv} \n")
        fichier_cara.write(f"- Taille : {taille} m\n")
        fichier_cara.write(f"- Poids : {poids} kg\n")
        fichier_cara.write(f"- Type : {sorte} \n")
        
    # 2. Correction ici : on passe bien "test.md" à la fonction convert
    convert("test.md")

fiche_pokemon(i)
