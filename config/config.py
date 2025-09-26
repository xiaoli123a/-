#从配置文件加载配置信息
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__)) #获取脚本的绝对路径
CONFIG_FILE = os.path.join(BASE_DIR, 'config.yaml') #结合起来得到文件完整路径

import yaml


#def load_config():
 #   with open(CONFIG_FILE, 'r', encoding='utf-8') as f:  #只读打开配置文件
  #      return yaml.safe_load(f)   #将配置文件解析为python对象

#增加异常处理，添加了异常处理，当文件不存在或 YAML 解析出错时，会记录错误信息并返回None
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_config():

    try:
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
            logger.info(f"成功加载配置文件: {CONFIG_FILE}")
            return config
    except FileNotFoundError:
        logger.error(f"配置文件未找到: {CONFIG_FILE}")
        return None
    except yaml.YAMLError as e:
        logger.error(f"解析 YAML 文件时出错: {e}")
        return None


config = load_config()

#调用方法获取配置文件中参数
#BASE_URL = config.get('base_url')
#HEADERS = config.get('headers', {})
#SSL_VERIFY = config.get('ssl_verify', True)

#若配置加载成功，记录配置信息；若加载失败，则记录警告信息。
if config:
    BASE_URL = config.get('base_url')
    HEADERS = config.get('headers', {})
    SSL_VERIFY = config.get('ssl_verify', True)
    logger.info(f"Base URL: {BASE_URL}")
    logger.info(f"Headers: {HEADERS}")
    logger.info(f"SSL Verify: {SSL_VERIFY}")
else:
    logger.warning("未能加载配置，使用默认值或终止程序。")
