# Scores of Scores: project overview

*SoS project context, updated for framework draft 2026-12-05. This page describes the original pragmatic transcription project and its proposed infrastructure; it does not limit the reusable editorial framework. Documents marked "not yet public" remain in preparation.*

The Scores of Scores project aims to provide open, citable digital encodings of public-domain musical sources. Its pragmatic KRN transcription policy remains a comparison profile in this repository. The wider framework now also defines source-documentary transcription, comprehensive critical editions and other editorial purposes; those projects can adopt their own profiles without taking on the local platform plan below.

## The original SoS project scope

| | |
|---|---|
| **Input** (assumed, not owned) | The source PDF. It is referenced by ID and hash, and the pages where each transcription sits are recorded. The scans are neither hosted nor controlled. |
| **What we produce** | Pragmatic transcriptions of one source each, with declared normalisations, omissions and recovery routes, as a version of record (VoR) in KRN, with metadata and an editorial report. A separate layer of corrections for clear source errors (`correct.layer`). Derived files (MusicXML, SVG and so on). |
| **What we provide to others** | A reliable, citable foundation for downstream work: pinned versions (`work@version`), hashes, a judgement-free collation of transcriptions of the same work, and the format evidence in `formats/`. |
| **Planned infrastructure** | A platform of about 28K composer repos, an index, a public site and API, a review and corrections workflow, and long-term preservation (trust levels, signed releases, fixity, archiving). |
| **Outside this local profile** | Editorial work of any kind beyond the clear-error correction (critical or performing editions, choosing between readings, apparatus, performance practice) and hosting the source scans. |

## How the project is organised

Four layers, so that the core can be adopted by other projects with different priorities and different formats:

| Layer | Holds | Where |
|---|---|---|
| **Core** | The rules, their domains and themes, how they relate, the three tiers, the glossary | `core/` |
| **Formats** | What KRN, MusicXML, MuseScore's native format and MEI can express, with evidence, sources and fixtures | `formats/` |
| **Profile** | A project's purpose, evidence policy, strengths, precedence, format commitments and recovery routes | `profiles/` |
| **Local notes** | Tool settings, placement, workflow, report format, editorial suggestions | `notes/` |

Rules are cited by permanent ID, `domain.slug` (for example `read.preserve-errors`, `normalise.clef`); format features by `fmt.slug`. `python3 tools/build.py` validates the layers and the links between them and generates the documents, the data files, the format reader and the paper's tables.

For this local workflow, an identified source PDF is transcribed under the SoS profile and local Notes. The encoding, report and associated records form a versioned package. A separate correction layer and derived formats refer to that pinned version. A critical or performing edition can use the package as evidence while declaring its own profile, sources and decisions within the same framework.

## The documents

<!-- BEGIN docmap -->
| Document | Answers | Audience |
|---|---|---|
| [Start here](start-here.md) | A short orientation to the rules and how they fit together | Everyone |
| [Principles framework](principles-framework.md) | How the layers work, the tiers and boundary test, rule anatomy, relations, derived treatments, versioning, adoption | Anyone, including other projects |
| [Defining a project](defining-a-project.md) | Choose a purpose, evidence policy, profile, format commitments and review workflow | Editors and project maintainers |
| [Editorial practice and references](editorial-practice.md) | Scholarly terminology, the basis and limits of each example profile, and the bibliography | Editors, researchers, profile authors |
| [Rules table](principles-rules.md) | Every rule, primary-profile comparison, and complete policies and commitments for all profiles (generated) | Transcribers, reviewers, other projects |
| [Format support](format-support.md) | Registered format capabilities and feature-specific profile commitments (generated) | Profile authors, transcribers |
| [Format reader](../site/formats.html) | The full formats dataset as a searchable matrix, with worked cases and sources (generated) | Anyone choosing or comparing formats |
| [Notes for Transcribers](notes-for-transcribers.md) | Day-to-day local notes for the Scores of Scores profile (generated) | Transcribers and reviewers |
| [Glossary](glossary.md) | The terms used across the documents (generated) | Everyone |
| [Project overview](overview.md) | Scope, pipeline and conventions of the wider project | Developers, maintainers, funders |
| [Paper](../paper/paper.md) | The framework, the primary and comparison profiles, worked situations and their scholarly basis | Researchers |
<!-- END docmap -->

| Not yet public | Answers | Audience |
|---|---|---|
| Platform Design | Where do files live, and how do people reach, search and improve them? | Developers, maintainers |
| VoR Management Plan | What makes a file a version of record, how does it change, and how do we keep it trustworthy at scale? | Maintainers, stewards, developers |

The schemas in [`schemas/`](../schemas/) cover the core registry, profiles, Notes registry, formats data and glossary. The sidecar schema (with PDF page ranges) and the corrections-layer schema are not yet public. The new [project manifest](../examples/project-manifest.yaml) is a planning template, not a replacement for those schemas or an assertion that a musical package has been tested.

## Conventions

- **For this SoS profile, the VoR records the source with declared normalisations,** errors included. Some original display detail remains recoverable only from the source. A corrected view is derived from the transcription and the corrections layer. Other profiles define their own version of record.
- **Rule IDs:** `domain.slug`, permanent, never reused. Earlier `TP` codes survive as aliases in the registry and the rules table's concordance. Notes have IDs of the form `area.slug`; the previous guide's codes (`T2.2.1`) survive as aliases.
- **Versions:** the Principles, the formats data and the Notes use date versions (YYYY-MM or YYYY-MM-DD). Each transcription records `principles_version`, `profile`, `notes_version` and the `normalisations` applied. Transcription version numbers mean something checkable: MAJOR for structure, MINOR for notated content, PATCH for everything else. Trust levels T0 to T3 are shown separately.
- **Derived files** live in the object store under content-addressed keys, not in git (VoR plan, section 8; not yet public).
- **Page information** is recorded as physical PDF page ranges per source file. Bounding boxes are not part of the VoR.
- **Identifiers:** the composer authority ID is a Wikidata Q-ID, shown only as a placeholder in these documents.

## Reading order

- **New transcriber:** Principles framework (sections 1 to 3), the rules table, then the Notes.
- **Reviewer:** the above, then the VoR plan sections 4 to 6 (not yet public).
- **Developer or maintainer:** the core registry and schemas now; Platform Design and the VoR plan when published.
- **Another project adopting the Principles:** Principles framework, then `core/principles.yaml` and `formats/`; write your own profile.
- **Choosing a format:** the format reader, then Format support.
- **Steward or funder:** this overview, then the VoR plan sections 1, 9 to 16 (not yet public).
