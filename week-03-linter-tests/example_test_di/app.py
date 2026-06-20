from omegaconf import OmegaConf

from container import AppContainer


def init_containers(cfg):
    container = AppContainer()
    container.wire()
    container.config.from_dict(cfg)
    return container

if __name__ == '__main__':
    cfg = OmegaConf.load('config.yaml')
    app_container = init_containers(cfg)
    app_container.service().process_result('cool-data')
