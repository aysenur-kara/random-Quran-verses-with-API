import requests
import random


def get_random_verse():

    response = requests.get('https://cdn.jsdelivr.net/npm/quran-json@3.1.2/dist/quran_tr.json')
    data = response.json()

    random_surah= random.choice(data)
    random_verse= random.choice(random_surah['verses'])

    print("-" * 30)
    print(f"Sure No: {random_surah['id']} | Sure Adı: {random_surah['translation']}")
    print(f"Ayet No: {random_verse['id']}")
    print(f"Ayet: {random_verse['translation']}")
    print("-" * 30)


if __name__ == "__main__":
    enter = input('Rastgele ayet gelsin mi? E/H').lower()
    if enter == 'e':
        get_random_verse()

    else:
        print('Görüşürüz...')  
   