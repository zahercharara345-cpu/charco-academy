import json

import pytest

import web_basics as wb


@pytest.mark.parametrize("n, expected", [(0, "0"), (1, "1"), (5, "101"), (10, "1010"), (255, "11111111")])
def test_to_binary(n, expected):
    assert wb.to_binary(n) == expected


@pytest.mark.parametrize("n, expected", [(512, "512 B"), (1536, "1.5 KB"), (5_242_880, "5.0 MB"),
                                          (3 * 1024 ** 3, "3.0 GB")])
def test_bytes_to_human(n, expected):
    assert wb.bytes_to_human(n) == expected


def test_storage_needed():
    # 600 receipts a day, 2 KB each, one year, 3 branches
    assert wb.storage_needed_mb(600, 2048, 365, 3) == pytest.approx(1283.2, abs=0.01)


def test_parse_url():
    u = wb.parse_url("https://erp.example.com/api/sales?branch=BR-MAL&day=2026-03-01")
    assert u == {"scheme": "https", "host": "erp.example.com", "path": "/api/sales",
                 "query": {"branch": "BR-MAL", "day": "2026-03-01"}}


def test_parse_url_without_path():
    assert wb.parse_url("http://localhost")["path"] == "/"


def test_build_sale_payload():
    text = wb.build_sale_payload("BR-HAR", "R-1001", [("MNU-01", 2, 7.50), ("MNU-08", 2, 1.50)])
    data = json.loads(text)
    assert data["total_incl_vat"] == 18.00
    assert data["total_ex_vat"] == 16.22
    assert data["lines"][0] == {"code": "MNU-01", "qty": 2, "price": 7.50}


@pytest.mark.parametrize("lines", [[], [("MNU-01", 0, 7.5)], [("MNU-01", 1.5, 7.5)]])
def test_build_sale_payload_rejects_bad_lines(lines):
    with pytest.raises(ValueError):
        wb.build_sale_payload("BR-HAR", "R-1", lines)


def test_parse_http_response():
    raw = "HTTP/1.1 201 Created\r\nContent-Type: application/json\r\nX-Request-Id: abc\r\n\r\n{\"ok\": true}"
    status, headers, body = wb.parse_http_response(raw)
    assert status == 201
    assert headers["content-type"] == "application/json"
    assert json.loads(body) == {"ok": True}


@pytest.mark.parametrize("code, meaning", [(200, "success"), (204, "success"), (301, "redirect"),
                                            (404, "client error"), (503, "server error"), (99, "unknown")])
def test_status_meaning(code, meaning):
    assert wb.status_meaning(code) == meaning


@pytest.mark.parametrize("code, retry", [(None, True), (500, True), (503, True), (429, True), (408, True),
                                          (400, False), (401, False), (422, False), (200, False)])
def test_should_retry(code, retry):
    assert wb.should_retry(code) is retry
