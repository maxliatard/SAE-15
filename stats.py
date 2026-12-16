import markdown
import json 
import requests
from poke_fiche import download_poke
from md_to_html import convert

def get_database(): 
    """Télécharge, au format JSON, la liste des 50 premiers Pokémons
    de l’API"""
    database = {}
    for i in range(1,51):
        database[i] = download_poke(i)
    return database

#print(database[0]["name"])
def compute_statistics(dico):
    """Prend un dictionnaire de pokemon et renvoie la moyenne 
    des PV, des tailles et des poids des pokemons"""
    test_pv = []
    test_taille = [] 
    test_poids = []
    moyenne_pv = 0
    moyenne_taille = 0 
    moyenne_poids = 0

    for i in range(1,51):
        test_pv.append(dico[i]["stats"][0]["base_stat"]) 
        moyenne_pv = int(sum(test_pv) / len(test_pv))
        
        test_taille.append(dico[i]["height"])
        moyenne_taille = (sum(test_taille) / len(test_taille)) /10

        test_poids.append(dico[i]["weight"])
        moyenne_poids = int((sum(test_poids) / len(test_poids)) /10)
    return moyenne_pv, moyenne_taille, moyenne_poids

def dataset_to_md(moy_pv, moy_taille, moy_poids)-> None: 
    """Prend statistiques en argument et produit un fichier Markdown propre présentant les résultats."""
    
    with open("presentation_poke.md", "w", encoding="utf-8") as fichier_stats :
        fichier_stats.write("##Statistiques moyennes des Pokémons :\n\n")
        fichier_stats.write(f"#Points de vie moyen : {moy_pv} \n")
        fichier_stats.write(f"#Taille moyen : {moy_taille} m\n")
        fichier_stats.write(f"#Poids moyen : {moy_poids} kg\n")

def pokestats()-> None:
    """Utilise toutes les fonctions précédente pour télécharger les pokémons,
    calculer les statistiques, produit une synthèse Markdown et convertir le résultat 
    en HTML """
    moy_pv, moy_taille, moy_poids = compute_statistics(get_database())
    dataset_to_md(moy_pv, moy_taille, moy_poids)
    convert("presentation_poke.md")

print(pokestats())

















