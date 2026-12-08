from fastapi import FastAPI

app = FastAPI()


@app.get('/')
def reaf_root():
    return {'message': 'Olá Mundo!'}
