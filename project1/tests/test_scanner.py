import pytest

from ragfence.cli import run_scan


@pytest.mark.parametrize(
    "url",
    [
        "http://example.com",
        "https://example.com",
    ],
)
def test_scanner_rejects_non_local_targets(url):
    with pytest.raises(ValueError, match="localhost"):
        run_scan(url)
