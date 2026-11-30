"""Egress hacia los NIM on-prem con tribu-http v1.2.0: hosts internos declarados por `http`, sin
el aviso de deprecación de `http://` por `allowed_hosts` (#618), y nada más sale."""

import warnings

import pytest
from tribu_http.egress import EgressDeniedError, check_egress

from chatrag_api.config import nim_egress_allowlist


@pytest.mark.parametrize(
    "url",
    [
        "http://nim-embed:8000/v1/embeddings",
        "http://localhost:8004/v1/chat/completions",
        "http://127.0.0.1:8002/v1/embeddings",
    ],
)
def test_nim_internos_por_http_salen_sin_aviso(url):
    allow = nim_egress_allowlist(frozenset({"nim-embed", "localhost", "127.0.0.1"}))
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        check_egress(url, allow)


@pytest.mark.parametrize(
    "url",
    [
        "https://api.openai.com/v1/chat/completions",
        "http://nim-chat:8000/v1/chat/completions",
        "http://169.254.169.254/latest/meta-data/",
        "http://10.0.0.5:8000/",
    ],
)
def test_lo_no_declarado_no_sale(url):
    allow = nim_egress_allowlist(frozenset({"nim-embed", "localhost"}))
    with pytest.raises(EgressDeniedError):
        check_egress(url, allow)
