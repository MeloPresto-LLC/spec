# Principles framework

*Draft revision 2026-12-05. The [rules table](principles-rules.md) is generated from the registry and profiles. [Editorial practice and references](editorial-practice.md) explains the scholarly basis; [Defining a project](defining-a-project.md) gives the adoption procedure.*

## 1. Purpose and scope

This framework lets a project define what it is making, which evidence it uses, what it preserves or changes, and what its chosen formats can deliver. It supports source transcriptions, critical editions, diplomatic and genetic studies, performing editions, and combinations with separately identified outputs. It is extensible: the current feature inventory and example profiles do not cover every repertoire, notation or editorial tradition.

The two main examples are **source-documentary transcription** and **critical edition**. The former records one identified source as closely as reasonably possible in a named destination format. The latter establishes a comprehensive, usable text from the relevant evidence and makes its decisions inspectable. Neither label alone specifies the treatment of every feature. Profiles supply those commitments.

A PDF-to-symbolic conversion necessarily changes representation. The framework therefore makes no universal promise of exact visual reproduction, judgement-free reading, or recovery of every source detail from an output file. A project declares which distinctions it preserves in structured data, which it records in associated material, and which require consulting the source. The word *fidelity* describes those choices throughout the framework; it is not an extra score or a separate test that overrides them.

## 2. Four layers

| Layer | Holds | Source |
|---|---|---|
| **Core** | Adoptable obligations and permissions, their relationships, and shared terminology | `core/principles.yaml`, `core/glossary.yaml` |
| **Format evidence** | What a registered format or dialect can express, with mechanisms, qualifications and references | `formats/` |
| **Profile** | Purpose, evidence and intervention policy, rule strengths, priorities, format commitments and recovery routes | `profiles/` |
| **Local notes** | Application settings, house style and concrete working procedures within a profile | `notes/` or a project's linked notes |

The core contains alternatives; it does not impose every rule on every project. A profile assigns a strength to every active rule, including **OFF** for an alternative it does not adopt. A reusable new policy belongs in the registry; its adoption and priority belong in a profile. Local notes can narrow an adopted permission but cannot create an unregistered normalisation or contradict the profile.

The bundled Notes remain specific to `sos-2026-11`. Their restrictions on editorial work are local choices, not restrictions on the framework or the critical profile.

## 3. Classifying decisions

Transcription, presentation and editorial work describe activities. They do not form a ranking of quality, and a project may contain all three.

| Activity | Question | What controls it? |
|---|---|---|
| **Transcription** | What reading is supported by this document and its established notational conventions? | Source identification, declared conventions, feature commitments and uncertainty policy |
| **Presentation** | How is information displayed or systematically normalised for the chosen output? | Registered normalisations, stated invariants, destination defaults and recovery policy |
| **Editorial** | Which reading, reconstruction, interpretation or supplementation should this edition present, given the evidence? | The profile's editorial aim, admissible evidence, argument and apparatus obligations |

Use the following procedure:

1. Identify the source, passage and affected information. Distinguish a visible mark from its interpretation and from a playback instruction.
2. If a decision selects among witnesses, supplies material, or uses contextual musical judgement to change a reading, treat it as editorial. Follow the profile's permission and record requirements.
3. Otherwise, if a change is a registered normalisation adopted by the profile, check its stated invariants and preservation route. A predictable transformation need not be reversible; retaining the original values or a source link is a separate commitment.
4. Otherwise, transcribe the supported reading. Where the document does not establish one reading, retain the uncertainty. A destination format's need for a single provisional object does not make that interpretation certain.
5. If the proposed action fits no adopted rule or commitment, record the unresolved point and extend or clarify the project definition before making it a routine instruction.

For example, a stem flip may be a permitted display default in a practical edition but a retained distinction in a diplomatic transcription. A curve between equal pitches is not automatically a tie in every source convention. A historically transposing clef requires separate accounts of written pitch, sounding pitch and the original clef; changing one must not silently change the others.

## 4. What a profile specifies

