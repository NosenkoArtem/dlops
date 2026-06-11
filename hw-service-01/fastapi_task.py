import uvicorn
from dependency_injector.wiring import inject, Provide
from fastapi import FastAPI, APIRouter, Depends, Response

from container_task import Container, Downloader, Storage, Statistics

router = APIRouter()


@router.get('/get_content')
@inject
def get_content(
    content_id: str,
    storage: Storage = ...  # your code here,
):
    # return content here
    return {
        'content': 'ok!',
    }


@router.post('/save_content')
@inject
def save_content(
    content_url: str,
    content_id: str,
    downloader: Downloader = ...,  # your code here,
):
    # download content here

    return 'ok!'


@router.post('/statistic')
@inject
def get_statistics(
    statistics: Statistics = ...,  # your code here
):
    # get statistic here

    return {}


def create_app():
    config = {'storage': {'dir_path': 'test_dir'}}
    container = Container()
    container.config.from_dict(config)
    container.wire([__name__])
    app = FastAPI()
    app.include_router(router)
    return app


if __name__ == '__main__':
    app = create_app()
    uvicorn.run(app, port=2134)
