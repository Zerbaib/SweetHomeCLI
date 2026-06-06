#!:usr/bin/env python3
import urllib.request
import xml.etree.ElementTree as ET
import re
import os
import json
from datetime import datetime


def create_config():
    config_dir = os.path.join(os.path.dirname(__file__), "config")
    if not os.path.exists(config_dir):
        os.makedirs(config_dir, exist_ok=True)
    config_path = os.path.join(config_dir, "config.json")
    if not os.path.isfile(config_path):
        config = {
            "CITY": "CITY",
            "RSS_URL": "RSS_URL",
            "NB_ARTICLES": "5"
        }
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=4)

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), "config", "config.json")
    if os.path.isfile(config_path):
        with open(config_path, 'r') as f:
            config = json.load(f)
            return config.get("CITY"), config.get("RSS_URL"), int(config.get("NB_ARTICLES"))
    else:
        return "CITY", "RSS_URL", 3

def get_weather(city):
    try:
        url = f"https://fr.wttr.in/{city}?format=4"
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(request, timeout=5) as response:
            text = response.read().decode('utf-8').strip()
            if "<html" in text.lower():
                if 'class="term-container"' in text:
                    text = text.split('class="term-container">')[1].split('</div>')[0]
                    text = re.sub(r'<[^>]+>', '', text).strip()
                else:
                    return "[ERROR] Weather unavailable (site format changed)"
            return text
    except Exception:
        return "[ERROR] Unable to load weather"

def get_rss(url, limit):
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(request, timeout=5) as response:
            xml_data = response.read()
        root = ET.fromstring(xml_data)
        articles = []

        for item in root.findall('.//item')[:limit]:
            title = item.find('title').text
            articles.append(f" -> {title}")
            articles.append("")
        return articles
    except Exception as e:
        return f"[ERROR] Unable to load RSS feed ({e})"

def main():
    CYAN = "\033[96m"
    YELLOW = "\033[93m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

    date_info = datetime.now().strftime('%H:%M::%S - %A %d %B %Y')
    city, rss_url, nb_articles = load_config()

    print("\n" + "="*60)
    print(f"{BOLD}{CYAN} Hello Zerbaib!{RESET}  |  {date_info}")
    print("="*60)

    print(f"\n{BOLD}{YELLOW}[ WEATHER ]{RESET}")
    print(f" {get_weather(city)}")

    print(f"\n{BOLD}{YELLOW}[ NEWS ]{RESET}")
    infos = get_rss(rss_url, nb_articles)
    for article in infos:
        print(article)

    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    create_config()
    main()
