import requests, polars as pl

def get_data_allpages():
    loop = True
    n = 1
    data = []
    while loop:
        try:
            print(n)
            page = requests.get(f'https://rickandmortyapi.com/api/character/?page={n}').json()
            raise_exp = page['results']
            data.append(page)
            n = n + 1
        except:
            loop = False
    return data

def save_to_folder(data,path):
    from datetime import datetime
    time = datetime.now().strftime("%d-%m-%Y-%H-%M-%S")
    path = f'./data/{path}/{time}.parquet'
    df = pl.DataFrame(data)
    df.write_parquet(path,compression='snappy',)

data = get_data_allpages()
save_to_folder(data,'characters')

# page = requests.get(f'https://rickandmortyapi.com/api/character/?page=67').json()
# print(page)