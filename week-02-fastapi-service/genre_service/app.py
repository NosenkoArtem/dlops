import uvicorn
from fastapi import FastAPI
from omegaconf import OmegaConf

from src.containers.containers import AppContainer
from src.routes import genres as genre_routes
from src.routes.routers import router as app_router


def create_app() -> FastAPI:
    cfg = OmegaConf.load('config/config.yml') # Omegaconf.DictConfig
    cfg = OmegaConf.to_container(cfg, resolve=True) # dict
    container = AppContainer()
    container.config.from_dict(cfg)
    container.wire([genre_routes])
    app = FastAPI()
    set_routers(app)
    return app


def set_routers(app: FastAPI):
    app.include_router(app_router, prefix='/poster', tags=['poster'])

if __name__ == '__main__':
    app = create_app()
    uvicorn.run(app, port=5004)
