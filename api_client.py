import requests
import pytest
import logging


class APIClient:
    def __init__(self, base_url, headers, ssl_verify):
        self.base_url = base_url
        self.headers = headers
        self.ssl_verify = ssl_verify
        self.session = requests.Session()
        self.session.headers.update(headers)
        self.logger = logging.getLogger(__name__) #日志

    def send_request(self, method, url, params=None, data=None, json=None):

        from urllib.parse import urljoin

        full_url = self.base_url + url
        #full_url = urljoin(self.base_url,url)
        try:
            self.logger.info(f"Sending {method} request to {full_url} with params={params}, data={data}, json={json}")
            response = self.session.request(method, full_url, params=params, data=data, json=json,
                                            verify=self.ssl_verify)
            self.logger.info(f"Received response with status code {response.status_code}")
            return response
        except requests.RequestException as e:
          #pytest.fail(f"请求发生错误: {e}")
          self.logger.error(f"Request error: {e}")
          return None
