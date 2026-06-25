from fastapi import FastAPI

app = FastAPI()


@app.get('/')
def read_root():
    return {'hello': 'docker'}


@app.get('/ping')
def ping():
    return {'status': 'ok'}
