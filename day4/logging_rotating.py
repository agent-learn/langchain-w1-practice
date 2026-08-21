import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import logging
from logging.handlers import RotatingFileHandler
import time

logger=logging.getLogger('my_app')
logger.setLevel(logging.DEBUG)

handler=RotatingFileHandler(
    'detailed.log',
    maxBytes=10240,
    backupCount=3,
    encoding='utf-8'
)

formatter=logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s'
)
handler.setFormatter(formatter)

logger.addHandler(handler)

for i in range(100):
    logger.info(f"第{i+1}条日志记录")
    time.sleep(0.01)

print("日志写入完成，查看 detailed.log、detailed.log.1 等文件")