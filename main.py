#!:usr/bin/env python3
import urllib.request
import xml.etree.ElementTree as ET
import re
from datetime import datetime

VILLE = "Belfort"
RSS_URL = "https://www.lemonde.fr/rss/une.xml"
NB_ARTICLES = 5

def obtenir_meteo(ville):
    try:
        url = f"https://fr.wttr.in/{ville}?format=4"
        requete = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(requete, timeout=5) as reponse:
            texte = reponse.read().decode('utf-8').strip()
            if "<html" in texte.lower():
                if 'class="term-container"' in texte:
                    texte = texte.split('class="term-container">')[1].split('</div>')[0]
                    texte = re.sub(r'<[^>]+>', '', texte).strip()
                else:
                    return "[ERROR] Meteo indosponible (changement de format du site)"
            return texte
    except Exception:
        return "[ERROR] Impossible de charger la meteo"

def obtenir_rss(url, limite):
    try:
        requete = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(requete, timeout=5) as reponse:
            donnees_xml = reponse.read()
        racine = ET.fromstring(donnees_xml)
        articles = []

        for item in racine.findall('.//item')[:limite]:
            titre = item.find('title').text
            articles.append(f" -> {titre}")
            articles.append("")
        return articles
    except Exception as e:
        return f"[ERROR] Impossible de charger le flux RSS ({e})"

def main():
    CYAN = "\033[96m"
    JAUNE = "\033[93m"
    GRAS = "\033[1m"
    RESET = "\033[0m"

    DATES_INFO = datetime.now().strftime('%H:%M::%S - %A %d %B %Y')

    print("\n" + "="*60)
    print(f"{GRAS}{CYAN} Bonjour Zerbaib !{RESET}  |  {DATES_INFO}")
    print("="*60)

    print(f"\n{GRAS}{JAUNE}[ METEO ]{RESET}")
    print(f" {obtenir_meteo(VILLE)}")

    print(f"\n{GRAS}{JAUNE}[LES ACTUALITES ]{RESET}")
    infos = obtenir_rss(RSS_URL, NB_ARTICLES)
    for article in infos:
        print(article)

    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
