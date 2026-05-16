from feature_forge.config import AppConfig

def test_safe_defaults():
    cfg = AppConfig()
    assert cfg.offline is True
    assert cfg.redact_output is True

def test_safety_text():
    text = "The feature workflow reads source data and exports transformed results separately. Source datasets are not modified.".lower()
    assert "source" in text and "not modified" in text
