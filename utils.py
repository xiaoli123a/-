import logging
import json
import smtplib
from email.mime.text import MIMEText
import pymysql
import yaml

#日志基本配置，logger后面记录日志信息
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

#用于断言响应的 JSON 数据是否包含预期的键值对
def assert_json(response, expected_json):
    response_json = response.json()
    for key, value in expected_json.items():
        assert key in response_json
        assert response_json[key] == value

#封装日志记录功能，将传入的消息以 INFO 级别记录到日志中
def log_info(message):
    logger.info(message)

#根据配置信息连接 MySQL 数据库
def connect_db(config):
    try:
        connection = pymysql.connect(
            host=config.get('host'),
            user=config.get('user'),
            password=config.get('password'),
            database=config.get('database'),
            charset=config.get('charset', 'utf8mb4'),
            cursorclass=pymysql.cursors.DictCursor
        )
        return connection
    except pymysql.Error as e:
        logger.error(f"数据库连接失败: {e}")
        return None

#根据配置信息发送电子邮件
def send_email(config, subject, content):
    msg = MIMEText(content, 'plain', 'utf-8')
    msg['Subject'] = subject
    msg['From'] = config.get('sender')
    msg['To'] = ', '.join(config.get('receivers'))

    try:
        server = smtplib.SMTP(config.get('smtp_server'), config.get('smtp_port'))
        server.starttls()
        server.login(config.get('sender'), config.get('password'))
        server.sendmail(config.get('sender'), config.get('receivers'), msg.as_string())
        server.quit()
        logger.info("邮件发送成功")
    except smtplib.SMTPException as e:
        logger.error(f"邮件发送失败: {e}")

#读取指定路径的 YAML 文件并解析为 Python 对象
def read_yaml(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)
