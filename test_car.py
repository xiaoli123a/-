import pytest
import allure
import yaml
from config.config  import BASE_URL, HEADERS, SSL_VERIFY
from api_client import APIClient
from base_test import BaseTest



#创建并返回一个 APIClient 实例，该实例使用从配置文件中获取的基础 URL、请求头和 SSL 验证配置
@pytest.fixture
def api_client():
    return APIClient(BASE_URL, HEADERS, SSL_VERIFY)

#依赖于 api_client 固件，创建并返回一个 BaseTest 实例，该实例包含 APIClient 实例，用于后续的测试操作
@pytest.fixture
def base_test(api_client):
    return BaseTest(api_client)

#加载测试文件，从test_data_yaml 打开
def load_test_data():
    with open('test_data.yaml', 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


test_data = load_test_data()


@allure.title("新增车辆台账")
@pytest.mark.parametrize("test_case", test_data.get('add_car', [])) #参数化
def test_post_api(base_test, test_case):

    method = test_case['method']
    url = test_case['url']
    data = test_case['data']
    expected_status_code = test_case['expected_status_code']
    expected_json = test_case.get('expected_json')

    base_test.log_request(method, url, json=data)
    response = base_test.api_client.send_request(method, url, json=data)
    base_test.log_response(response)
    base_test.assert_response(response, expected_status_code, expected_json)

def get_car_id(base_test, test_case):

    method = test_case['method']
    url = test_case['url']
    data = test_case['data']
    expected_status_code = test_case['expected_status_code']
    expected_json = test_case.get('expected_json')

    base_test.log_request(method, url, json=data)
    response = base_test.api_client.send_request(method, url, json=data)
    base_test.log_response(response)
    base_test.assert_response(response, expected_status_code, expected_json)
    response_data = response.json()
    carid = response_data["rows"][0]["carId"]
    return carid


@allure.title("查询车辆台账")
@pytest.mark.parametrize("test_case", test_data.get('query_car', []))
def test_get_api(base_test, test_case):

    carid = get_car_id(base_test, test_case)
    assert carid is not None
    return carid



@allure.title("编辑车辆台账")
@pytest.mark.parametrize("test_case", test_data.get('edit_car', []))
def test_put_api(base_test, test_case):

    query_test_case = next((case for case in test_data.get('query_car', []) if case['method'] == 'POST'), None)
    if query_test_case:
        carid = test_get_api(base_test, query_test_case)
        method = test_case['method']
        url = test_case['url']
        data = test_case['data']
        data["carId"] = carid
        expected_status_code = test_case['expected_status_code']
        expected_json = test_case.get('expected_json')

        base_test.log_request(method, url, json=data)
        response = base_test.api_client.send_request(method, url, json=data)
        base_test.log_response(response)
        base_test.assert_response(response, expected_status_code, expected_json)


@allure.title("删除车辆台账")
@pytest.mark.parametrize("test_case", test_data.get('delete_car', []))
def test_del_url(base_test, test_case):

    query_test_case = next((case for case in test_data.get('query_car', []) if case['method'] == 'POST'), None)
    if query_test_case:
        carid = test_get_api(base_test, query_test_case)
        print(f"获取到的车辆 ID: {carid}")
        method = test_case['method']

        url = test_case['url'].replace("{carId}", str(carid))
        expected_status_code = test_case['expected_status_code']
        expected_json = test_case.get('expected_json')

        base_test.log_request(method, url)
        response = base_test.api_client.send_request(method, url)
        base_test.log_response(response)
        base_test.assert_response(response, expected_status_code, expected_json)