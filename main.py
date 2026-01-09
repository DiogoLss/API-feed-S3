import requests, json

def save_json(data,table):
    from datetime import datetime
    time = datetime.now().strftime("%d-%m-%Y-%H-%M-%S")
    path = f'./data/{table}/{time}.json'
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_data_allpages(table):
    loop = True
    n = 1
    while loop:
        try:
            print(n)
            data = requests.get(f'https://rickandmortyapi.com/api/{table}/?page={n}').json()
            raise_exp = data['results']
            save_json(data,table)
            n = n + 1
        except:
            loop = False

data = get_data_allpages('character')

# page = requests.get(f'https://rickandmortyapi.com/api/character/?page=67').json()
# print(page)