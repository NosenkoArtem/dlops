import cv2
import numpy as np
from dependency_injector.wiring import Provide, inject
from fastapi import Depends, File

from src.containers.containers import AppContainer
from src.routes.routers import router
from src.services.poster_analysys import PosterAnalytics


@router.get('/genres')
@inject
async def genres_list(service: PosterAnalytics = Depends(Provide[AppContainer.poster_analytics])):
    return {'genres': service.genres}


@router.post('/predict')
@inject
async def predict(
    image: bytes = File(),
    service: PosterAnalytics = Depends(Provide[AppContainer.poster_analytics]),
):
    img = cv2.imdecode(np.frombuffer(image, np.uint8), cv2.IMREAD_COLOR)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    genres = service.predict(img)

    return {'genres': genres}


@router.post('/predict_proba')
@inject
async def predict_proba(
    image: bytes = File(),
    service: PosterAnalytics = Depends(Provide[AppContainer.poster_analytics]),
):
    img = cv2.imdecode(np.frombuffer(image, np.uint8), cv2.IMREAD_COLOR)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    return service.predict_proba(img)


@router.get('/health_check')
async def health_check():
    return 'OK'
