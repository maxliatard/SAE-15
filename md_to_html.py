import markdown

def convert(nom_fichier: str) -> None:
    """Convertit un fichier Markdown en HTML"""
    # On lit le fichier passé en paramètre ("test.md")
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        contenu_fichier = fichier.read()

    convertion = markdown.markdown(contenu_fichier)
    
    page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pokémon</title>
</head>
<body>
    {convertion}
</body>
</html>"""

    # On écrit le résultat dans "fichier.html"
    with open("fichier.html", "w", encoding="utf-8") as fi:
        fi.write(page)
