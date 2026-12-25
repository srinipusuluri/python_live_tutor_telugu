"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) | పాఠం 128: 08. Website డేటా సేకరణ (Website Data Extractor)

ఒక webpage నుంచి headings, links తీసి, వాటిని క్రమబద్ధమైన (structured) CSV data గా save చేయండి.

Run చేయడానికి:  python A1_08_website_data_extractor.py

ఆశించిన output (Expected output):
    Example output:
    Fetching real website content from: https://quotes.toscrape.com
    Successfully saved 67 rows to real_page_data.csv!
    (followed by the first 15 rows of the file)
"""

# pip install requests beautifulsoup4
import csv
import requests
from bs4 import BeautifulSoup

# scraping test చేయడానికే తయారుచేసిన ఒక నిజమైన, చిన్న public website
url = "https://quotes.toscrape.com"
print(f"Fetching real website content from: {url}")

# internet లేకపోవడం లాంటి సమస్యలను try/except పట్టుకుంటుంది, కాబట్టి program crash అవ్వదు
try:
    # web page ను download చేస్తుంది
    response = requests.get(url, timeout=10)

    # Status code 200 అంటే page సరిగ్గా load అయింది
    if response.status_code == 200:
        # response.text అనేది raw HTML, BeautifulSoup దాన్ని వెతకడానికి వీలుగా మారుస్తుంది
        html = response.text
        soup = BeautifulSoup(html, "html.parser")

        # దొరికినవి ఇక్కడ సేకరిస్తుంది
        rows = []

        # headings (h1, h2, h3) తీసుకుంటుంది
        for heading in soup.find_all(["h1", "h2", "h3"]):
            # get_text() HTML tags తీసేసి మాటలు మాత్రమే ఉంచుతుంది
            rows.append(("heading", heading.get_text(strip=True), ""))

        # సమాచారం ఇంకా ఎక్కువగా ఉండటానికి కొన్ని quotes ను నేరుగా తీసుకుంటుంది (తరచుగా span class="text")
        for quote in soup.find_all("span", class_="text"):
            rows.append(("quote", quote.get_text(strip=True), ""))

        # hyperlinks, అవి వెళ్లే URLs ను తీసుకుంటుంది
        for link in soup.find_all("a", href=True):
            # కొన్ని links లో మాటలు ఉండవు, అప్పుడు placeholder వాడుతుంది
            link_text = link.get_text(strip=True) or "[No Text]"
            # relative URLs ను పూర్తి URLs గా మారుస్తుంది
            href = link["href"]
            if href.startswith("/"):
                href = url + href
            rows.append(("link", link_text, href))

        # దొరికినవి CSV file లో save చేస్తుంది
        csv_filename = "real_page_data.csv"
        with open(csv_filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            # ముందు column పేర్లు, తర్వాత దొరికిన ప్రతి దానికి ఒక line
            writer.writerow(["type", "text", "url"])
            writer.writerows(rows)

        print(f"Successfully saved {len(rows)} rows to {csv_filename}!\n")

        # దొరికిన వాటిలో మొదటి 15 rows చూపిస్తుంది
        print(f"--- First 15 Saved Rows from {csv_filename} ---")
        # ఏమి రాసిందో check చేయడానికి file ను మళ్లీ తెరుస్తుంది
        with open(csv_filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
            for line in lines[:16]:  # Header + 15 rows చూపిస్తుంది
                print(line.strip())
    else:
        print(f"Failed to retrieve page. Status code: {response.status_code}")

# పైన ఏదైనా తప్పు జరిగితే కారణం చూపిస్తుంది
except Exception as e:
    print(f"An error occurred while scraping the website: {e}")
