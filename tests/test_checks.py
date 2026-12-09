#!/usr/bin/env python3
"""Exercise adoption, extensibility and failure diagnostics in isolated repository copies."""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from common import load  # noqa: E402

KEEP = ["core", "formats", "profiles", "notes", "schemas", "tools", "docs", "examples", "README.md", "paper", "references.bib"]
DOC = "profiles/documentary-2026-11.yaml"
CRITICAL = "profiles/critical-2026-11.yaml"
SOS = "profiles/sos-2026-11.yaml"
OPEN = "profiles/openscore-2026-11.yaml"


def run(mutate, command="check", verify=None):
    with tempfile.TemporaryDirectory() as directory:
        target = Path(directory)
        for name in KEEP:
            (shutil.copytree if (ROOT / name).is_dir() else shutil.copy)(ROOT / name, target / name)
        mutate(target)
        result = subprocess.run([sys.executable, str(target / "tools" / "build.py"), command],
                                capture_output=True, text=True, cwd=target)
        output = result.stdout + result.stderr
        if result.returncode == 0 and verify:
            verify(target)
        return result.returncode, output


def edit(path, mutation):
    def apply(target):
        full_path = target / path
        value = load(full_path)
        mutation(value)
        full_path.write_text(yaml.safe_dump(value, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
    return apply


def set_strength(rule, strength):
    return lambda profile: profile["strengths"].__setitem__(rule, strength)


def fixture(fixtures, identifier):
    return next(item for item in fixtures if item["id"] == identifier)


def commitment(profile, identifier):
    return next(item for item in profile["commitments"] if item["feature"] == identifier)


def add_project_profile(target):
    value = load(target / DOC)
    value.update(profile="example-project-2026-11", title="An additional local project", role="project", literature=[])
    (target / "profiles" / "example-project-2026-11.yaml").write_text(
        yaml.safe_dump(value, sort_keys=False, allow_unicode=True), encoding="utf-8")


def verify_export(target):
    profiles = json.loads((target / "build" / "profiles.json").read_text())["profiles"]
    profile = profiles["example-project-2026-11"]
    assert profile["role"] == "project" and profile["commitments"] and profile["editorial"]


def add_format(target):
    """A synthetic format demonstrates extension of the registry, not a new factual assessment."""
    path = target / "formats" / "formats.yaml"
    value = load(path)
    extra = copy.deepcopy(next(fmt for fmt in value["formats"] if fmt["id"] == "musicxml"))
    extra.update(id="test-format", short="TEST", name="Synthetic test format", role="Test fixture only")
    value["formats"].append(extra)
    path.write_text(yaml.safe_dump(value, sort_keys=False, allow_unicode=True), encoding="utf-8")
    for path in (target / "formats" / "features").glob("*.yaml"):
        features = load(path)
        for feature in features:
            feature["cells"]["test-format"] = copy.deepcopy(feature["cells"]["musicxml"])
        path.write_text(yaml.safe_dump(features, sort_keys=False, allow_unicode=True), encoding="utf-8")
    add_project_profile(target)
    edit("profiles/example-project-2026-11.yaml", lambda profile: profile["scope"]["encoding"].update(
        format="test-format", dialect="Synthetic MusicXML-like registry fixture, for testing only"))(target)


def remove_active_precedence(profile):
    pair = {"correct.in-place", "read.preserve-errors"}
    assert all(profile["strengths"][rule] != "OFF" for rule in pair)
    profile["precedence"] = [item for item in profile["precedence"] if {item["over"], item["under"]} != pair]


def off_exception_cycle(profile):
    assert profile["strengths"]["correct.in-place"] == "OFF"
    profile["precedence"] += [
        {"over": "read.preserve-errors", "under": "correct.in-place", "reason": "Test unused ordering"},
        {"over": "correct.in-place", "under": "read.preserve-errors", "reason": "OFF cannot activate this ordering"}]


def unsupported_native(profile):
    profile["commitments"] = [item for item in profile["commitments"] if item["feature"] != "fmt.critical-apparatus"]
    profile["commitments"].append({"feature": "fmt.critical-apparatus", "treatment": "preserve", "route": "native",
                                   "requirement": "MUST", "details": "Deliberate invalid test promise", "recovery": "encoded"})


def remove_qualified_conditions(profile):
    formats = []
    for path in (ROOT / "formats" / "features").glob("*.yaml"):
        formats.extend(load(path))
    fidx = {feature["id"]: feature for feature in formats}
    fmt = profile["scope"]["encoding"]["format"]
    entry = next(item for item in profile["commitments"]
                 if item["route"] == "native" and fidx[item["feature"]]["cells"][fmt]["status"] == "qualified")
    entry.pop("conditions", None)


def unknown_position(fixtures):
    value = fixture(fixtures, "fx.slur-ambiguity")
    value["positions"]["no-such-profile"] = value["positions"].pop("sos-2026-11")


def unknown_treatment_profile(fixtures):
    value = fixture(fixtures, "fx.fingering")["expect_treatment"]
    value["no-such-profile"] = value.pop("sos-2026-11")


def duplicate_profile(target):
    shutil.copy(target / DOC, target / "profiles" / "duplicate.yaml")


def bypass_mark_commitment(target):
    profile = load(target / SOS)
    profile.update(profile="invalid-mark-project", role="project")
    profile["scope"]["marks"] = {"fingering": {"treatment": "transcribe", "reason": "Deliberately invalid override"}}
    (target / "profiles" / "invalid-mark-project.yaml").write_text(
        yaml.safe_dump(profile, sort_keys=False, allow_unicode=True), encoding="utf-8")


def unknown_prose_citation(target):
    path = target / "paper" / "paper.md"
    path.write_text(path.read_text(encoding="utf-8") +
                    "\nA broken [reference](../docs/editorial-practice.md#ref-noSuchReference).\n", encoding="utf-8")


CASES = [
    ("unresolved adopted tension", edit(OPEN, remove_active_precedence), "unresolved tension"),
    ("adopted rule requires an OFF rule", edit(DOC, set_strength("declare.fidelity-contract", "OFF")), "requires declare.fidelity-contract"),
    ("unknown feature link on a rule", edit("core/principles.yaml", lambda core: core["rules"][0].update(format_features=["fmt.no-such-feature"])), "unknown feature fmt.no-such-feature"),
    ("accepted extension that is not an extension", edit(SOS, lambda profile: profile["scope"]["encoding"]["accept_extensions"].append("fmt.stem-direction")), "is not 'extension'"),
    ("fixture contradicts the derivation", edit("formats/fixtures.yaml", lambda values: fixture(values, "fx.fingering")["expect_treatment"].update({"sos-2026-11": "transcribe"})), "expected fingering to be 'transcribe'"),
    ("note applies an unpermitted correction", edit("notes/registry.yaml", lambda notes: notes["notes"][0].update(applies=["correct.in-place"])), "does not permit"),
    ("extension lacks its dialect", edit("formats/features/notation-repertoire.yaml", lambda features: next(item for item in features if item["id"] == "fmt.fingering")["cells"]["krn"].update(subset="")), "must name the extension"),
    ("position cites an unknown rule", edit("formats/fixtures.yaml", lambda values: fixture(values, "fx.slur-ambiguity")["positions"].update({"sos-2026-11": "Apply `read.no-such-rule`."})), "cites unknown rule read.no-such-rule"),
    ("position names an unknown profile", edit("formats/fixtures.yaml", unknown_position), "positions: unknown profile no-such-profile"),
    ("treatment names an unknown profile", edit("formats/fixtures.yaml", unknown_treatment_profile), "expect_treatment: unknown profile no-such-profile"),
    ("proposed rule has a strength", edit("core/principles.yaml", lambda core: core["rules"][0].update(status="proposed")), "strength given for proposed rule"),
    ("unknown bibliography key in a profile", edit(DOC, lambda profile: profile["literature"][0].update(key="noSuchReference")), "unknown bibliography key noSuchReference"),
    ("unknown bibliography key in prose", unknown_prose_citation, "unknown bibliography key noSuchReference"),
    ("unknown commitment feature", edit(DOC, lambda profile: profile["commitments"][0].update(feature="fmt.no-such-feature")), "commitment names unknown feature fmt.no-such-feature"),
    ("unsupported native apparatus promise", edit(DOC, unsupported_native), "native route conflicts"),
    ("qualified native route lacks conditions", edit(DOC, remove_qualified_conditions), "qualified native route needs explicit conditions"),
    ("source consultation cannot be called encoded recovery", edit(DOC, lambda profile: profile["commitments"][0].update(route="facsimile", recovery="encoded")), "encoded recovery requires"),
    ("unknown format has a useful diagnostic", edit(DOC, lambda profile: profile["scope"]["encoding"].update(format="no-such-format")), "unknown format no-such-format"),
    ("duplicate profile identities are rejected", duplicate_profile, "duplicate profile"),
    ("duplicate registered format identities are rejected", edit("formats/formats.yaml", lambda value: value["formats"].append(copy.deepcopy(value["formats"][0]))), "duplicate format id"),
    ("adoption needs a basis for every active choice", edit(DOC, lambda profile: profile.update(status="adopted", basis={})), "adopted profile has no basis"),
    ("mark override cannot bypass format commitments", bypass_mark_commitment, "transcribe needs a supported"),
]

if __name__ == "__main__":
    failed = 0
    code, output = run(lambda target: None)
    assert code == 0, "the unmodified repository must pass:\n" + output
    positives = [
        ("additional project profile builds without rewriting shared fixtures", add_project_profile, "all", verify_export),
        ("additional registered format builds and exports a local profile", add_format, "all", verify_export),
        ("OFF rules cannot activate an exception or precedence cycle", edit(SOS, off_exception_cycle), "check", None),
    ]
    for name, mutation, command, verify in positives:
        code, output = run(mutation, command, verify)
        good = code == 0
        failed += not good
        print(("PASS" if good else "FAIL") + ": " + name +
              ("" if good else f"\n   expected success, got exit {code}:\n{output[:1000]}"))
    for name, mutation, expected in CASES:
        code, output = run(mutation)
        good = code != 0 and expected in output and "Traceback" not in output
        failed += not good
        print(("PASS" if good else "FAIL") + ": " + name +
              ("" if good else f"\n   expected {expected!r}, got exit {code}:\n{output[:1000]}"))
    sys.exit(1 if failed else 0)
