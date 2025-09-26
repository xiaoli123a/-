import allure
import logging
import json

#logging.basicConfig(level=logging.INFO)
#logging.basicConfig(
 #       level=logging.INFO,  # 设置日志级别为 DEBUG，输出详细日志
  #      format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
   #     handlers=[
    #        logging.StreamHandler()  # 输出到控制台
     #   ]
    #)
class AllureLoggingHandler(logging.Handler):
    def emit(self, record):
        log_entry = self.format(record)
        with allure.step(f"Log: {log_entry}"):
            pass


# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
# 创建 Allure 日志处理器
allure_handler = AllureLoggingHandler()
allure_handler.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
allure_handler.setFormatter(formatter)
# 添加 Allure 日志处理器到根日志记录器
root_logger = logging.getLogger()
root_logger.addHandler(allure_handler)


class BaseTest:
    def __init__(self, api_client):
        self.api_client = api_client
        self.logger = logging.getLogger(__name__)

#记录请求信息
    def log_request(self, method, url, params=None, data=None, json=None):

        self.logger.debug(f"Request: {method} {url}")
        if params:
            self.logger.debug(f"Params: {params}")
        if data:
            self.logger.debug(f"Data: {data}")
        if json:
            self.logger.debug(f"JSON: {json}")

#记录相应信息
    def log_response(self, response):

        self.logger.debug(f"Response Status Code: {response.status_code}")
        try:
            self.logger.debug(f"Response JSON: {response.json()}")
        except json.JSONDecodeError:
            self.logger.debug(f"Response Text: {response.text}")

#断言
    def assert_response(self, response, expected_status_code, expected_json=None):

        with allure.step(f"验证响应状态码是否为 {expected_status_code}"):
            assert response.status_code == expected_status_code
        #if expected_json:
         #   with allure.step(f"验证响应JSON是否包含 {expected_json}"):
          #      response_json = response.json()
           #     for key, value in expected_json.items():
            #        assert key in response_json
             #       assert response_json[key] == value
        #增加对当响应内容不是有效的 JSON 数据时，将响应文本附加到测试报告中
        if expected_json:
            try:
                response_json = response.json()
                with allure.step(f"验证响应JSON是否包含 {expected_json}"):
                    for key, value in expected_json.items():
                        assert key in response_json
                        assert response_json[key] == value
            except json.JSONDecodeError:
                allure.attach(str(response.text), "响应内容非 JSON 格式", allure.attachment_type.TEXT)
                raise AssertionError("响应内容不是有效的 JSON 数据")
