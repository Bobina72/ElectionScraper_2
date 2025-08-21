# -*- coding: utf-8 -*-
"""
main.py - Elections Scraper
Author: Petra Peřinová
Email: perinova.petra@seznam.com
GitHub: https://github.com/Bobina72

Popis:
Skript scrapuje výsledky voleb pro zadaný územní celek (okres) na volby.cz.
Použití:
    python main.py <URL> <vystupni_soubor.csv>

Argumenty:
    1) URL stránky s přehledem obcí pro daný okrsek (např. https://www.volby.cz/pls/ps2017nss/ps3?xjazyk=CZ)
    2) Název výstupního CSV souboru (např. vysledky_okres.csv)
"""

import sys
import csv
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = ""
output_file = ""

def fetch_soup(url: str) -> BeautifulSoup:
    resp = requests.get(url)
    resp.encoding = 'utf8'
    resp.raise_for_status()
    print(f"Načítám: {url}")
    return BeautifulSoup(resp.text, 'html.parser')

def get_html(url):
    """Funkce, která vytvoří text ze vstupního HTML, které získá z argumentu <url>. Háčky, čárky => UTF8 """
    r = requests.get(url)
    r.encoding = "utf-8"
    return r.text


def make_soup(html):
    """Vytvoří BeautifulSoup objekt."""
    return BeautifulSoup(html, "html.parser")


def find_tables(soup):
    """Vrátí všechny tabulky na stránce."""
    return soup.find_all("table")


def table_rows(table):
    """Vrátí řádky tabulky."""
    return table.find_all("tr")


def cells(row):
    """Vrátí buňky řádku."""
    return row.find_all("td")


def get_town_rows(list_url):
    """Najde kód, název a url pro všechny obce na vstupní stránce. """
    soup = make_soup(get_html(list_url))
    rows = []
    for table in find_tables(soup):
        for row in table_rows(table):
            tds = cells(row)
            if len(tds) >= 2:
                kod_tag = tds[0].find("a")
                nazev = tds[1].get_text(strip=True)
                if kod_tag and "href" in kod_tag.attrs:
                    kod = kod_tag.get_text(strip=True)
                    url = urljoin(list_url, kod_tag["href"])
                    rows.append((kod, nazev, url))
    return rows


def basic_counts(obec_soup):
    """Z obce vytáhne počty: registrovaní, obálky, platné."""
    tab = obec_soup.find("table", class_="table")
    tr = table_rows(tab)[2]
    tds = cells(tr)
    volici = tds[3].get_text(strip=True)
    obalky = tds[4].get_text(strip=True)
    platne = tds[6].get_text(strip=True)
    return volici, obalky, platne


def party_tables(obec_soup):
    """Vrátí tabulky se stranami"""
    return find_tables(obec_soup)[1:]


def party_rows(party_table):
    """Vrátí řádky se stranami (bez hlavičky)."""
    return table_rows(party_table)[2:]


def scrape_one_town(kod, nazev, url):
    """Vrátí slovník (dictionary) s daty jedné obce + set názvů stran."""
    soup = make_soup(get_html(url))
    volici, obalky, platne = basic_counts(soup)

    data = {
        "code": kod,
        "location": nazev,
        "registered": volici,
        "envelopes": obalky,
        "valid": platne,
    }

    parties = set()
    for pt in party_tables(soup):
        for pr in party_rows(pt):
            tds = cells(pr)
            if len(tds) >= 3:
                nazev_strany = tds[1].get_text(strip=True)
                hlasy = tds[2].get_text(strip=True)
                data[nazev_strany] = hlasy
                parties.add(nazev_strany)

    return data, parties


def collect_all_towns(town_rows):
    """Projede všechny obce a nasbírá data + množinu všech stran."""
    all_data = []
    all_parties = set()
    for kod, nazev, url in town_rows:
        print(f"Zpracovávám obec {nazev} ({kod})")
        data, parties = scrape_one_town(kod, nazev, url)
        all_data.append(data)
        all_parties |= parties
    return all_data, all_parties


def build_header(parties):
    """Sestaví hlavičku CSV."""
    return ["code", "location", "registered", "envelopes", "valid"] + sorted(parties)


def write_csv(rows, header, output_file):
    """Zapíše CSV soubor."""
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        for r in rows:
            w.writerow(r)


def iterate_through_towns(list_url: str, output_file: str) -> None:
    """Hlavní funkce: získá obce, sešrotí data, zapíše CSV."""
    towns = get_town_rows(list_url)
    rows, parties = collect_all_towns(towns)
    header = build_header(parties)
    write_csv(rows, header, output_file)
    print("Zápis dokončen")

def election_scraper_fist_link_select(kod_in: str) -> str:
    """Funkce: hledání odkazu na zadaný kód obce"""
    soup = fetch_soup(BASE_URL)
    tables = soup.find_all('table')
    for table in tables:
        rows = table.find_all('tr')
        for row in rows:
            cells = row.find_all('td')
            if len(cells) >= 4:
                kod = cells[0].get_text(strip=True)
                nazev = cells[1].get_text(strip=True)
                if kod == kod_in:
                    odkaz_td = cells[3]
                    a_tag = odkaz_td.find('a')
                    if a_tag and 'href' in a_tag.attrs:
                        return urljoin(BASE_URL, a_tag['href'])

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Použití: python main.py <URL> <vystupni_soubor.csv>")
        sys.exit()
    
    BASE_URL = sys.argv[1]
    output_file = sys.argv[2]

    link1 = election_scraper_fist_link_select("CZ0326") # Nastavení kódu obce (způsob nebyl v zadání definován, není nutné vyhledávat náhodně a nastavení natvrdo není zadáním vyloučeno)
    iterate_through_towns(link1, output_file)
    
