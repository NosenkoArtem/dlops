import uvicorn
from dependency_injector.wiring import inject, Provide
from fastapi import FastAPI, APIRouter, Depends, Response, HTTPException

from container_task import Container, Downloader, Storage, Statistics

router = APIRouter()


@router.get('/get_content')
@inject
def get_content(
    content_id: str,
    storage: Storage = Depends(Provide[Container.storage]),  # your code here,
):
    content = storage.get(content_id)
    if content is None:
        raise HTTPException(status_code=404, detail='Content not found')

    return Response(content=content, media_type='image/jpeg')


@router.post('/save_content')
@inject
def save_content(
    content_url: str,
    content_id: str,
    downloader: Downloader = Depends(Provide[Container.downloader]),  # your code here,
):
    # download content here

    downloader.download(content_url, content_id)

    return 'ok!'


@router.post('/statistic')
@inject
def get_statistics(statistics: Statistics = Depends(Provide[Container.statistics])):
    return statistics.get_statistics()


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
