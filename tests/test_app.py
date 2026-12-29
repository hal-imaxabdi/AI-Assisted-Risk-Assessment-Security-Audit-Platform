import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import app as audit  # noqa: E402


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(audit, 'DB_PATH', str(tmp_path / 'test.db'))
    monkeypatch.setenv('ADMIN_PASSWORD', 'test-password-123')
    audit.app.config.update(TESTING=True, WTF_CSRF_ENABLED=False, RATELIMIT_ENABLED=False)
    audit.limiter.enabled = False
    audit.init_db()
    return audit.app.test_client()


def login(client):
    client.post('/login', data={'username': 'admin', 'password': 'test-password-123'})


def test_pages_require_login(client):
    assert client.get('/dashboard').status_code == 302


@pytest.mark.parametrize('url', ['/dashboard', '/users', '/organization', '/assets', '/vulnerabilities',
                                 '/generated-checklist', '/risk-assessment', '/risk-assessment/report',
                                 '/audit-checklist', '/compliance', '/findings', '/ai-explainer', '/report',
                                 '/report/export-pdf', '/risk-assessment/report/export-pdf'])
def test_page_loads(client, url):
    login(client)
    assert client.get(url).status_code == 200


def test_each_affected_asset_gets_a_finding(client):
    login(client)
    for n in (1, 2):
        client.post('/assets', data={'name': f'Asset {n}', 'asset_type': 'Server', 'description': '', 'owner': 'IT',
                                     'location': 'DC', 'confidentiality': 5, 'integrity': 5, 'availability': 5})
        client.post('/vulnerabilities', data={'asset_id': n, 'vuln_codes': 'INJ-001'})
    client.post('/findings', data={'action': 'generate'})
    assert audit.get_db().execute('SELECT COUNT(*) FROM findings').fetchone()[0] == 2


def test_unknown_control_is_404(client):
    login(client)
    assert client.get('/evidence/999').status_code == 404
