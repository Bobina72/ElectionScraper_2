Tento election scrapper zpracovává výsledky v pevně zadaném okresu, ke kterému přistupuje dle zadání. V rámci okrasu zpracuje všechny obce a do .csv souboru vypíše strukturovaná data pro každou obec:
KÓD OBCE || NÁZEV OBCE || POČET OPRÁVNĚNÝCH VOLIČŮ || POČET VYDANÝCH OBÁLEK || POČET PLATNÝCH HLASŮ || POČET HLASŮ STRANA 1 ... || ... POČET HLASŮ STRANA N

Projekt využívá knihovny requests, která slouží k jednoduchému odesílání HTTP požadavků a práci s webovými API a BeautifulSoup pro snadné parsování a extrakci dat z HTML a XML dokumentů.

--- PŘED SPUŠTĚNÍM ---
Vytvořit virutální prostředí
Nainstalovat balík "requests" (ve vývojovém prostředí, např. Visual Studio Code - pip install requests)
Nainstalovat balík "bs4" (pip install bs4)


-- SPUŠTĚNÍ --
Pro spuštění skriptu jsou vyžadovány argumenty. Skript se pouští příkazem (dle zadání):

python main.py <URL> <output_file.csv>

	Argument <URL> je pevný (https://www.volby.cz/pls/ps2017nss/ps3?xjazyk=CZ), kód obce je zadaný na pevno v kódu, v zadání nebyl upřesněn způsob otevření volebního okrsku, tento způsob tedy není vyloučen. Kód obce pro otevření je v tomto projektu definován jako "CZ0326" (to odpovídá Rokycanům).

	Argument <output_file.csv> je relativní cesta k souboru, do kterého se mají vypsat výsledky scrappingu. Soubor bude uložen do stejné složky, jako je skript main.py.

Spuštění:
-> python main.py https://www.volby.cz/pls/ps2017nss/ps3?xjazyk=CZ vystup.csv

výstupem v konzoli bude:

Načítám: https://www.volby.cz/pls/ps2017nss/ps3?xjazyk=CZ
Zpracovávám obec Bezděkov (541095)
Zpracovávám obec Břasy (559725)
Zpracovávám obec Březina (559733)
Zpracovávám obec Bujesily (559741)
Zpracovávám obec Bušovice (559750)
Zpracovávám obec Cekov (559768)
Zpracovávám obec Čilá (540927)
Zpracovávám obec Dobřív (559776)
Zpracovávám obec Drahoňův Újezd (530379)
.
.
.
Zápis dokončen.

bude vytvořen soubor vystup.csv s obsahem dle zadání.