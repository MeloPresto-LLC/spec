# Scores of Scores: editorial framework, profiles and format evidence

A reusable framework for defining musical transcription and editorial projects: their aims, evidence, interventions, practical fidelity commitments and formats. Two main profiles demonstrate source-documentary transcription and a comprehensive critical edition; comparison profiles describe other editorial purposes.

Draft revision **2026-12-05**. All bundled profiles are explicit draft adaptations, not endorsements by the scholars, publishers or projects cited. Start with [Defining a project](docs/defining-a-project.md) and [Editorial practice and references](docs/editorial-practice.md).

**Read it:** [`site/index.html`](site/index.html) is a single stand-alone page (no server, no external files) with the rules and Notes, and [`site/formats.html`](site/formats.html) is the format reader. Or read the Markdown:

<!-- BEGIN docmap -->
| Document | Answers | Audience |
|---|---|---|
| [Start here](docs/start-here.md) | A short orientation to the rules and how they fit together | Everyone |
| [Principles framework](docs/principles-framework.md) | How the layers work, the tiers and boundary test, rule anatomy, relations, derived treatments, versioning, adoption | Anyone, including other projects |
| [Defining a project](docs/defining-a-project.md) | Choose a purpose, evidence policy, profile, format commitments and review workflow | Editors and project maintainers |
| [Editorial practice and references](docs/editorial-practice.md) | Scholarly terminology, the basis and limits of each example profile, and the bibliography | Editors, researchers, profile authors |
| [Rules table](docs/principles-rules.md) | Every rule, primary-profile comparison, and complete policies and commitments for all profiles (generated) | Transcribers, reviewers, other projects |
| [Format support](docs/format-support.md) | Registered format capabilities and feature-specific profile commitments (generated) | Profile authors, transcribers |
| [Format reader](site/formats.html) | The full formats dataset as a searchable matrix, with worked cases and sources (generated) | Anyone choosing or comparing formats |
| [Notes for Transcribers](docs/notes-for-transcribers.md) | Day-to-day local notes for the Scores of Scores profile (generated) | Transcribers and reviewers |
| [Glossary](docs/glossary.md) | The terms used across the documents (generated) | Everyone |
| [Project overview](docs/overview.md) | Scope, pipeline and conventions of the wider project | Developers, maintainers, funders |
| [Paper](paper/paper.md) | The framework, the primary and comparison profiles, worked situations and their scholarly basis | Researchers |
<!-- END docmap -->

Rules and Notes are cited by permanent ID, for example `read.preserve-errors` or `workflow.unclear-cases`; format features as `fmt.fingering`.

## Repository layout

```
core/         principles.yaml (rules, source of truth), glossary.yaml
formats/      formats.yaml, sources.yaml, features/<category>.yaml, cases.yaml, fixtures.yaml
profiles/     primary and comparison profiles; add your own role: project profile
notes/        registry.yaml (local notes, source of truth), preamble.md
schemas/      JSON Schemas for the core, profile, Notes and format registries
tools/        build.py (validate and generate), build_site.py, gen_*.py, templates/
tests/        verify_formats.py (the reader's search, filter and export logic), test_checks.py
docs/         hand-written and generated Markdown
paper/        paper.md (tables are generated)
references.bib scholarly bibliography, mapped to profiles in docs/editorial-practice.md
examples/     project-manifest.yaml (planning template, not a validated edition)
build/        profiles.json, principles.json/csv, notes.json, formats.json/csv
site/         index.html, formats.html (generated, stand-alone)
```

**Generated files:** everything in `build/` and `site/`, `docs/principles-rules.md`, `docs/format-support.md`, `docs/glossary.md`, `docs/notes-for-transcribers.md`, the document maps in this README and `docs/overview.md`, and the tables between markers in `paper/paper.md`. Edit the YAML, not the output.

## Build

```
pip install -r requirements.txt
python3 tools/build.py          # validate every layer and link, then generate everything
python3 tools/build.py check    # validate only
python3 tests/verify_formats.py # needs Node.js; checks the format reader
python3 tests/test_checks.py    # checks profile adoption and rejection of inconsistent registries
```

`build.py` validates schemas and declared cross-file constraints. It exits non-zero for an unknown rule, note or feature reference, an adopted tension with no precedence, a cycle in precedence, a rule adopted while one it requires is OFF, a strength assigned to a proposed rule, a Note that applies a normalisation the profile does not permit, a derived mark treatment that a fixture contradicts, a duplicate ID or alias, unsupported native commitments, missing qualifications, unknown bibliography keys, and other registered checks. CI runs it on every push. Editorial agreement and musical fidelity require separate review and format tests. The build checks structure only; no conversion, engraving or playback of a musical score is tested here.

## Use the data

`build/profiles.json` carries complete editorial policies, literature mappings and feature commitments. `build/principles.json` and `build/principles.csv` carry every rule with its strength in each profile; `build/notes.json` carries every Note; `build/formats.json` and `build/formats.csv` carry every format feature, cell and linked rule.

## Adopt the Principles

Copy a suitable example to a new file under `profiles/`, assign a unique ID and `role: project`, and define your editorial policy, rule choices, exact format and feature commitments. Link your local notes and run the build. The paper compares profiles with `role: primary`; an additional project profile does not require new paper fixture positions. The [adoption guide](docs/defining-a-project.md) explains the supported workflow and how to extend the registry for another format or repertoire. Keep the bundled SoS profile while using its bundled Notes registry.

## Cite

See [`CITATION.cff`](CITATION.cff). Cite a rule as `read.preserve-errors@2026-12-05` and a format feature as `fmt.fingering@2026-11`. Pin the repository commit and profile revision. This draft does not create a release tag or DOI. Scholarly references are collected in [`references.bib`](references.bib).

## Licence

Text, data and schemas are CC BY 4.0; code is MIT. See [`LICENSING.md`](LICENSING.md).
