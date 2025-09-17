# Импорт библиотеки
from loguru import logger


logger.add('debug.log',
          format='{time} {level} {message}', 
          level='DEBUG',
          rotation='10 KB',  # добавление максимального размера лог-файла
          compression='zip', # сжатие файла
          serialize=False)   # JSON=False

for i in range(1000):
    logger.debug('Hello, World (debug)')