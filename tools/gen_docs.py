"""Generate the Markdown documents and JSON/CSV data from the YAML sources."""
import csv
import json
import re

from common import ROOT, expressible, feature_index, load, mark_status

REL_ORDER = ["refines", "exception-of", "requires", "tension-with", "see-also"]
REL_LABEL = {"refines": "refines", "exception-of": "exception of", "requires": "requires",
             "tension-with": "tension with", "see-also": "see also"}


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def rel_text(r):
    parts = []
    for k in REL_ORDER:
        t = r.get("relations", {}).get(k)
        if t:
            parts.append(f"{REL_LABEL[k]} " + ", ".join(f"`{x}`" for x in t))
    if r.get("format_features"):
        parts.append("formats " + ", ".join(f"`{x}`" for x in r["format_features"]))
    return "; ".join(parts) or "-"


def table_cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def profile_contract(profile, fidx):
    """Render authored policies separately from evidence about format capability."""
    lines = [profile["summary"], "", "**Editorial policy:**", "", "| Dimension | Commitment |", "|---|---|"]
    labels = {"aim": "Purpose", "evidence": "Evidence", "interventions": "Interventions",
              "uncertainty": "Uncertainty", "text_policy": "Text or views", "defaults": "Defaults",
              "recovery": "Recovery"}
    for key, label in labels.items():
        lines.append(f"| {label} | {table_cell(profile['editorial'][key])} |")
    lines += ["", "**Literature and attribution:**", "",
              "These references link to the [account of editorial practice](editorial-practice.md); "
              "the complete entries are in [the bibliography](../references.bib).", ""]
    for entry in profile["literature"]:
        lines.append(f"- [{entry['key']}](editorial-practice.md#ref-{entry['key']}) "
                     f"({entry['relationship']}): {entry['note']}")
    lines += ["", "**Feature commitments:**", "",
              "These rows declare what this profile requires. The format status is evidence about representability; "
              "conditions and fallback text still require review and testing in the chosen application. "
              "Recovery is from the encoding (`encoded`), associated records (`associated`), the linked source (`source`), "
              "or is not promised (`none`). A source link permits consultation; it is not reconstruction from encoded data.",
              "", "| Feature | Requirement and treatment | Route / format status | Recovery | Policy, conditions and fallback |",
              "|---|---|---|---|---|"]
    fmt = profile["scope"]["encoding"]["format"]
    for commitment in profile["commitments"]:
        fid = commitment["feature"]
        status = fidx[fid]["cells"][fmt]["status"]
        detail = commitment["details"]
        for key in ("conditions", "fallback"):
            if commitment.get(key):
                detail += f" **{key.capitalize()}:** {commitment[key]}"
        lines.append(f"| `{fid}` | {commitment['requirement']} {commitment['treatment']} | "
                     f"{commitment['route']} / {status} | {commitment['recovery']} | {table_cell(detail)} |")
    lines += ["", "**Complete rule choices:**", "", "| Strength | Rules |", "|---|---|"]
    for strength in ("MUST", "SHOULD", "MAY", "OFF"):
        selected = [f"`{rule}`" for rule, value in profile["strengths"].items() if value == strength]
        lines.append(f"| {strength} | {', '.join(selected) or 'None'} |")
    return lines


