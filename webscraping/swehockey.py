import requests
import json

from bs4 import BeautifulSoup


response = requests.get(lineup)
response.encoding = 'utf-8'  # Explicitly set encoding
print(f"Status code: {response.status_code}")
print(f"URL: {lineup}")

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Create Referees instance
    referees = Referees(soup)
    
    # Get head referees
    head_referees = referees.get_head_referees()
    print(f"\nHead Referees: {head_referees}")
    
    # Get linesmen
    linesmen = referees.get_linesmen()
    print(f"Linesmen: {linesmen}")