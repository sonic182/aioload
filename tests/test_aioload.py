"""Run aioload as a user does, against a local server."""

import subprocess
import sys
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Event, Thread

import matplotlib
import pandas as pd
import pytest

from aioload.plot import plt, render_plot

SAMPLE = Path(__file__).parent.parent / 'sample' / 'dynamic_test.py'
MAIN = ['-c', 'from aioload import main; main()']


@pytest.fixture
def server():
    """Server that records its requests and connections."""
    class Handler(BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'
        disable_nagle_algorithm = True

        def do_GET(self):
            self.server.requests.append(
                (self.path, self.headers.get('x-test')))
            self.server.connections.add(self.client_address)
            self.send_response(200)
            self.send_header('Transfer-Encoding', 'chunked')
            self.end_headers()
            self.wfile.write(b'5\r\nhello\r\n')
            if self.server.stalled.wait(30 if self.server.stall else 0):
                return
            self.wfile.write(b'0\r\n\r\n')

        def log_message(self, *args):
            pass

    with ThreadingHTTPServer(('127.0.0.1', 0), Handler) as httpd:
        httpd.daemon_threads = True
        httpd.requests = []
        httpd.stall = False
        httpd.stalled = Event()
        httpd.connections = set()
        Thread(target=httpd.serve_forever, daemon=True).start()
        yield httpd
        httpd.stalled.set()
        httpd.shutdown()


def run(command, port, cwd, requests=50, concurrency=5):
    """Run a script with a config file and return its log."""
    (cwd / 'config.ini').write_text(f"""
[http]
sock_connect = 3
request_timeout = 1.5

[test]
url = http://127.0.0.1:{port}/
method = GET

[params]
token = t
name = foo

[headers]
x-test = bar
""")
    res = subprocess.run(
        [sys.executable, '-W', 'error::DeprecationWarning:aioload',
         '-W', 'error::DeprecationWarning:aioload.runner', *command,
         'config.ini', '-n', str(requests),
         '-c', str(concurrency), '-v'],
        cwd=cwd, capture_output=True, text=True, timeout=60)
    assert res.returncode == 0, res.stderr
    return res.stderr


def test_load_test(server, tmp_path):
    log = run(MAIN, server.server_port, tmp_path)

    assert 'codes.200=50; concurrency=5; requests=50;' in log
    assert server.requests == [('/?token=t&name=foo', 'bar')] * 50
    assert len(server.connections) <= 5
    assert 'codes.200=50' in (tmp_path / 'logs' / 'main.log').read_text()


def test_long_test_keeps_its_connection(server, tmp_path):
    log = run(MAIN, server.server_port, tmp_path, 1100, concurrency=1)

    assert 'codes.200=1100;' in log
    assert len(server.connections) == 1


def test_failed_requests_are_counted(server, tmp_path):
    server.shutdown()
    server.server_close()

    assert 'codes.X=50;' in run(MAIN, server.server_port, tmp_path)


def test_stalled_responses_time_out(server, tmp_path):
    server.stall = True

    log = run(MAIN, server.server_port, tmp_path, requests=5)

    assert 'codes.X=5;' in log
    assert len(server.requests) == 5


def test_custom_runner_sample(server, tmp_path):
    assert 'codes.200=50;' in run(
        [str(SAMPLE)], server.server_port, tmp_path)
    requests = set(server.requests)
    assert requests <= {
        (f'/?token=t&name={name}', 'bar') for name in ('foo', 'bar', 'baz')}
    assert len(requests) > 1


@pytest.mark.parametrize('seconds', [0, 3])
def test_render_plot(monkeypatch, seconds):
    matplotlib.use('Agg')
    monkeypatch.setattr(plt, 'show', lambda: None)
    start = datetime(2026, 1, 1)

    render_plot(
        [{'code': 200}, {'code': 'X'}],
        pd.Series([30, 35], index=[start, start + timedelta(seconds=seconds)]))

    titles = [plt.figure(n).axes[0].get_title() for n in plt.get_fignums()]
    plt.close('all')
    assert titles == [
        'median duration per 1s (ms)', 'req/s', 'response codes count']
