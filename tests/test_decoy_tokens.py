FAKE_TOKEN = "example-fake-token-not-real"  # gitleaks:allow


def test_fake_token_exists():
    assert FAKE_TOKEN.startswith("example-")