def gen_principles(core, profiles, fdata):
    fidx = feature_index(fdata)
    pids = list(profiles)
    primary_ids = sorted((p for p in pids if profiles[p].get("role") == "primary"),
                         key=lambda p: (not p.startswith("documentary-"), p))
    table_profiles = primary_ids or pids
    rules = core["rules"]
    flat = []
    for r in rules:
        dom = r["id"].split(".")[0]
        flat.append({
            "id": r["id"], "domain": dom, "domain_title": core["domains"][dom]["title"],
            "theme": r["theme"], "theme_title": core["themes"][r["theme"]]["title"],
            "kind": r["kind"], "title": r["title"], "statement": r["statement"],
            "strengths": {p: profiles[p]["strengths"].get(r["id"]) for p in pids},
            "relations": r.get("relations", {}), "format_features": r.get("format_features", []),
            "aliases": r.get("aliases", []), "status": r.get("status", "active")})
    write("build/principles.json", json.dumps({
        "principles_version": core["principles_version"], "profiles": pids,
        "mark_categories": {p: mark_status(core, profiles[p], fidx) for p in pids}, "rules": flat},
        indent=2, ensure_ascii=False) + "\n")
    write("build/profiles.json", json.dumps({
        "principles_version": core["principles_version"],
        "profiles": profiles,
        "mark_categories": {p: mark_status(core, profiles[p], fidx) for p in pids}},
        indent=2, ensure_ascii=False) + "\n")
    with open(ROOT / "build" / "principles.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "domain", "theme", "kind"] + [f"strength:{p}" for p in pids] +
                   ["title", "statement", "relations", "format_features", "aliases", "status"])
        for x in flat:
            rel = "; ".join(f"{k}: {' '.join(v)}" for k, v in x["relations"].items())
            w.writerow([x["id"], x["domain"], x["theme"], x["kind"]] + [x["strengths"][p] for p in pids] +
                       [x["title"], x["statement"], rel, " ".join(x["format_features"]), " ".join(x["aliases"]), x["status"]])

    L, a = [], None
    L_append = L.append
    L_append("# Editorial and transcription principles: rules and profiles")
    L_append("")
    L_append(f"*Generated from `core/principles.yaml` (version {core['principles_version']}), the profiles in `profiles/` and the formats data in `formats/`. Do not edit by hand; edit the sources and run `python3 tools/build.py`.*")
    L_append("")
    L_append("Profiles shown: " + ", ".join(f"**{profiles[p]['title']}** (`{p}`, {profiles[p]['status']})" for p in pids)
             + ". How the framework works is described in [Principles framework](principles-framework.md); what each format can express is in [Format support](format-support.md).")
    L_append("")
    L_append("The rules table compares the primary profiles. Each profile below includes its complete choices, "
             "editorial policy, literature basis and format commitments; comparison profiles represent distinct purposes, "
             "not a ranking of quality. All machine-readable profile fields are exported in `build/profiles.json`.")
    L_append("")
    L_append("## Tiers")
    L_append("")
    L_append("| Tier | Test |")
    L_append("|---|---|")
    for t in core["tiers"].values():
        L_append(f"| **{t['title']}** | {t['test']} |")
    L_append("")
    L_append("## Rules")
    L_append("")
    L_append("Strength is set by each profile: **MUST** always; **SHOULD** unless there is a recorded reason; **MAY** at discretion; **OFF** not adopted. For normalisations and corrections, MUST means always applied and OFF means not permitted.")
    for dom, d in core["domains"].items():
        L_append("")
        L_append(f"### {d['title']} (`{dom}`)")
        L_append("")
        L_append(d["description"])
        L_append("")
        L_append("| Theme | Rule | Statement | " + " | ".join(table_profiles) + " | Relations |")
        L_append("|---|---|---|" + "---|" * len(table_profiles) + "---|")
        for r in rules:
            if r["id"].split(".")[0] != dom:
                continue
            sts = " | ".join(profiles[p]["strengths"].get(r["id"], "—") for p in table_profiles)
            L_append(f"| {core['themes'][r['theme']]['title']} | <a id=\"{r['id']}\"></a>`{r['id']}` | **{r['title']}.** {table_cell(r['statement'])} | {sts} | {rel_text(r)} |")
    for pid in pids:
        pr = profiles[pid]
        L_append("")
        L_append(f"## Profile `{pid}`")
        L_append("")
        L_append(f"{pr['title']}. Role: **{pr['role']}**. Status: **{pr['status']}**.")
        if pr["status"] == "draft":
            undoc = sorted(set(pr["strengths"]) - set(pr.get("basis", {})))
            L_append("")
            L_append(f"Draft: {len(pr['strengths']) - len(undoc)} of {len(pr['strengths'])} strengths have individual basis notes. "
                     "The remaining choices are authored proposals interpreted through the policy and literature account below. "
                     "A literature citation does not establish adoption or endorsement by the cited project.")
        L_append("")
        L.extend(profile_contract(pr, fidx))
        L_append("")
        L_append("**Ranked aims** (highest first):")
        L_append("")
        for i, x in enumerate(pr.get("aim_order", []), 1):
            L_append(f"{i}. `{x['rule']}`" + (f" ({x['note']})" if x.get("note") else ""))
        L_append("")
        L_append("**Resolution of tensions:**")
        L_append("")
        L_append("| Wins | Over | Scope | Reason |")
        L_append("|---|---|---|---|")
        for p in pr["precedence"]:
            L_append(f"| `{p['over']}` | `{p['under']}` | {p.get('scope', '')} | {p['reason']} |")
        enc = pr["scope"]["encoding"]
        L_append("")
        L_append(f"**Format of the version of record:** `{enc['format']}`. {enc['dialect']}")
        L_append("")
        L_append("Extensions accepted: " + (", ".join(f"`{x}`" for x in enc["accept_extensions"]) or "none") + ".")
        L_append("")
        L_append("**Categories of source mark.** The treatment combines format evidence with explicit profile commitments. "
                 "Qualified or unknown capability needs review; an associated record or facsimile is distinguished from native encoding. "
                 "The editorial policy and adopted rules determine whether the material is retained, normalised or omitted.")
        L_append("")
        L_append("| Category | Treatment | Derived from |")
        L_append("|---|---|---|")
        for m in mark_status(core, pr, fidx):
            L_append(f"| {m['title']} (`{m['id']}`) | **{core['treatments'][m['treatment']]['title']}** | {m['reason']} |")
        if pr["scope"].get("unsupported_sources"):
            L_append("")
            L_append("**Source types not covered:** " + ", ".join(pr["scope"]["unsupported_sources"]) + ".")
    L_append("")
    L_append("**Structural precedence (all profiles):** an adopted rule that is an `exception-of` another wins over it within its scope. A rule set to OFF does not enable an exception. `refines` and `see-also` never conflict.")
    L_append("")
    L_append("## Concordance with earlier codes")
    L_append("")
    L_append("| Earlier code | Rule |")
    L_append("|---|---|")
    for al, i in sorted(((al, r["id"]) for r in rules for al in r.get("aliases", [])), key=lambda p: [int(x) for x in p[0][2:].split(".")]):
        L_append(f"| {al} | `{i}` |")
    L_append("")
    write("docs/principles-rules.md", "\n".join(L))
    return len(flat)


