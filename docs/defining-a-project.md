# Defining a project

*How to turn an editorial aim into an explicit, reviewable project definition. Use the [framework](principles-framework.md), the [literature account](editorial-practice.md), and the complete example profiles together.*

## 1. Start with the intended output

State the work or repertoire, source types, intended readers and research or performance purpose. Name the text or state being represented: one physical witness, an authorised version, a critically established text, a sequence of compositional states, or a performance interpretation. A project may publish several outputs; identify which profile governs each and how they relate.

“As close as reasonably possible” means preserving the source distinctions covered by your chosen scope and destination commitments, and giving a reason for a deliberate departure. It does not mean letting an application's defaults silently decide that scope. “Comprehensive” means documenting the scope of the search, collation and apparatus, and accounting for exclusions; it does not mean claiming omniscience.

The two primary profiles are useful starting points:

- Copy `profiles/documentary-2026-11.yaml` for a source-documentary transcription.
- Copy `profiles/critical-2026-11.yaml` for a comprehensive critical edition.

Use a diplomatic, genetic or performing comparison when its distinct purpose is closer. The earlier SoS and OpenScore profiles remain useful comparisons for more extensive normalisation and limited source-error correction. Their titles and literature notes identify the limits of those reconstructions.

## 2. Make the project profile explicit

Add a uniquely named file under `profiles/` and give it a matching unique `profile` ID, `role: project` and `status: draft`. Choose an identifier that your project can pin to a revision. Retain a strength for every active rule; OFF is a deliberate choice, not an omitted field. Document the reasoning in `basis`, resolving conflicts between rules you adopt.

Fill the `editorial` fields before adjusting individual rules. They describe the aim, target text, evidence, interventions, uncertainty, defaults and recovery policy. A critical project might seek a composer's last authorised version, an earlier performable version, or a historically situated text. State that choice rather than assuming “best” uniquely determines it.

The build checks structural completeness. It cannot determine whether prose in `editorial`, individual strengths and feature commitments agree musically; review those together. A project should not promise documentary preservation of all stems while also requiring automatic stem normalisation without a retained original.

## 3. Name sources and evidence

Keep an inventory outside the reusable profile for the actual documents and arguments of this project. The [manifest template](../examples/project-manifest.yaml) provides a starting point; it is a project planning template, not an additional conformance schema or a finished example score.

For each musical witness, record a stable identifier, bibliographic description, relevant pages or regions, access information, and the identity or hash of the consulted digital object where available. Distinguish a document from a scan, a scan from a transcription, and a transcription from a newly established edition. Record uninspected or inaccessible sources, exclusions and reasons, and the date or revision at which the source search is considered complete for the release.

For a critical edition, add an assessment of authority, chronology, dependence and relevance to the target text. Multiple copies of one derivative source do not automatically outweigh an independent witness. Identify the basis for a reading as witness evidence, internal comparison, external contextual evidence, conjecture, or a combination. Keep source attribution distinct from editorial responsibility.

### Evidence from other works

The hypothetical claim “Mozart never does this in another quartet” belongs in an evidence argument. Record:

- The exact feature under comparison, and the proposed reading it is meant to support.
- The works and versions examined, why they are comparable, and known omissions or uncertain attributions.
- The corpus release, source or edition basis, and search method or manual examination procedure.
- Results, relevant exceptions, contrary evidence and the limits of the inference.
- The editor's resulting judgement, alternatives and uncertainty.

If an analysis corpus already normalises the feature in question, it cannot establish that the original witnesses never contain it. If a witness clearly prints an unusual reading, that is still evidence even when style makes it surprising. The documentary output records it; a critical edition may alter it only with a stated argument. These recording requirements are proposed practical safeguards, grounded in the broader use of contextual judgement discussed in the [literature account](editorial-practice.md).

## 4. Bind the format and workflow

Name the exact format version, repertoire schema or customisation, accepted extensions and serialization under `scope.encoding`. The example critical profile uses MEI 5.1 with scholarly capabilities; a restricted schema such as MEI Basic must not be assumed to carry every apparatus feature. The example documentary profile uses MusicXML 4.0; it can be adapted to another destination by reassessing its commitments.

For each relevant feature, choose a treatment and a route. Use native structures where they express the intended information, an accepted extension when it is part of the chosen dialect, and linked associated records or a facsimile when appropriate. An omission must be explicit. Read the matrix's mechanism and caveat, not only its status label.

For example, original printed accidentals and effective sounding pitch are different information. Preserving one does not guarantee preservation of the other. Likewise, encoding a slur's interpreted endpoints does not fully preserve the shape or uncertainty of the source curve.

Record the authoring application, exact version, export and import options, fonts or rendering resources where relevant, and the validation and review steps. Avoid allowing “destination defaults” to change pitches, rhythms, visible source accidentals, source wording or other protected distinctions. A default is acceptable only within the profile's declared scope. The same editorial profile with another toolchain needs another workflow check.

## 5. Separate the master, apparatus and reading view

The critical master should retain sources, readings, interventions, their responsibility and uncertainty in a form that supports review. In MEI, use the relevant structured apparatus and editorial elements when their semantics fit; use `<annot>` for linked explanation and argument. A comment alone is not a structured set of alternative readings. Conversely, a mechanically valid apparatus element does not establish a persuasive editorial argument. The [MEI scholarly-editing guidelines](https://music-encoding.org/guidelines/v5/content/scholarlyediting.html) describe the structures; [the annotation element](https://music-encoding.org/guidelines/v5/elements/annot.html) describes annotations.

A readable score or set of parts can select from that master and present only the necessary signs, footnotes or links. Record the selection policy and generation process. More extensive performance advice can occupy a separately identified layer governed by the performing comparison profile. Derivative MusicXML, PDF or audio files must state which scholarly information they omit and how to reach the master or commentary.

A genetic project additionally distinguishes document order, proposed chronology and inferred compositional states. An optional cleartext view is a projection of that model; it must not erase the evidence or disguise an uncertain sequence as established fact.

## 6. Run the structural checks

From the repository root:

```sh
python3 -m pip install -r requirements.txt
python3 tools/build.py check
python3 tools/build.py
python3 tests/test_checks.py
python3 tests/verify_formats.py
```

The last command needs Node.js. `build/profiles.json` exports the complete profile definitions; the rules table includes the primary comparison and all profile details. The paper selects profiles with `role: primary`. Additional profiles with `role: project` or `comparison` do not need entries in its worked examples. If you change the primary set, update the relevant `positions` in `formats/fixtures.yaml`.

Keep the bundled profiles and Notes when using the supplied build. A profile's `notes` field is a link; the build currently loads only the bundled `notes/registry.yaml`. A project with several generated Notes registries must extend that loading configuration, or publish its additional notes separately.

A new format requires a registered ID and evidence cells across the feature inventory. A new policy or normalisation requires a registry rule and deliberate strengths in all bundled profiles. This makes extensions visible and keeps local notes from silently changing editorial policy.

## 7. Review and release the actual edition

Exercise at least one passage for each significant conditional capability or fallback in your project. Review source correspondence, uncertainty records, interventions, selected reading views and the survival of promised information after export. Record what passed, failed or was not tested, with actual files and tool versions. Repository schema and reader tests do not substitute for these musical checks.

Before declaring your own profile adopted, document responsibility for its choices and review its complete `basis`. Structural coverage of basis entries is not evidence of endorsement by another project. Pin the Principles version, profile revision, source inventory, master, associated records, local notes and derivation environment together. If a source or master changes, review the targets of its annotations and decisions.

Do not overwrite an earlier published definition. Make the changed choices and their effect on existing outputs explicit in the project's changelog.
