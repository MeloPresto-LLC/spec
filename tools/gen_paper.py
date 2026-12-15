"""Fill the paper's tables from declared primary and comparison profiles."""
from common import PAPER_REGIONS, feature_index
from gen_docs import inject


def _cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def _enc(profile, fdata):
    encoding = profile["scope"]["encoding"]
    fmt = next(item for item in fdata["formats"] if item["id"] == encoding["format"])
    return f"{fmt['short']}: {encoding['dialect']}"


def _reference(entry):
    return f"[{entry['key']}](../docs/editorial-practice.md#ref-{entry['key']})"


def primary_order(profiles):
    """The paper follows roles, so an additional project profile needs no paper edits."""
    return sorted((pid for pid, profile in profiles.items() if profile.get("role") == "primary"),
                  key=lambda pid: (not pid.startswith("documentary-"), pid))


def positions_table(core, profiles, fdata, order):
    if not order:
        return "No primary profiles are selected. Set `role: primary` on the profiles to compare."
    selected = [profiles[pid] for pid in order]
    policies = [("Purpose", "aim"), ("Evidence admitted", "evidence"),
                ("Interventions", "interventions"), ("Uncertainty", "uncertainty"),
                ("Text or view established", "text_policy"), ("Destination defaults", "defaults"),
                ("Recovery commitment", "recovery")]
    rows = [(label, lambda profile, field=field: profile["editorial"][field]) for label, field in policies]
    rows += [("Format of the version of record", lambda profile: _enc(profile, fdata)),
             ("Literature basis", lambda profile: "; ".join(
                 f"{_reference(entry)} ({entry['relationship']})" for entry in profile["literature"])),
             ("Status", lambda profile: profile["status"].capitalize() +
              ("; proposed adaptation, not an endorsement by cited projects" if profile["status"] == "draft" else ""))]
    lines = ["| Choice | " + " | ".join(_cell(profile["title"]) for profile in selected) + " |",
             "|---|" + "---|" * len(selected)]
    for label, render in rows:
        lines.append(f"| {label} | " + " | ".join(_cell(render(profile)) for profile in selected) + " |")
    return "\n".join(lines)


def comparison_table(profiles, fdata):
    selected = [profile for profile in profiles.values() if profile.get("role") == "comparison"]
    if not selected:
        return "No comparison profiles are included in this project."
    lines = ["| Comparison profile | Distinct purpose or trade-off | Format | Literature basis |",
             "|---|---|---|---|"]
    for profile in selected:
        refs = "; ".join(_reference(entry) for entry in profile["literature"])
        lines.append(f"| `{profile['profile']}` | {_cell(profile['summary'])} | "
                     f"`{profile['scope']['encoding']['format']}` | {refs} |")
    return "\n".join(lines)


def examples_table(fdata, order, profiles):
    if not order:
        return "Select primary profiles to generate their worked examples."
    lines = ["| Example | Rules | " + " | ".join(_cell(profiles[pid]["title"]) for pid in order) + " |",
             "|---|---|" + "---|" * len(order)]
    for fixture in fdata["fixtures"]:
        if fixture.get("paper"):
            rules = ", ".join(f"`{rule}`" for rule in fixture.get("rules", []))
            positions = " | ".join(_cell(fixture["positions"][pid]) for pid in order)
            lines.append(f"| {_cell(fixture['title'])} (`{fixture['id']}`) | {rules} | {positions} |")
    return "\n".join(lines)


def formats_table(core, fdata):
    fidx = feature_index(fdata)
    used = list(dict.fromkeys(feature for fixture in fdata["fixtures"] if fixture.get("paper")
                              for feature in fixture["features"]))
    status = {key: value["label"] for key, value in fdata["statuses"].items()}
    evidence = {"documented": "", "inference": " (inferred)", "unverified": " (unverified)"}
    lines = ["| Feature | " + " | ".join(fmt["short"] for fmt in fdata["formats"]) + " |",
             "|---|" + "---|" * len(fdata["formats"])]
    for feature in used:
        cells = [fidx[feature]["cells"][fmt["id"]] for fmt in fdata["formats"]]
        labels = " | ".join(status[cell["status"]] + evidence[cell["evidence"]] for cell in cells)
        lines.append(f"| `{feature}`: {fidx[feature]['feature']} | {labels} |")
    return "\n".join(lines)


def state_box(core, profiles, fdata, notes):
    domains = {}
    for rule in core["rules"]:
        domain = rule["id"].split(".")[0]
        domains[domain] = domains.get(domain, 0) + 1
    linked = sum(bool(feature["rules"]) for feature in fdata["features"])
    tested = sum(bool(cell["tested"]) for feature in fdata["features"] for cell in feature["cells"].values())
    nformats = len(fdata["formats"])
    return "\n".join([
        f"- Principles version {core['principles_version']}: {len(core['rules'])} rules (" +
        ", ".join(f"{count} {domain}" for domain, count in domains.items()) + ").",
        "- Profiles: " + ", ".join(f"`{pid}` ({profile['role']}, {profile['status']})"
                                    for pid, profile in profiles.items()) + ".",
        f"- Local notes for `{notes['profile']}`: {len(notes['notes'])}.",
        f"- Formats data {fdata['formats_version']}: {len(fdata['features'])} features in {nformats} formats "
        f"({len(fdata['features']) * nformats} assessments), {linked} linked to a rule, "
        f"{len(fdata['sources'])} primary sources.",
        f"- Fixtures: {len(fdata['fixtures'])}, of which {sum(bool(fixture.get('paper')) for fixture in fdata['fixtures'])} "
        f"are worked examples in this paper. Assessments with a recorded test: {tested}. "
        "Worked examples describe editorial outcomes; they do not count as executed conversion tests.",
    ])


def gen_paper(core, profiles, fdata, notes):
    order = primary_order(profiles)
    path = "paper/paper.md"
    regions = {"two-positions": positions_table(core, profiles, fdata, order),
               "comparison-profiles": comparison_table(profiles, fdata),
               "worked-examples": examples_table(fdata, order, profiles),
               "paper-formats": formats_table(core, fdata),
               "state-box": state_box(core, profiles, fdata, notes)}
    for name in PAPER_REGIONS:
        inject(path, name, regions[name])
