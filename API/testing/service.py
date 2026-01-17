"""
Business logic for retrieving Tunisian family name history.
Reads from surnames.csv and country_codes.csv database files.
"""
import csv
import os
from functools import lru_cache

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SURNAMES_FILE = os.path.join(BASE_DIR, 'surnames.csv')
COUNTRY_CODES_FILE = os.path.join(BASE_DIR, 'country_codes.csv')

# Tunisia country code
TUNISIA_CODE = 'TN'


@lru_cache(maxsize=1)
def load_country_codes():
    """Load country codes mapping from CSV file."""
    country_map = {}
    try:
        with open(COUNTRY_CODES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                country_map[row['country_code']] = row['country_name']
    except Exception as e:
        print(f"Error loading country codes: {e}")
    return country_map


@lru_cache(maxsize=1)
def load_tunisian_surnames():
    """
    Load all Tunisian surnames from the CSV file.
    Returns a dictionary with surname as key and aggregated data as value.
    """
    surnames = {}
    try:
        with open(SURNAMES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Only process Tunisian surnames
                if row['country'] == TUNISIA_CODE:
                    surname = row['surname'].strip()
                    if surname:  # Skip empty surnames
                        surname_lower = surname.lower()
                        count = int(row['count']) if row['count'] else 0
                        
                        if surname_lower in surnames:
                            # Aggregate counts for same surname
                            surnames[surname_lower]['count'] += count
                            # Keep the most common capitalization
                            if count > surnames[surname_lower]['max_count']:
                                surnames[surname_lower]['display_name'] = surname
                                surnames[surname_lower]['max_count'] = count
                        else:
                            surnames[surname_lower] = {
                                'display_name': surname,
                                'count': count,
                                'max_count': count
                            }
    except Exception as e:
        print(f"Error loading surnames: {e}")
    return surnames


def get_surname_rank(surname_lower: str, surnames_db: dict) -> str:
    """Calculate the rank of a surname based on count."""
    if surname_lower not in surnames_db:
        return None
    
    # Sort by count to get rank
    sorted_surnames = sorted(surnames_db.items(), key=lambda x: x[1]['count'], reverse=True)
    for rank, (name, _) in enumerate(sorted_surnames, 1):
        if name == surname_lower:
            return f"#{rank} most common in Tunisia"
    return None


def generate_history(surname: str, count: int, rank_info: str) -> str:
    """Generate a contextual history paragraph for the surname."""
    popularity = ""
    if count > 100000:
        popularity = "one of the most widespread"
    elif count > 50000:
        popularity = "a very common"
    elif count > 10000:
        popularity = "a commonly found"
    elif count > 1000:
        popularity = "a notable"
    else:
        popularity = "a relatively rare"
    
    history = f"The {surname} family name is {popularity} surname in Tunisia, "
    history += f"with approximately {count:,} recorded bearers in the country. "
    
    # Add cultural context based on name patterns
    surname_lower = surname.lower()
    
    if surname_lower.startswith('ben ') or surname_lower.startswith('bel'):
        history += "The prefix 'Ben' or 'Bel' indicates a patronymic origin, meaning 'son of', "
        history += "reflecting Arab naming traditions that trace lineage through the father's name. "
    elif surname_lower.endswith('i') or surname_lower.endswith('y'):
        history += "The '-i' or '-y' suffix is characteristic of Arabic nisba names, typically indicating "
        history += "geographic origin, tribal affiliation, or an ancestor's occupation. "
    elif any(arabic_char in surname for arabic_char in 'ءآأؤإئابتثجحخدذرزسشصضطظعغفقكلمنهوي'):
        history += "This surname preserves its original Arabic script form, reflecting the strong "
        history += "Arab-Islamic cultural heritage that has shaped Tunisian identity since the 7th century. "
    
    history += "Tunisian family names often derive from tribal affiliations, geographic origins "
    history += "(such as cities like Sfax, Sousse, or regions like the Sahel), occupations, "
    history += "or honorific titles. Many Tunisian families maintain strong connections to their "
    history += "ancestral roots and preserve oral traditions about their family history."
    
    return history


def get_family_name_history(family_name: str) -> dict:
    """
    Retrieve Tunisian family name history from the CSV database.
    
    Args:
        family_name: The family name to look up (case-insensitive)
        
    Returns:
        Dictionary containing family name information
    """
    # Load data
    surnames_db = load_tunisian_surnames()
    country_codes = load_country_codes()
    
    # Normalize the input
    normalized_name = family_name.lower().strip()
    
    # Check if name exists in database
    if normalized_name in surnames_db:
        data = surnames_db[normalized_name]
        display_name = data['display_name']
        count = data['count']
        rank_info = get_surname_rank(normalized_name, surnames_db)
        
        return {
            "family_name": display_name,
            "origin": country_codes.get(TUNISIA_CODE, "Tunisia"),
            "meaning": f"Tunisian family name ({rank_info})" if rank_info else "Tunisian family name",
            "history": generate_history(display_name, count, rank_info),
            "first_recorded": f"Database records show {count:,} bearers in Tunisia"
        }
    
    # Return a Tunisia-specific generic response for unknown names
    return {
        "family_name": family_name.strip().title(),
        "origin": "Tunisia (not found in database)",
        "meaning": "Not found in Tunisian surname database",
        "history": f"The '{family_name.strip().title()}' surname was not found in our Tunisian family name database. "
                   f"This could mean it's a less common surname, a recent addition, or spelled differently in our records. "
                   f"Tunisian surnames typically derive from tribal affiliations, geographic origins, occupations, "
                   f"or patronymic patterns (like 'Ben' meaning 'son of'). "
                   f"To learn more about this surname, we recommend consulting local Tunisian genealogical records, "
                   f"the National Archives of Tunisia, or family elders who may preserve oral traditions.",
        "first_recorded": None
    }


def get_top_surnames(limit: int = 10) -> list:
    """Get the top N most common Tunisian surnames."""
    surnames_db = load_tunisian_surnames()
    sorted_surnames = sorted(surnames_db.items(), key=lambda x: x[1]['count'], reverse=True)
    return [
        {"surname": data['display_name'], "count": data['count']}
        for _, data in sorted_surnames[:limit]
    ]
