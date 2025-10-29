import requests
from bs4 import BeautifulSoup
import re

URL = "https://tiempo.com/madrid.htm"

response = requests.get(URL)

if response.status_code == 200:
    print("SUCCESS: Connection established to tiempo.com")
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    h1_tag = soup.find('h1')
    location = "Madrid"
    if h1_tag:
        title_text = h1_tag.get_text(strip=True)
        if "El Tiempo en " in title_text:
            location = title_text.replace("El Tiempo en ", "")
    
    temperature = None
    temperature_pattern = re.compile(r'\d{1,2}°')
    for text in soup.stripped_strings:
        if "/" not in text:
            match = temperature_pattern.search(text)
            if match:
                temperature = match.group()
                break
    
    description = None
    strong_tags = soup.find_all('strong')
    for tag in strong_tags:
        text = tag.get_text(strip=True)
        if any(word in text for word in ["Lluvia", "Nublado", "Despejado", "Soleado", "nuboso", "Cielo"]):
            description = text
            break
    
    if not description:
        section = soup.find('section')
        if section:
            for text in section.stripped_strings:
                if any(word in text for word in ["Lluvia", "Nublado", "Despejado", "Soleado", "nuboso", "Cielo"]):
                    description = text
                    break
    
    weather_data = {
        "location": location,
        "temperature": temperature if temperature else "N/A",
        "description": description if description else "N/A"
    }
    
    print(weather_data)
else:
    print(f"ERROR: Connection failed with status code: {response.status_code}")
