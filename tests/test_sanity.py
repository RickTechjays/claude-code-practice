"""Sanity tests to verify the test harness is working."""


def test_sanity():
    """Basic sanity test to verify pytest is configured correctly."""
    assert True


def test_import_src():
    """Verify the src package can be imported."""
    import src

    assert src.__version__ == "0.1.0"
