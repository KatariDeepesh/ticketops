from ml import config


def test_all_paths_live_inside_the_project():
    paths = [
        config.DATA_DIR,
        config.RAW_DIR,
        config.PROCESSED_DIR,
        config.MODELS_DIR,
        config.REPORTS_DIR,
    ]
    for path in paths:
        assert config.PROJECT_ROOT in path.parents


def test_targets_are_category_and_priority():
    assert config.TARGETS == ("category", "priority")


def test_seed_is_fixed():
    assert config.RANDOM_SEED == 42