| Field | Function |
|---|---|
| `profile`, `principles_version`, `status` | Identity, the registry version used, and draft/adopted state |
| `role` | `primary` for a main comparison in the paper, `comparison` for other examples, `project` for an adopting project |
| `summary`, `editorial` | Aim, target text or state, evidence, intervention, uncertainty, defaults and recovery policy |
| `literature` | Bibliographic keys, the relationship to each source, and the limits of the adaptation |
| `strengths`, `basis` | The strength of every active rule and the basis for those choices |
| `aim_order`, `precedence` | Ranked aims and explicit resolution of conflicts between adopted rules |
| `scope.encoding` | Named format, version/customisation or dialect, and accepted extensions |
| `commitments` | Feature-specific treatment, representation route, obligation, conditions, fallback and recovery |
| `scope.marks`, `scope.unsupported_sources` | Explicit category overrides and source types outside this particular profile |
| `notes` | A link to local instructions; not automatic discovery of another Notes registry |

A literature-based example is an adaptation by this framework's authors. It is not a certification or endorsement by the scholar, publisher or project cited. A `basis` entry can document our proposed choice as such; it must not imply that a source states more than it does. All bundled profiles are drafts.

### Strengths and relationships

**MUST**, **SHOULD** and **MAY** use the normative vocabulary of [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174). **OFF** is this framework's additional value: a rule is not adopted; a permission set to OFF is unavailable. An obligation set to OFF does not cancel other obligations. SHOULD departures require a recorded reason.

A `requires` relationship needs its target to be adopted. An adopted `exception-of` rule takes precedence within its stated scope. A `tension-with` pair needs an explicit resolution when both rules are adopted. OFF rules do not activate exceptions. `refines` and `see-also` express relationships without themselves granting permission. The build checks these declared relationships and detects precedence cycles.

## 5. Practical fidelity and recovery

Feature commitments distinguish **what is done** from **where the evidence survives**. Treatment is `preserve`, `normalise`, `interpret` or `omit`. Representation is `native`, an accepted `extension`, a `sidecar`, a linked `facsimile`, or `none`. These are project choices, subject to the capability evidence.

| Recovery value | Promise |
|---|---|
| `encoded` | The promised original information is retained in the principal encoding |
| `associated` | It is retained in identified associated project data, with addresses linking it to the encoding |
| `source` | A reader must consult the identified source or facsimile; the original information is not fully captured as structured project data |
| `none` | No recovery promise is made for that scoped omission |

Recovery is relative to the feature and its stated detail. A facsimile preserves visible evidence, but is not a machine-readable reconstruction of every mark, nor access to material detail that the image never captured. A global statement such as “stems follow application defaults” describes a change policy; it does not preserve the original direction of each stem.

A project may declare a class of regular normalisations once. Individual uncertain readings, emendations and departures still need local records where its profile requires them. The main documentary profile retains source errors and meaningful distinctions; the main critical profile preserves the evidence for its choices while allowing a different reading text. Usability does not require placing the entire apparatus on the printed page: the master, commentary and reading view can have different functions.

## 6. Format capability and workflow commitments

The shipped evidence matrix covers KRN, MusicXML, MuseScore native files and MEI. Additional formats can be registered with evidence cells for every feature. A cell's `direct`, `qualified`, `extension`, `workaround` or `unknown` status describes capability, not editorial quality or proof of successful conversion.

A native commitment must be supported by the matrix. A qualified native commitment must state the relevant conditions. An extension must be named and accepted. A feature retained in a sidecar or facsimile remains associated information; it does not become native support. Unknown capability remains unverified.

For registered mark categories, the build uses the explicit feature commitment and the capability evidence to derive a treatment. It distinguishes native transcription, associated retention, unresolved conditions, unverified capability and unsupported or deliberately omitted content. A category override needs a reason and cannot manufacture native capability. The list of mark categories is not an exhaustive inventory of notation: commitments and local scope review must also cover features outside that list.

