from prediction.config import load_config, ROOT


def test_config_loads_with_required_sections():
    cfg = load_config()
    for key in ["league", "history", "features", "models", "evaluation", "fixtures"]:
        assert key in cfg
    assert cfg["features"]["xg"]["use_as_feature"] is False   # xG stays display-only


def test_no_team_name_hardcoded_in_prediction_package():
    banned = ["Man United", "Manchester United", "Man City", "Arsenal", "Chelsea", "Liverpool", "Tottenham"]
    for path in (ROOT / "src" / "prediction").rglob("*.py"):
        text = path.read_text()
        for name in banned:
            assert name not in text, f"{name} is hardcoded in {path}"
