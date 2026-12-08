# -*- coding: utf-8 -*-
import os

import pytest
import requests

from tencentcloud.common.http.request import ProxyConnection


@pytest.fixture(autouse=True)
def proxy_environment(monkeypatch):
    # A plain mapping also allows distinct uppercase/lowercase keys on Windows.
    monkeypatch.setattr(os, "environ", {})


def request_proxy(monkeypatch, host, is_http=False, proxy=None, request_url=None):
    sent = {}

    def send(request, **kwargs):
        sent.update(kwargs)
        return requests.Response()

    connection = ProxyConnection(host, is_http=is_http, proxy=proxy)
    monkeypatch.setattr(connection._session, "send", send)
    scheme = "http" if is_http else "https"
    try:
        connection.request("GET", request_url or "%s://%s/" % (scheme, host), headers={})
    finally:
        connection._session.close()
    return sent["proxies"].get(scheme)


@pytest.mark.parametrize("is_http", [False, True])
@pytest.mark.parametrize("no_proxy_name", ["no_proxy", "NO_PROXY"])
@pytest.mark.parametrize("host,no_proxy", [
    # 域名：精确、点号后缀、裸后缀、多值（带/不带空格）、通配、内网域名
    ("cvm.tencentcloudapi.com", "cvm.tencentcloudapi.com"),
    ("cvm.tencentcloudapi.com", ".tencentcloudapi.com"),
    ("cvm.tencentcloudapi.com", "tencentcloudapi.com"),
    ("cvm.tencentcloudapi.com", "localhost, .tencentcloudapi.com"),
    ("cvm.tencentcloudapi.com", "localhost,.tencentcloudapi.com"),
    ("cvm.tencentcloudapi.com", "*"),
    ("cvm.internal.tencentyun.com", ".tencentyun.com"),
    # 端口：endpoint 带端口而 no_proxy 不带，以及两者都带
    ("cvm.tencentcloudapi.com:8443", "cvm.tencentcloudapi.com"),
    ("cvm.tencentcloudapi.com:8443", "cvm.tencentcloudapi.com:8443"),
    # 大小写：no_proxy 大写 / endpoint 大写，均应命中
    ("cvm.tencentcloudapi.com", "CVM.TENCENTCLOUDAPI.COM"),
    ("CVM.TencentCloudAPI.com", "cvm.tencentcloudapi.com"),
    # IP：精确、CIDR、多值、带端口、localhost
    ("192.0.2.5", "192.0.2.5"),
    ("192.0.2.5", "192.0.2.0/24"),
    ("10.1.2.3", "10.0.0.0/8"),
    ("192.0.2.5", "127.0.0.1,192.0.2.5"),
    ("192.0.2.5:8443", "192.0.2.5"),
    ("localhost", "localhost"),
])
def test_no_proxy_bypasses_environment_proxy(monkeypatch, is_http, no_proxy_name, host, no_proxy):
    name = "HTTP_PROXY" if is_http else "HTTPS_PROXY"
    monkeypatch.setenv(name, "http://proxy.example:8080")
    monkeypatch.setenv(no_proxy_name, no_proxy)

    assert request_proxy(monkeypatch, host, is_http=is_http) is None


@pytest.mark.parametrize("is_http", [False, True])
@pytest.mark.parametrize("host,no_proxy", [
    # 未配置 / 配置为空
    ("cvm.tencentcloudapi.com", None),
    ("cvm.tencentcloudapi.com", ""),
    # 无关域名
    ("cvm.tencentcloudapi.com", "localhost"),
    # 反向子串：no_proxy 比 endpoint 更长，旧实现会误判为命中
    ("cvm.tencentcloudapi.com", "not-cvm.tencentcloudapi.com"),
    ("cvm.tencentcloudapi.com", "cvm.tencentcloudapi.com.other.example"),
    # endpoint 是 no_proxy 的子串，旧实现同样会误判
    ("tencentcloudapi.com", "cvm.tencentcloudapi.com"),
    # 只匹配前缀而非后缀，不应命中
    ("cvm.tencentcloudapi.com", "cvm.tencentcloud"),
    # IP：网段不命中、IP 不同、残缺的 IP 前缀
    ("192.0.2.5", "10.0.0.0/8"),
    ("192.0.2.5", "192.0.2.6"),
    ("192.0.2.5", "192.0.2"),
])
def test_unmatched_host_uses_environment_proxy(monkeypatch, is_http, host, no_proxy):
    name = "HTTP_PROXY" if is_http else "HTTPS_PROXY"
    proxy = "http://proxy.example:8080"
    monkeypatch.setenv(name, proxy)
    if no_proxy is not None:
        monkeypatch.setenv("NO_PROXY", no_proxy)

    assert request_proxy(monkeypatch, host, is_http=is_http) == proxy


@pytest.mark.parametrize("is_http", [False, True])
@pytest.mark.parametrize("no_proxy,bypass", [(".tencentcloudapi.com", True), ("localhost", False)])
def test_url_host_proxy_bypass(monkeypatch, is_http, no_proxy, bypass):
    name = "HTTP_PROXY" if is_http else "HTTPS_PROXY"
    scheme = "http" if is_http else "https"
    url = "%s://cvm.tencentcloudapi.com:8443/" % scheme
    proxy = "http://proxy.example:8080"
    monkeypatch.setenv(name, proxy)
    monkeypatch.setenv("NO_PROXY", no_proxy)

    assert request_proxy(monkeypatch, url, is_http=is_http, request_url=url) == (None if bypass else proxy)


@pytest.mark.parametrize("is_http", [False, True])
def test_explicit_proxy_takes_precedence(monkeypatch, is_http):
    name = "HTTP_PROXY" if is_http else "HTTPS_PROXY"
    proxy = "http://explicit.example:8080"
    monkeypatch.setenv(name, "http://environment.example:8080")
    monkeypatch.setenv("NO_PROXY", "*")

    assert request_proxy(monkeypatch, "cvm.tencentcloudapi.com", is_http=is_http, proxy=proxy) == proxy


@pytest.mark.parametrize("lowercase,uppercase,expected", [
    (".tencentcloudapi.com", "localhost", None),
    ("localhost", ".tencentcloudapi.com", "http://proxy.example:8080"),
])
def test_lowercase_no_proxy_takes_precedence(monkeypatch, lowercase, uppercase, expected):
    monkeypatch.setenv("HTTPS_PROXY", "http://proxy.example:8080")
    monkeypatch.setenv("no_proxy", lowercase)
    monkeypatch.setenv("NO_PROXY", uppercase)

    assert request_proxy(monkeypatch, "cvm.tencentcloudapi.com") == expected