def gen_notes(notes, core, prof):
    flat = [dict(n, area_title=notes["areas"][n["area"]]["title"]) for n in notes["notes"]]
    write("build/notes.json", json.dumps({"notes_version": notes["notes_version"], "profile": notes["profile"], "notes": flat},
                                         indent=2, ensure_ascii=False) + "\n")
    pre = (ROOT / "notes" / "preamble.md").read_text(encoding="utf-8").strip()
    L = []
    a = L.append
    a(f"# {notes['title']}")
    a("")
    a(f"*Local notes for transcribers and reviewers. Version {notes['notes_version']}. Generated from `notes/registry.yaml`. Applies the profile `{notes['profile']}` of the Transcription Principles, version {core['principles_version']}. Part of the Scores of Scores document set (see the README).*")
    a("")
    a(pre)
    a("")
    a("## Contents")
    a("")
    a("| Area | Section |")
    a("|---|---|")
    for k, d in notes["areas"].items():
        a(f"| `{k}` | {d['title']} |")
    for area, d in notes["areas"].items():
        items = [n for n in notes["notes"] if n["area"] == area]
        if not items:
            continue
        a("")
        a(f"## {d['title']} (`{area}`)")
        a("")
        a(d["description"])
        for n in items:
            a("")
            a(f"<a id=\"{n['id']}\"></a>")
            a("")
            a(f"### `{n['id']}`: {n['title']}")
            a("")
            meta = f"*{n['kind']}*"
            if n.get("applies"):
                meta += "; applies " + ", ".join(f"[`{x}`](principles-rules.md#{x})" for x in n["applies"])
            a(meta)
            a("")
            a(n["statement"])
            for x in n.get("details", []):
                a("")
                a(f"- {x}")
            for x in n.get("exceptions", []):
                a("")
                a(f"- *Exception:* {x}")
            for e in n.get("examples", []):
                a("")
                a(f"- *Example:* {e['situation']} {e['handling']}")
            if n.get("aliases"):
                a("")
                a("Earlier codes: " + ", ".join(n["aliases"]) + ".")
    if notes.get("outside_this_version"):
        a("")
        a("## Outside this version")
        a("")
        a("These topics have no Note in this version. The core rules apply to them unchanged: keep what the source prints (`stance.doubt-means-preserve`) and record an observation (`declare.observations`). A later pinned version adds Notes for them.")
        a("")
        for x in notes["outside_this_version"]:
            a(f"- {x}")
    a("")
    a("## Concordance with the previous guide")
    a("")
    a("Codes not listed here moved to the core rules; see the concordance in the [rules table](principles-rules.md).")
    a("")
    a("| Earlier code | Note |")
    a("|---|---|")
    pairs = [(al, n["id"]) for n in notes["notes"] for al in n.get("aliases", [])]
    for al, i in sorted(pairs, key=lambda p: (p[0][0], [int(x) for x in p[0][1:].split(".")])):
        a(f"| {al} | `{i}` |")
    a("")
    write("docs/notes-for-transcribers.md", "\n".join(L))
    return len(flat)


