import pytest

from pipeline_toolkit.catalog import Module, ModuleCatalog, load_catalog, plan_affected_modules


def catalog() -> ModuleCatalog:
    return ModuleCatalog(
        modules=(
            Module("catalog", ("modules/catalog/**",), (), "./gradlew :modules:catalog:test", "medium"),
            Module("spring-api", ("apps/spring-api/**",), ("catalog",), "./gradlew :apps:spring-api:test", "heavy"),
            Module("audio", ("modules/audio/**",), (), "./gradlew :modules:audio:test", "medium"),
        ),
        always_full_paths=("build-logic/**",),
    )


def test_planner_selects_changed_module_and_reverse_dependency():
    plan = plan_affected_modules(catalog(), ("modules/catalog/src/Catalog.java",))

    assert plan.full_suite is False
    assert plan.reason == "affected"
    assert tuple(module.id for module in plan.modules) == ("catalog", "spring-api")


def test_planner_falls_back_to_full_suite_for_common_path():
    plan = plan_affected_modules(catalog(), ("build-logic/src/main/kotlin/conventions.gradle.kts",))

    assert plan.full_suite is True
    assert plan.reason == "always-full-path"
    assert tuple(module.id for module in plan.modules) == ("audio", "catalog", "spring-api")


def test_catalog_loader_reads_v1_yaml(tmp_path):
    path = tmp_path / "catalog.yml"
    path.write_text(
        """version: 1
modules:
  - id: catalog
    kind: gradle
    paths: [modules/catalog/**]
    depends_on: []
    test_command: ./gradlew :modules:catalog:test --no-daemon
    tier: pr-and-release
    resource_profile: medium
always_full_paths: [build-logic/**]
"""
    )

    catalog = load_catalog(path)

    assert catalog.modules[0].id == "catalog"
    assert catalog.always_full_paths == ("build-logic/**",)


@pytest.mark.parametrize("paths", [
    ("modules/catalog/src/Catalog.java", "unregistered/config.yml"),
    ("unregistered/config.yml", "modules/catalog/src/Catalog.java"),
    ("unregistered/config.yml",),
])
def test_unknown_path_requires_full_suite_even_with_known_changes(paths):
    plan = plan_affected_modules(catalog(), paths)
    assert plan.full_suite is True
    assert plan.reason == "unknown-path"
    assert tuple(module.id for module in plan.modules) == ("audio", "catalog", "spring-api")


def test_always_full_path_takes_precedence_over_unknown_and_known_paths():
    plan = plan_affected_modules(catalog(), (
        "modules/catalog/src/Catalog.java", "unknown.yml", "build-logic/conventions.gradle.kts",
    ))
    assert plan.full_suite is True
    assert plan.reason == "always-full-path"


def test_multiple_known_paths_preserve_affected_selection():
    plan = plan_affected_modules(catalog(), (
        "modules/catalog/src/Catalog.java", "apps/spring-api/src/Main.java",
    ))
    assert plan.full_suite is False
    assert plan.reason == "affected"
    assert tuple(module.id for module in plan.modules) == ("catalog", "spring-api")


@pytest.mark.parametrize("field,value", [
    ("version", True), ("version", 1.0),
    ("paths", "modules/catalog/**"), ("paths", [1]),
    ("paths", []), ("depends_on", "catalog"),
    ("depends_on", [None]), ("id", ""), ("id", ["catalog"]),
    ("test_command", 42), ("resource_profile", " "),
    ("always_full_paths", "build-logic/**"),
    ("always_full_paths", [None]),
])
def test_catalog_loader_rejects_malformed_field_types(tmp_path, field, value):
    import yaml
    module = dict(id="catalog", paths=["modules/catalog/**"], depends_on=[],
                  test_command="./gradlew test", resource_profile="medium")
    document = dict(version=1, modules=[module], always_full_paths=[])
    if field in ("version", "always_full_paths"):
        document[field] = value
    else:
        module[field] = value
    path = tmp_path / "catalog.yml"
    path.write_text(yaml.safe_dump(document))
    with pytest.raises(ValueError):
        load_catalog(path)
