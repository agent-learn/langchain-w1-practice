import logging.config
import yaml
import os

def setup_logging(config_path='logging_config.yaml'):
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"配置文件 {config_path} 不存在")

    with open(config_path,'r',encoding='utf-8') as f:
        config = yaml.safe_load(f.read())

    logging.config.dictConfig(config)

if __name__ == '__main__':
    setup_logging()

    logger=logging.getLogger('my_app')
    error_logger=logging.getLogger('my_app.errors')

    logger.debug("这条只会在文件里出现")
    logger.info("控制台和文件都会显示")
    logger.warning("警告信息")

    error_logger.error("严重错误，同时写入errors.log")
    error_logger.critical("致命错误")