Conditions are human-readable declarations. The build checks their presence and compatibility with capability labels; it does not prove that a renderer, exporter or particular source satisfies them. Record the exact application versions, settings and exercised features in the project definition, then inspect representative conversions. A format's ability to store an object does not guarantee that a particular application preserves it.

## 7. Evidence and intervention

The source-documentary profile asks what its named source contains. Other scores may help explain a notational convention or motivate an observation, but they do not silently replace that source's reading. A provisional encoding and an unresolved observation must remain distinguishable from a certain transcription.

The critical profile asks which text is best justified for its stated editorial aim. It requires a source census, assessment of authority and dependence, collation within declared scope, reasoned readings and accessible apparatus. “All available evidence” means a documented search and account of what was examined, excluded, inaccessible or still uncertain. It does not imply that an editor has found every possible source.

Related works, contemporary conventions and stylistic patterns can inform an argument. A claim that an unusual passage never occurs elsewhere must identify the comparison corpus, its coverage and versions, the pattern and search or examination method, and limitations or counterexamples. Absence in an incomplete corpus is not proof that a surviving reading is wrong. These safeguards are our operational extension of the broader critical practice documented in [Editorial practice](editorial-practice.md).

The old `correct.error-test` is retained for the limited-correction comparison profiles. It is not the universal definition of a permissible critical emendation. A critical edition can make a reasoned conjecture without a uniquely determined mechanical repair, provided it identifies the conjecture and records its evidence and uncertainty.

## 8. Identity, extension and adoption

Rule IDs are permanent. A material change in a rule's meaning requires a new ID; an obsolete rule is retired with a replacement and date. An older rule may remain active as a distinct alternative used by other profiles. Profile authors must state which alternative they choose. The 2026-12-05 revision adds bounded reporting and positive editorial obligations without silently turning the older direct-transcription rules into different rules.

Use date versions `YYYY-MM` or `YYYY-MM-DD`, with an immutable repository commit for precise citation. This working revision does not itself create a release tag or DOI. Pin the profile file and its revision as well as the Principles version; a descriptive profile ID is not a content hash. Source, encoding, associated records and derivatives also need stable identities and version relationships.

### Names and versions

| Name used in this repository | Means | Version it carries |
|---|---|---|
| **Principles framework** | This document: the model and decision procedure | Draft revision date (2026-12-05) |
| **The Principles** (rules, registry) | The rules in `core/principles.yaml`, cited as `domain.slug` | `principles_version`, for example `2026-12-05` |
| **Format evidence** | The data in `formats/`, cited as `fmt.slug` | `formats_version`, for example `2026-11` |
| **Profile** | One file in `profiles/` | Its ID ends with the month it was created (`sos-2026-11`) and does not change when the file is revised. The file records the `principles_version` it was written for; the repository commit identifies its exact revision. |
| **Notes** | `notes/registry.yaml`, local to `sos-2026-11` | Principles version |

To cite precisely, give the rule or feature with its version, the profile ID and the repository commit.

To adopt the framework, copy a suitable example to a new file under `profiles/`, choose `role: project`, and replace its purpose, evidence, format and feature commitments with your project's decisions. Keep the bundled profiles when using the supplied build and Notes. Additional project profiles do not require new paper examples. A different primary comparison does require positions for its selected primary profiles in the paper fixtures. See [Defining a project](defining-a-project.md) for the concrete procedure.

Extending to another repertoire or format requires honest scope declarations and new evidence or rules where necessary. Do not label an unassessed notation as supported merely because the schema accepts its format name. The framework is designed to express new projects; conformance to an example cannot establish the adequacy of a new editorial method.

## 9. What validation establishes

`python3 tools/build.py` checks schemas, references, adopted dependencies and conflicts, profile commitments against capability labels, and bibliography keys, then regenerates the published views. The machine-readable profile export retains the editorial policy and commitments as well as rule strengths.

These checks establish structural consistency. They do not establish correct musical readings, sufficient source coverage, scholarly agreement, fidelity of a rendered page, or successful round trips. The fixtures include worked editorial situations and proposed conversion tests; a situation written in YAML is not an empirical test result.