def gen_format_support(core, profiles, fdata):
    fidx = feature_index(fdata)
    st = {k: v["label"] for k, v in fdata["statuses"].items()}
    tag = {"documented": "", "inference": " (inferred)", "unverified": " (unverified)"}
    all_pids = list(profiles)
    pids = sorted((p for p in all_pids if profiles[p].get("role") == "primary"),
                  key=lambda p: (not p.startswith("documentary-"), p)) or all_pids
    fm = [f for f in fdata["formats"]]
    L = []
    a = L.append
    a("# Format support for the rules")
    a("")
    a(f"*Generated from `core/principles.yaml`, `formats/` and the profiles. Formats data version {fdata['formats_version']}, research date {fdata['methodology']['date']}. Do not edit by hand.*")
    a("")
    a("Each rule that depends on what a format can express is linked to the relevant features. The table shows the status "
      "in each registered format and then the primary profiles' native capability. Profile commitments may instead use "
      "associated records or facsimiles; see [each profile's full contract](principles-rules.md). Status is a capability label, "
      "not a quality score. Documentation, inference and recorded conversion tests are distinct evidence (see "
      "[the formats reader](../site/formats.html) for mechanisms, conditions, test status and sources).")
    a("")
    a("Profile columns show **yes** for direct capability, **conditional** for qualified capability, "
      "**yes (extension accepted)** for an accepted extension, and **unverified** when capability is unknown. "
      "**Associated** identifies an explicit sidecar or facsimile route; **omitted** identifies a declared omission. "
      "Check the mechanisms and conditions in [the formats reader](../site/formats.html); a declared condition does not "
      "establish that the actual application satisfies it. The build checks condition declarations, not their empirical truth.")
    a("")
    a("**No** means the feature is not directly available or accepted as an extension under this derivation. A report or "
      "facsimile may meet the declared commitment, depending on the profile; the table does not establish conformance. "
      "The build checks that a promised native route has a direct or qualified capability, that qualified routes declare "
      "conditions, and that extension routes are accepted. It does not prove that the conditions hold in a particular application.")
    a("")
    head = "| Rule | Feature | " + " | ".join(f["short"] for f in fm) + " | " + " | ".join(f"`{p}`" for p in pids) + " |"
    a(head)
    a("|---|---|" + "---|" * (len(fm) + len(pids)))
    n_rows = 0
    for r in core["rules"]:
        for fid in r.get("format_features", []):
            f = fidx[fid]
            cells = " | ".join(st[f["cells"][x["id"]]["status"]] + tag[f["cells"][x["id"]]["evidence"]] for x in fm)
            ex = []
            for p in pids:
                ok, s, note = expressible(profiles[p], fid, fidx)
                commitment = next((c for c in profiles[p].get("commitments", []) if c["feature"] == fid), {})
                if commitment.get("route") in {"sidecar", "facsimile"}:
                    label = "associated"
                elif commitment.get("treatment") == "omit":
                    label = "omitted"
                else:
                    label = "conditional" if s == "qualified" else "unverified" if s == "unknown" else "yes" if ok else "no"
                ex.append(label + (f" ({note})" if note else ""))
            a(f"| `{r['id']}` | `{fid}`: {f['feature']} | {cells} | " + " | ".join(ex) + " |")
            n_rows += 1
    a("")
    unlinked = [f for f in fdata["features"] if not f["rules"]]
    a(f"{len(fdata['features']) - len(unlinked)} of {len(fdata['features'])} features are linked to at least one rule. The other {len(unlinked)} are context for choosing or comparing formats and carry no rule.")
    a("")
    a("## Mark categories")
    a("")
    a("| Category | Feature | " + " | ".join(f"`{p}`" for p in all_pids) + " |")
    a("|---|---|" + "---|" * len(all_pids))
    for k, c in core["mark_categories"].items():
        cols = " | ".join(next(m for m in mark_status(core, profiles[p], fidx) if m["id"] == k)["treatment"] for p in all_pids)
        a(f"| `{k}` | `{c.get('format_feature', '-')}` | {cols} |")
    a("")
    write("docs/format-support.md", "\n".join(L))
    return n_rows


