import requests
def get_character(character_id=1):
    url = f'https://ww.swapi.tech/api/people/{character_id}/'
    responce=requests.get(url)
    if responce.status_code == 200:
        character = responce.json()
        character = character.get('result', ()).get('properties', (id))
        print(f"имя: {character['name']}")
        print(f"РОСТ: {character['height']}см")
    else:
        print("персонаж не найден")
get_character(1)
