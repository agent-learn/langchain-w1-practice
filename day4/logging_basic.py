import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('app.log',encoding='utf-8')
    ]
)

logger = logging.getLogger(__name__)

logger.debug("这是一条DEBUG信息")
logger.info("程序启动成功")
logger.warning("磁盘空间不足，剩余10%")
logger.error("数据库连接失败")
logger.critical("系统崩溃，立即停止服务")

try:
    1 / 0
except ZeroDivisionError:
    logger.exception("捕获到除零异常")