def gen_glossary():
    g = load(ROOT / "core" / "glossary.yaml")
    L = ["# Glossary", "",
         "*Generated from `core/glossary.yaml`. The same terms are used in the rules, the Notes and the paper.*", "",
         "| Term | Meaning |", "|---|---|"]
    for t in g["terms"]:
        L.append(f"| **{t['term']}** | {t['meaning']} |")
    L.append("")
    write("docs/glossary.md", "\n".join(L))
    return len(g["terms"])


def docmap_table():
    m = load(ROOT / "docs" / "manifest.yaml")["documents"]
    L = ["| Document | Answers | Audience |", "|---|---|---|"]
    for d in m:
        L.append(f"| [{d['title']}]({{prefix}}{d['file']}) | {d['answers']} | {d['audience']} |")
    return "\n".join(L)


def inject(path, name, text):
    """Replace the text between <!-- BEGIN name --> and <!-- END name --> markers."""
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    pat = re.compile(r"(<!-- BEGIN " + re.escape(name) + r" -->).*?(<!-- END " + re.escape(name) + r" -->)", re.S)
    if not pat.search(s):
        raise SystemExit(f"{path}: missing markers for {name}")
    p.write_text(pat.sub(lambda m: m.group(1) + "\n" + text + "\n" + m.group(2), s), encoding="utf-8")


def gen_docmap():
    table = docmap_table()
    inject("README.md", "docmap", table.replace("{prefix}", ""))
    # Links inside docs/ are relative to docs/; others climb one level.
    docs_table = re.sub(r"\{prefix\}docs/", "", table).replace("{prefix}", "../")
    inject("docs/overview.md", "docmap", docs_table)
