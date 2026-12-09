# Editorial and transcription principles: rules and profiles

*Generated from `core/principles.yaml` (version 2026-12-05), the profiles in `profiles/` and the formats data in `formats/`. Do not edit by hand; edit the sources and run `python3 tools/build.py`.*

Profiles shown: **Comprehensive critical edition** (`critical-2026-11`, draft), **Diplomatic documentary transcription** (`diplomatic-2026-11`, draft), **Source-documentary transcription** (`documentary-2026-11`, draft), **Genetic and process edition** (`genetic-2026-11`, draft), **OpenScore-inspired limited-correction comparison (draft)** (`openscore-2026-11`, draft), **Attributed performance layer** (`performing-2026-11`, draft), **Scores of Scores pragmatic transcription (draft)** (`sos-2026-11`, draft). How the framework works is described in [Principles framework](principles-framework.md); what each format can express is in [Format support](format-support.md).

The rules table compares the primary profiles. Each profile below includes its complete choices, editorial policy, literature basis and format commitments; comparison profiles represent distinct purposes, not a ranking of quality. All machine-readable profile fields are exported in `build/profiles.json`.

## Tiers

| Tier | Test |
|---|---|
| **Transcription** | Record a specified source reading under a declared notational convention. Recognising marks can require interpretation; unresolved readings stay explicit. Whether a preferred interpretation may enter the reading text is a profile decision. |
| **Presentation** | Change a representation according to a declared policy without silently changing the asserted reading. State the affected features and whether original distinctions remain encoded, survive in associated records, or require consulting the source. A deterministic change need not be reversible. |
| **Editorial** | Assess, select, emend, reconstruct, or supply a reading using editorial judgement. The profile determines whether this appears in the main text, an apparatus, a separate layer, or an observation. |

## Rules

Strength is set by each profile: **MUST** always; **SHOULD** unless there is a recorded reason; **MAY** at discretion; **OFF** not adopted. For normalisations and corrections, MUST means always applied and OFF means not permitted.

### Stance (`stance`)

Alternative documentary and editorial purposes. Profiles select the aims that apply; these are not a hierarchy of quality.

| Theme | Rule | Statement | documentary-2026-11 | critical-2026-11 | Relations |
|---|---|---|---|---|---|
| Aims | <a id="stance.faithful-reading"></a>`stance.faithful-reading` | **Faithful reading.** Reproduce what the source prints, as exactly as the encoding allows. A transcription reads; it does not edit. | OFF | OFF | tension with `stance.meaning-over-appearance`; formats `fmt.version-profile`, `fmt.exact-appearance` |
| Aims | <a id="stance.meaning-over-appearance"></a>`stance.meaning-over-appearance` | **Meaning over appearance.** Encode musical meaning in a form that converts, plays back and survives tool changes. Where an exact visual copy conflicts with a standard encoding, use the standard encoding, only through the registered normalisations, and report them. | OFF | OFF | requires `normalise.closed-list`, `declare.report-deviations` |
| Aims | <a id="stance.judgement-stays-out"></a>`stance.judgement-stays-out` | **Judgement stays out.** Do not choose between readings, complete or interpret. Do not correct in the transcription unless the correction passes `correct.error-test` and the profile permits `correct.in-place`. A transcription records; other judgement belongs elsewhere. | OFF | OFF | - |
| Boundary | <a id="stance.doubt-means-preserve"></a>`stance.doubt-means-preserve` | **In doubt, preserve.** When it is unclear which tier a decision falls in, treat it as editorial. Keep what the source prints and record the point as an observation. | OFF | OFF | refines `stance.judgement-stays-out`; requires `declare.observations` |
| Aims | <a id="stance.documentary-purpose"></a>`stance.documentary-purpose` | **Source-documentary purpose.** Make the closest reasonably attainable record of the identified source in the named destination format. Retain the source reading, including errors and unresolved distinctions, under explicit feature commitments; do not silently substitute what the source ought to have said. Explain consequential losses and the route by which excluded detail remains inspectable. | MUST | OFF | requires `read.documentary-detail`, `read.unresolved-readings`, `declare.fidelity-contract` |
| Aims | <a id="stance.critical-purpose"></a>`stance.critical-purpose` | **Comprehensive critical purpose.** Establish a coherent and usable edited text from all relevant available evidence within an explicit research scope. Make its documentary basis, competing readings, editorial reasoning, limitations, and unresolved uncertainty inspectable. The intended text or historical state is a declared editorial aim, not an assumed single original. | OFF | MUST | requires `edition.source-assessment`, `edition.establish-text`, `edition.evidence-argument`, `edition.apparatus`, `edition.reading-view`, `declare.fidelity-contract` |
| Aims | <a id="stance.genetic-purpose"></a>`stance.genetic-purpose` | **Genetic purpose.** Explain the development of the musical text through document states and revision acts. Keep the evidence for their identification and ordering; do not reduce a compositional process to a single final reading. | OFF | OFF | requires `edition.source-assessment`, `edition.evidence-argument`, `edition.genetic-states`, `declare.decision-record`, `declare.fidelity-contract` |
| Aims | <a id="stance.performance-purpose"></a>`stance.performance-purpose` | **Performance guidance purpose.** Provide a practically usable realization or performing layer based on a named source or critical text. Distinguish supplied fingerings, bowings, dynamics, ornament realizations, translations, or other advice from documentary evidence and the underlying edited text. | OFF | OFF | requires `edition.performance-layer`, `declare.decision-record`, `declare.fidelity-contract` |
| Aims | <a id="stance.portable-meaning"></a>`stance.portable-meaning` | **Declared musical meaning and portability.** Encode musical objects and their declared interpretation in standard structures where possible. Choose readable and interoperable presentation within the profile commitments, document exporter and renderer limitations, and verify the required outputs. Standard encoding alone is not evidence of lossless conversion or identical rendering. | SHOULD | MUST | requires `normalise.profile-policy`, `declare.fidelity-contract` |

### Reading the source (`read`)

What is read from the source and transcribed.

| Theme | Rule | Statement | documentary-2026-11 | critical-2026-11 | Relations |
|---|---|---|---|---|---|
| Fidelity | <a id="read.preserve-distinctions"></a>`read.preserve-distinctions` | **Preserve the distinctions the source makes.** Where the source uses different notations for what might seem the same, keep the difference (for example common time, cut time and 4/4; ties and slurs; acciaccatura and appoggiatura; key signatures as given). | MUST | OFF | formats `fmt.phrase-slur-tie`, `fmt.time-signature-symbol`, `fmt.grace-timing` |
| Fidelity | <a id="read.consistency-by-equivalence"></a>`read.consistency-by-equivalence` | **Consistency means equivalence only.** Encode notations that mean the same thing the same way. Preserve any divergence that might be musical (a different articulation in one part, a different pitch in a repeated passage); do not harmonise it. | MUST | OFF | refines `stance.judgement-stays-out` |
| Fidelity | <a id="read.preserve-errors"></a>`read.preserve-errors` | **Source errors are preserved.** Transcribe a source error as printed and record it as an observation. Never fix it silently in the transcription. | MUST | OFF | refines `stance.judgement-stays-out`; requires `declare.observations`; see also `declare.report-deviations`, `correct.error-test`; formats `fmt.irregular-measures`, `fmt.annotations` |
| Fidelity | <a id="read.record-source-marks"></a>`read.record-source-marks` | **Record the source's own editorial marks.** Brackets and similar marks printed in the source signal an intervention by that edition. Keep the printed mark in the encoding where the format expresses it, and record each such mark in the report. Where the format cannot express the mark, record it in the report only. | MUST | MUST | see also `declare.report-deviations`; formats `fmt.editorial-accidentals` |
| Scope of marks | <a id="read.transcribe-all-marks"></a>`read.transcribe-all-marks` | **Transcribe every printed mark.** Transcribe pitches, rhythms and every printed mark, within what the encoding can express. A category of mark that is classed as editorial or unsupported (see mark_categories; a profile may reclassify a category) is left out systematically and stated once in each report. | OFF | OFF | requires `declare.report-deviations`; formats `fmt.fingering` |
| Terms and text | <a id="read.source-language"></a>`read.source-language` | **Keep the source language.** Keep musical terms and other text in the source language. Translations are additions. | MUST | OFF | tension with `read.standard-instructions`; see also `declare.mark-additions`, `normalise.terms` |
| Terms and text | <a id="read.standard-instructions"></a>`read.standard-instructions` | **Standard encodings for instructions.** Transcribe printed techniques, strings, mutes and harmonics using the standard encoding where one exists, even where that changes the printed wording. | OFF | OFF | - |
| Notation | <a id="read.composer-led-grouping"></a>`read.composer-led-grouping` | **Preserve composer-led grouping.** Preserve beaming, rest and similar grouping that carries musical meaning (the composer's own choice for a passage). Grouping that is only the source edition's habit is a presentation matter. If the two cannot be told apart, keep the grouping as printed and record an observation. | OFF | OFF | exception of `normalise.beam-grouping`, `normalise.rest-grouping` |
| Notation | <a id="read.ornaments-as-printed"></a>`read.ornaments-as-printed` | **Ornaments as printed.** Copy ornaments as printed, including the difference between acciaccatura and appoggiatura and the position before or after the main note. Where the tool cannot represent a detail, use the nearest available form in this order - type of ornament, then number of beams or strokes, then other indications. | OFF | OFF | formats `fmt.grace-timing`, `fmt.ornament-realization` |
| Notation | <a id="read.ambiguous-marks"></a>`read.ambiguous-marks` | **Ambiguous marks.** Where a printed mark could be read in more than one way (what it is, or which notes it attaches to), encode the reading that the source's own convention fixes - a curve joining adjacent notes of the same pitch is a tie, any other curve is a slur - attached to the notes at the horizontal positions nearest the printed endpoints. Where the convention does not fix a reading, encode that nearest-endpoint reading and record an observation that names the alternatives. A mark that cannot be read as any notated object is recorded as an observation and not encoded. | OFF | OFF | refines `stance.doubt-means-preserve`; see also `read.preserve-distinctions`, `declare.observations`; formats `fmt.phrase-slur-tie`, `fmt.spanner-geometry` |
| Fidelity | <a id="read.documentary-detail"></a>`read.documentary-detail` | **Declare and retain documentary detail.** Identify the source distinctions relevant to the declared documentary scope and retain them using the profile commitments. Distinguish a mark actually present from an inferred musical value. Preserve substantive pitch, duration, voice, text, articulation, and source-editorial distinctions; record unsupported or deliberately normalised detail through its declared route. A feature missing from the current registry is not permission to discard it. | MUST | OFF | requires `declare.fidelity-contract`; formats `fmt.visual-accidental`, `fmt.beam-geometry`, `fmt.stem-direction`, `fmt.fingering`, `fmt.lyrics-underlay`, `fmt.voice-dynamics` |
| Notation | <a id="read.unresolved-readings"></a>`read.unresolved-readings` | **Preserve uncertainty rather than manufacture certainty.** Record uncertain identification, attachment, pitch, duration, or legibility with the plausible alternatives and the source location. Do not turn a nearest-endpoint or same-pitch heuristic into an established fact. If a display or playback requires one provisional realization, label it as such and retain the unresolved evidence and alternatives separately. | MUST | MUST | requires `declare.decision-record`; formats `fmt.certainty`, `fmt.gaps-damage`, `fmt.phrase-slur-tie`, `fmt.annotations` |

### Encoding (`encode`)

How what is read is encoded.

| Theme | Rule | Statement | documentary-2026-11 | critical-2026-11 | Relations |
|---|---|---|---|---|---|
| Musical objects | <a id="encode.real-objects"></a>`encode.real-objects` | **Real objects, not drawings or text.** Encode ties, slurs, hairpins, spanning lines, tuplets, tremolo and grace notes as the musical objects they are, so that playback and export work. Do not draw them or type them as text. | MUST | MUST | formats `fmt.phrase-slur-tie`, `fmt.spanner-geometry` |
| Defaults | <a id="encode.defaults-not-overrides"></a>`encode.defaults-not-overrides` | **Defaults, not manual overrides.** Use the tool's defaults for placement, stem direction, accidentals and similar. Avoid manual position offsets and flips. | OFF | OFF | refines `stance.meaning-over-appearance`; formats `fmt.stem-direction`, `fmt.visual-accidental` |
| Source layout | <a id="encode.layout-as-data"></a>`encode.layout-as-data` | **Source layout is removable data.** Record the source's system and page breaks where possible, never split a bar across them, and keep them separable from the musical content so that they can be removed in one step. Where a source has no usable layout, omit them and say so. | OFF | OFF | see also `normalise.page-geometry`; formats `fmt.page-breaks` |
| Defaults | <a id="encode.bounded-defaults"></a>`encode.bounded-defaults` | **Bound destination defaults by the profile.** Name the destination format, version, customization, applications, and settings actually used. Accept defaults only for features the profile allows to vary. Override or record defaults that erase a required source distinction, and check representative export and display results. Changing an application setting does not itself change the editorial policy. | MUST | MUST | requires `normalise.profile-policy`, `declare.fidelity-contract`; formats `fmt.version-profile`, `fmt.stem-direction`, `fmt.visual-accidental`, `fmt.page-breaks`, `fmt.roundtrip` |

### Normalisation (`normalise`)

The closed menu of permitted presentation choices (the presentation tier).

| Theme | Rule | Statement | documentary-2026-11 | critical-2026-11 | Relations |
|---|---|---|---|---|---|
| The closed list | <a id="normalise.closed-list"></a>`normalise.closed-list` | **Normalisations are a closed list.** Presentation normalisations are limited to those registered in this domain. A profile chooses which are permitted or required; local notes may not add to them. Each applied normalisation is stated once per transcription in the report. | OFF | OFF | refines `stance.meaning-over-appearance`; requires `declare.report-deviations` |
| Grouping and rhythm | <a id="normalise.beam-grouping"></a>`normalise.beam-grouping` | **Beam grouping.** Beam grouping follows the time-signature default, except where grouping is composer-led. | OFF | OFF | formats `fmt.beam-geometry` |
| Grouping and rhythm | <a id="normalise.rest-grouping"></a>`normalise.rest-grouping` | **Rest grouping.** Rest grouping follows the time-signature default, except where grouping is composer-led. | OFF | OFF | - |
| Grouping and rhythm | <a id="normalise.tuplet-brackets"></a>`normalise.tuplet-brackets` | **Tuplet brackets.** Tuplet brackets use a single standard form. Repeated tuplet numbers in a long group may be hidden but are kept in the data. | OFF | OFF | formats `fmt.nested-tuplets` |
| Grouping and rhythm | <a id="normalise.tremolo"></a>`normalise.tremolo` | **Tremolo.** A measured tremolo may use any semantically equivalent notation. | OFF | OFF | - |
| Signs and placement | <a id="normalise.stem-placement"></a>`normalise.stem-placement` | **Stem and placement.** Stem direction and similar placement is automatic. | OFF | OFF | formats `fmt.stem-direction` |
| Signs and placement | <a id="normalise.accidental-conventions"></a>`normalise.accidental-conventions` | **Accidental conventions.** Courtesy accidentals and cancelling naturals follow the default. | OFF | OFF | formats `fmt.visual-accidental` |
| Signs and placement | <a id="normalise.clef"></a>`normalise.clef` | **Clefs.** An unusual or obsolete clef may be replaced by its nearest modern equivalent; an octave-ambiguous clef is notated at sounding pitch; a brief clef change may be adapted for readability. Written pitch is unaffected. | OFF | OFF | formats `fmt.written-sounding` |
| Words and terms | <a id="normalise.terms"></a>`normalise.terms` | **Standard terms and abbreviations.** Standard abbreviations and equivalent terms are normalised (for example one standard form for decrescendo and diminuendo); anything ambiguous is spelled out. | OFF | OFF | - |
| Words and terms | <a id="normalise.spread-words"></a>`normalise.spread-words` | **Words spread over several bars.** A word spread over several bars or systems (for example cre - - scen - - do) is one spanning object with a start text and a continuation text. | OFF | OFF | - |
| Page | <a id="normalise.page-geometry"></a>`normalise.page-geometry` | **Page geometry and typography.** Page geometry and typography follow defaults. The source's system and page breaks are kept as data. | SHOULD | MUST | see also `encode.layout-as-data`; formats `fmt.page-breaks` |
| The closed list | <a id="normalise.profile-policy"></a>`normalise.profile-policy` | **Profile-bounded normalisation.** Register any normalisation that a project uses and state its feature scope, transformation, recording policy, and recovery limit. Choose from the registered normalisation rules or extend the registry with a new identified rule; local implementation notes may not introduce an unregistered change. A uniform policy may be declared once, but if the profile promises the original values remain recoverable, retain those values or an adequate reversible mapping. Otherwise say that the source must be consulted. | MUST | MUST | requires `declare.fidelity-contract` |
| Signs and placement | <a id="normalise.clef-equivalence"></a>`normalise.clef-equivalence` | **Declared clef and transposition substitution.** Replace a clef or written-pitch convention only where its meaning is established and the profile permits the substitution. Preserve the intended sounding pitch, distinguish original written pitch from the transformed notation, and retain the original clef and values through the declared recovery route. Do not resolve an ambiguous octave or transposition by silently moving the notes; record the alternatives under read.unresolved-readings. | OFF | MAY | requires `normalise.profile-policy`, `read.unresolved-readings`, `declare.decision-record`; formats `fmt.written-sounding`, `fmt.annotations` |

### Declaration (`declare`)

What must be marked, reported and recorded.

| Theme | Rule | Statement | documentary-2026-11 | critical-2026-11 | Relations |
|---|---|---|---|---|---|
| Additions | <a id="declare.mark-additions"></a>`declare.mark-additions` | **Additions are rare and marked.** Add only what is needed to express the source's own notational conventions in the encoding (for example accidentals that the source's convention leaves implicit). Mark every addition visibly. Translations of non-standard terms are additions. Anything that needs judgement is editorial, not an addition. | OFF | OFF | refines `stance.judgement-stays-out`; formats `fmt.editorial-accidentals` |
| Reporting | <a id="declare.report-deviations"></a>`declare.report-deviations` | **Report every unmarked deviation.** Report every deviation that is not visibly marked. Differences caused by registered normalisations are stated once per transcription; specific interventions are listed one by one. The report, with the transcription, is enough to recover what the source prints. | OFF | OFF | - |
| Observations | <a id="declare.observations"></a>`declare.observations` | **Observations.** Record in the report, as an observation, every point that may be a source error, a divergence between parts or repeated passages, a mark with more than one reading, or a decision whose tier was unclear. An observation gives the location, what the source prints, and why it was recorded. It does not change the transcription. | MUST | OFF | see also `declare.report-deviations`; formats `fmt.annotations` |
| Provenance | <a id="declare.record-provenance"></a>`declare.record-provenance` | **Record provenance.** Record the source edition and file, the pages where the transcription appears, who transcribed and reviewed it, when, which tools were used, and the versions of the Principles, profile and notes applied. | MUST | MUST | formats `fmt.metadata`, `fmt.source-description` |
| Reporting | <a id="declare.fidelity-contract"></a>`declare.fidelity-contract` | **State practical fidelity commitments.** State the project's object, source or evidence boundary, intended outputs, named encoding, permitted interventions and defaults, and feature commitments. For each consequential limitation say what survives in the encoding, what survives in an associated record, what requires consulting the identified source, and what is not retained. Pin the source and deliverable versions, distinguish intended guarantees from tested behavior, and amend the profile before accepting an incompatible loss. | MUST | MUST | formats `fmt.version-profile`, `fmt.source-description`, `fmt.facsimile-zones`, `fmt.preservation-strategy` |
| Reporting | <a id="declare.decision-record"></a>`declare.decision-record` | **Trace decisions and their evidence.** Give each material editorial decision or unresolved reading a stable location and record the source reading or evidence, proposed or adopted reading, decision type, rationale, responsible person, and uncertainty. Identify observations, source readings, interpretations, corrections, conjectures, normalisations, and practical additions separately. Link the record to versioned musical objects or an explicit source location; routine policy-governed changes may refer to the declared policy when its promised recovery remains possible. | MUST | MUST | formats `fmt.persistent-addresses`, `fmt.annotations`, `fmt.responsibility`, `fmt.certainty` |

### Correction (`correct`)

A limited source-internal clear-error policy retained for comparison. Broader critical judgement is governed by the edition domain.

| Theme | Rule | Statement | documentary-2026-11 | critical-2026-11 | Relations |
|---|---|---|---|---|---|
| The clear-error test | <a id="correct.error-test"></a>`correct.error-test` | **The clear-error test.** A source error is clear only if both conditions hold. (1) The printed reading is impossible under the source's own notation, for example a bar whose durations do not add up to the time signature and that is not marked as incomplete, a tie joining different pitches, or a slur that begins and never ends. (2) Exactly one minimal change makes the reading possible, and that change is found from the source alone, its own parallel passages included. An error that fails either condition is not clear and is kept as printed. | OFF | OFF | refines `stance.judgement-stays-out` |
| Placement and record | <a id="correct.in-place"></a>`correct.in-place` | **Correct in the transcription.** Correct a clear error (`correct.error-test`) directly in the transcription. | OFF | OFF | exception of `stance.judgement-stays-out`; requires `correct.error-test`, `correct.record`; tension with `read.preserve-errors` |
| Placement and record | <a id="correct.layer"></a>`correct.layer` | **Corrections in a separate layer.** A correction that is not made in the transcription is recorded in a layer separate from it, pinned to a transcription version, so that the printed reading and the corrected reading can each be recovered. | OFF | OFF | requires `correct.error-test`, `correct.record`; formats `fmt.editorial-status`, `fmt.annotations`, `fmt.persistent-addresses` |
| Placement and record | <a id="correct.record"></a>`correct.record` | **Record every correction.** Record each correction with its location, the printed reading, the corrected reading, and the evidence that both conditions of `correct.error-test` were met, whether the correction is made in the transcription or in a layer. | OFF | OFF | see also `declare.report-deviations`; formats `fmt.editorial-status`, `fmt.annotations` |

### Scholarly and practical editing (`edition`)

Positive obligations for evidence assessment, critical text, apparatus, genetic states, and a separately identified performance layer.

| Theme | Rule | Statement | documentary-2026-11 | critical-2026-11 | Relations |
|---|---|---|---|---|---|
| Evidence and argument | <a id="edition.source-assessment"></a>`edition.source-assessment` | **Identify and assess the evidence.** Survey and identify all relevant available witnesses within the declared scope; record consulted, known but inaccessible, excluded, and subsequently discovered evidence. Assess date, provenance, authority, relationships, and possible dependence rather than automatically privileging an autograph or counting dependent witnesses as independent votes. Distinguish witnesses to the edited text from parallel works, notational practice, theoretical writings, and performance evidence used as context. | OFF | MUST | requires `declare.decision-record`, `declare.fidelity-contract`; formats `fmt.source-description`, `fmt.metadata`, `fmt.facsimile-zones` |
| Text and apparatus | <a id="edition.establish-text"></a>`edition.establish-text` | **Establish the edited text explicitly.** Declare which work, version, historical state, or other textual aim the edition seeks to present. Evaluate readings and explain material choices, emendations, supplied material, and conjectures; do not require every decision to meet the narrower source-internal clear-error test. Preserve the attested readings in the apparatus or linked documentary records, and distinguish an editor's preferred reading from what any witness actually transmits. | OFF | MUST | requires `edition.source-assessment`, `edition.evidence-argument`, `edition.apparatus`, `declare.decision-record`; formats `fmt.critical-apparatus`, `fmt.editorial-status`, `fmt.gaps-damage` |
| Evidence and argument | <a id="edition.evidence-argument"></a>`edition.evidence-argument` | **Make contextual and negative evidence inspectable.** Weigh documentary evidence together with relevant notational, stylistic, historical, and performance knowledge. When invoking parallel passages or other works, identify them and explain their relevance, differences, and dependence. For corpus claims, record the corpus and version, scope and exclusions, search or comparison method, exceptions, and limitations. An absence in the examined corpus is bounded evidence, not proof of impossibility; a stylistic argument does not turn a conjecture into an attested reading. State conflicting evidence and unresolved uncertainty. | OFF | MUST | requires `declare.decision-record`; formats `fmt.annotations`, `fmt.corpus-analysis`, `fmt.certainty` |
| Text and apparatus | <a id="edition.apparatus"></a>`edition.apparatus` | **Preserve readings in an intelligible apparatus.** Provide a declared collation and reporting policy and preserve material variants, rejected readings, source attributions, and editorial interventions in an addressable apparatus. Use structured readings and editorial states when the format supports them; use annotations for reasoning and discussion, without replacing distinct readings by undifferentiated prose when structure is required. If no reading is preferred, preserve alternatives without inventing a lemma. Explain systematic exclusions and gaps in collation. | OFF | MUST | requires `declare.decision-record`; formats `fmt.critical-apparatus`, `fmt.editorial-status`, `fmt.responsibility`, `fmt.annotations` |
| Text and apparatus | <a id="edition.reading-view"></a>`edition.reading-view` | **Provide a usable reading view.** Publish a readable score or equivalent access view with an explicit selection policy for alternatives, supplied material, and editorial signs, and provide a route from each material decision to its evidence and discussion. Keep the complete scholarly record with the reading view. Verify that the actual renderer and export workflow preserve the required distinctions; do not imply that supporting MEI or another format automatically renders its apparatus. | OFF | MUST | requires `edition.apparatus`, `declare.fidelity-contract`; formats `fmt.edition-selection`, `fmt.linked-parts`, `fmt.validation` |
| Revision history | <a id="edition.genetic-states"></a>`edition.genetic-states` | **Distinguish document states and revision acts.** Encode or link the evidence for additions, deletions, substitutions, hands, layers, and text states within the declared genetic scope. Distinguish the observed physical marks from an inferred sequence of composition and state uncertain ordering explicitly. Provide documentary and, where useful, cleartext views of identified states without presenting a normalized view as the complete documentary record. | OFF | OFF | requires `edition.source-assessment`, `edition.evidence-argument`, `declare.decision-record`; formats `fmt.genetic-editing`, `fmt.diplomatic-normalized`, `fmt.facsimile-zones`, `fmt.certainty` |
| Performing guidance | <a id="edition.performance-layer"></a>`edition.performance-layer` | **Keep performing guidance attributable and separable.** Identify the source or edited text underlying a performing version, and attribute each class of supplied guidance to its editor or performer. Distinguish source signs from added fingerings, bowings, dynamics, realizations, translations, or adaptations; retain access to the underlying text and provide an unmarked view or an explicit reversible link where separation is promised. Explain the historical or practical basis of the advice and avoid presenting one realization as the only possible performance. | OFF | OFF | requires `declare.decision-record`, `declare.fidelity-contract`; formats `fmt.fingering`, `fmt.ornament-realization`, `fmt.diplomatic-normalized`, `fmt.annotations` |

## Profile `critical-2026-11`

Comprehensive critical edition. Role: **primary**. Status: **draft**.

Draft: 17 of 55 strengths have individual basis notes. The remaining choices are authored proposals interpreted through the policy and literature account below. A literature citation does not establish adoption or endorsement by the cited project.

A documented, detailed and usable critical edition in MEI 5.1, evaluating all relevant evidence and exposing its reasoning and alternatives.

**Editorial policy:**

| Dimension | Commitment |
|---|---|
| Purpose | Establish the best-supported usable text for an explicitly stated work, version or historical state, while retaining a comprehensive scholarly record of its evidence and decisions. This can support an Urtext aim but does not assume that every project seeks a single final authorial text. |
| Evidence | Survey all relevant available witnesses within the declared scope and record inaccessible or excluded evidence. Evaluate dependence, authority and chronology. Consider relevant parallel passages, other works, contemporary practice and research as contextual evidence, with explicit reasoning and limits. |
| Interventions | Select readings, emend errors, supply missing material or propose conjectures where the argument supports them. Record attestation, editorial responsibility, alternatives and uncertainty. Broader critical decisions are not restricted to correct.error-test. |
| Uncertainty | Retain unresolved alternatives and qualify preferred readings. If practical output selects a provisional reading, label it and link to the apparatus. Stylistic plausibility and absence of corpus parallels are defeasible arguments, not proof or documentary attestation. |
| Text or views | Declare whether the edition presents a work, one authorized version, a particular historical state, or another editorial object. Source witnesses remain distinct from the edited reading text. Material variants and editorial decisions remain accessible even when the main score has a single readable line. |
| Defaults | Use declared readable engraving conventions, justified clef substitutions and routine layout defaults. Preserve or record source distinctions that bear on interpretation. Performance advice can be published in a separately profiled performing view; this critical profile does not itself adopt edition.performance-layer. Usability does not authorize unmarked additions. |
| Recovery | The scholarly master preserves relevant attested and edited readings with source and responsibility links. Normalised purely visual details may require the source facsimile. A readable score is a selected view of the master and must retain links to its apparatus; neither the rendered score nor annot prose alone is the complete record. |

**Literature and attribution:**

These references link to the [account of editorial practice](editorial-practice.md); the complete entries are in [the bibliography](../references.bib).

- [grier1996Editing](editorial-practice.md#ref-grier1996Editing) (adaptation): Critical editing uses historical, stylistic and musical judgement as well as source criticism.
- [nmaEditorialPrinciples](editorial-practice.md#ref-nmaEditorialPrinciples) (adaptation): Adapt explicit source assessment, textual policy and critical reporting; do not claim to reproduce all NMA house rules.
- [henleUrtext](editorial-practice.md#ref-henleUrtext) (adaptation): Urtext is a critical textual aim with source evaluation and transparent editorial decisions, not a synonym for copying an autograph.
- [baerenreiterUrtext](editorial-practice.md#ref-baerenreiterUrtext) (adaptation): Keep critical commentary and practical readability together without identifying performance advice with the musical source.
- [mei5Scholarly](editorial-practice.md#ref-mei5Scholarly) (documentation): Structured source readings, editorial states and apparatus mechanisms.
- [mei5Annot](editorial-practice.md#ref-mei5Annot) (documentation): Use annot for rationale and discussion alongside structural readings.
- [mei5Metadata](editorial-practice.md#ref-mei5Metadata) (documentation): Declare project, correction, normalisation and interpretation policy and responsible contributors.

**Feature commitments:**

These rows declare what this profile requires. The format status is evidence about representability; conditions and fallback text still require review and testing in the chosen application. Recovery is from the encoding (`encoded`), associated records (`associated`), the linked source (`source`), or is not promised (`none`). A source link permits consultation; it is not reconstruction from encoded data.

| Feature | Requirement and treatment | Route / format status | Recovery | Policy, conditions and fallback |
|---|---|---|---|---|
| `fmt.version-profile` | MUST preserve | native / qualified | encoded | Bind the scholarly master to MEI 5.1 with the required modules; record the exact schema/ODD and applications. **Conditions:** Use the pinned MEI 5.1 All schema or an equivalent documented customization containing every adopted module; validate against that exact schema. |
| `fmt.metadata` | MUST preserve | native / direct | encoded | Record editorial aim, project scope, witnesses, encoding decisions, agents and revision history in the MEI header. |
| `fmt.source-description` | MUST preserve | native / direct | encoded | Describe and identify consulted witnesses and known unavailable evidence; distinguish work witnesses from contextual sources. |
| `fmt.critical-apparatus` | MUST preserve | native / direct | encoded | Use app/lem/rdg or an equivalent declared MEI apparatus pattern for distinct readings and source attribution. A preferred lemma is optional when no choice is justified. |
| `fmt.editorial-status` | MUST interpret | native / direct | encoded | Distinguish sic/corr, orig/reg and other supported editorial states where appropriate; source readings and editorial changes remain separate. |
| `fmt.gaps-damage` | MUST interpret | native / direct | encoded | Distinguish gap, unclear and supplied content as appropriate, including conjectural or estimated extent; preserve the basis for the distinction. |
| `fmt.responsibility` | MUST preserve | native / direct | encoded | Identify the source or responsible editor for readings, interventions and annotations through stable references. |
| `fmt.certainty` | MUST preserve | native / direct | encoded | Encode or annotate qualified readings and uncertainty; explain the evidence and alternatives instead of assigning unsupported numerical confidence. |
| `fmt.annotations` | MUST interpret | native / direct | encoded | Use annot for the argument, rejected alternatives, contextual parallels and links to external analysis. Do not replace structured musical variants by prose alone. |
| `fmt.persistent-addresses` | MUST preserve | native / direct | encoded | Use persistent xml:id values and versioned links between readings, source locations, commentary and derived views. |
| `fmt.facsimile-zones` | MUST preserve | native / direct | encoded | Link important contested or difficult passages to source surfaces/zones or other precise source-image locations. |
| `fmt.visual-accidental` | MUST interpret | native / direct | encoded | Distinguish the edited pitch and display policy from the accidentals attested in witnesses; retain material source differences through readings and editorial status. |
| `fmt.written-sounding` | MUST interpret | native / direct | encoded | State written and sounding pitch conventions; preserve the evidence for any clef or transposition substitution. |
| `fmt.editorial-accidentals` | MUST interpret | native / direct | encoded | Distinguish brackets, parentheses or other editorial signs transmitted by a source from signs introduced by this edition. Record source and current editorial responsibility separately; typography alone is not attribution. |
| `fmt.lyrics-underlay` | MUST interpret | native / direct | encoded | Establish wording, language, syllabification and underlay with source attribution and material alternatives. Retain original source forms where the edited reading differs; a translation is a separately identified addition. |
| `fmt.beam-geometry` | MUST interpret | native / direct | encoded | Retain grouping from the reading adopted for the edited text and preserve materially different source groupings in the apparatus or documentary record. A change requires an explicit editorial reason; automatic regrouping by house style is not licensed because normalise.beam-grouping is OFF. |
| `fmt.stem-direction` | MUST interpret | native / direct | encoded | Retain source directions relevant to the adopted reading, especially voice distinctions. Explain any editorial alteration. Ordinary spacing can vary, but normalise.stem-placement is OFF and does not authorize wholesale automatic replacement. |
| `fmt.ornament-realization` | MUST interpret | native / qualified | encoded | Establish and retain the written ornament sign or grace notation with relevant source alternatives. Playback is a separately identified interpretation rather than a substitute for the sign. Supplied execution advice belongs to a separately profiled performing view. **Conditions:** Use the declared MEI ornament/grace representation and check the actual renderer. A written ornament and a realized sequence of performed notes are distinct objects; renderer support for one does not establish the other. |
| `fmt.fingering` | MUST interpret | native / direct | encoded | Preserve source fingering and its attribution in the scholarly record. Explain inclusion, rejection or alteration in the edited score. New performance advice belongs to a separately profiled performing view linked to the critical text; it is not authorized merely by this native fingering capability. |
| `fmt.voice-dynamics` | MUST interpret | native / direct | encoded | Retain the dynamic sign and voice/staff attachment of the adopted reading, with materially different witness readings and uncertain attachments accessible in the apparatus. |
| `fmt.nested-tuplets` | MUST interpret | native / direct | encoded | Retain ratios, grouping, and materially significant displayed signs of adopted and variant readings. Do not change a musical duration to satisfy an engraver constraint. |
| `fmt.time-signature-symbol` | MUST interpret | native / direct | encoded | Establish the displayed signature without silently conflating common/cut-time and numeric forms; preserve interpretively relevant source distinctions. |
| `fmt.edition-selection` | MUST interpret | native / qualified | encoded | Define how a reading score is selected from alternatives and editorial states; keep a stable link to the complete master. **Conditions:** Supply and verify a selection/rendering workflow that understands the adopted apparatus and editorial elements; a generic MEI renderer is insufficient evidence. **Fallback:** Publish a checked reading score alongside the unflattened master and decision concordance if the viewer does not expose the apparatus. |
| `fmt.page-breaks` | MUST normalise | native / qualified | encoded | Permit a new reading layout while retaining useful source page/system references separately in the scholarly master. **Conditions:** Keep source breaks or facsimile links distinct from reading-view layout and check both in the actual workflow. |
| `fmt.exact-appearance` | MUST preserve | facsimile / qualified | source | Consult linked source images for documentary visual detail outside the edited-text commitments; no pixel-identical engraved edition is promised. |
| `fmt.corpus-analysis` | MUST interpret | sidecar / qualified | associated | Keep the comparison corpus/version, work list, exclusions, method or query, findings, exceptions and limits for arguments from other scores; link this record from the editorial annotation. |
| `fmt.validation` | MUST preserve | sidecar / qualified | associated | Retain schema, editorial review and representative rendering/export reports. Record unresolved failures and the scope of actual tests. |

**Complete rule choices:**

| Strength | Rules |
|---|---|
| MUST | `read.record-source-marks`, `encode.real-objects`, `normalise.page-geometry`, `declare.record-provenance`, `stance.critical-purpose`, `stance.portable-meaning`, `read.unresolved-readings`, `encode.bounded-defaults`, `normalise.profile-policy`, `declare.fidelity-contract`, `declare.decision-record`, `edition.source-assessment`, `edition.establish-text`, `edition.evidence-argument`, `edition.apparatus`, `edition.reading-view` |
| SHOULD | None |
| MAY | `normalise.clef-equivalence` |
| OFF | `stance.faithful-reading`, `stance.meaning-over-appearance`, `stance.judgement-stays-out`, `stance.doubt-means-preserve`, `read.preserve-distinctions`, `read.consistency-by-equivalence`, `read.preserve-errors`, `read.transcribe-all-marks`, `read.source-language`, `read.standard-instructions`, `read.composer-led-grouping`, `read.ornaments-as-printed`, `read.ambiguous-marks`, `encode.defaults-not-overrides`, `encode.layout-as-data`, `normalise.closed-list`, `normalise.beam-grouping`, `normalise.rest-grouping`, `normalise.tuplet-brackets`, `normalise.tremolo`, `normalise.stem-placement`, `normalise.accidental-conventions`, `normalise.clef`, `normalise.terms`, `normalise.spread-words`, `declare.mark-additions`, `declare.report-deviations`, `declare.observations`, `correct.error-test`, `correct.in-place`, `correct.layer`, `correct.record`, `stance.documentary-purpose`, `stance.genetic-purpose`, `stance.performance-purpose`, `read.documentary-detail`, `edition.genetic-states`, `edition.performance-layer` |

**Ranked aims** (highest first):

1. `stance.critical-purpose`
2. `stance.portable-meaning`

**Resolution of tensions:**

| Wins | Over | Scope | Reason |
|---|---|---|---|
| `stance.faithful-reading` | `stance.meaning-over-appearance` | The older unbounded meaning-over-appearance rule is not adopted by this profile. | Use the explicitly scoped purpose and feature commitments instead; an inactive rule does not authorise a change. |
| `read.source-language` | `read.standard-instructions` | Where original wording and a playback-oriented replacement differ. | Retain source wording or its documentary record; encoded playback instructions can be separate. |
| `read.preserve-errors` | `correct.in-place` | The source-internal correction regime is not permission to make other editorial changes. | Documentary profiles retain errors; critical and practical profiles use their explicitly adopted editorial obligations. |

**Format of the version of record:** `mei`. MEI 5.1, MEI All customization with the required critical-apparatus, editorial, analysis and facsimile modules; project pins the distributed schema or an equivalent documented ODD. MEI Basic alone is not this binding.

Extensions accepted: none.

**Categories of source mark.** The treatment combines format evidence with explicit profile commitments. Qualified or unknown capability needs review; an associated record or facsimile is distinguished from native encoding. The editorial policy and adopted rules determine whether the material is retained, normalised or omitted.

| Category | Treatment | Derived from |
|---|---|---|
| Fingering (`fingering`) | **Transcribed** | fmt.fingering in mei: direct. fing and fingGrp. Preserve source fingering and its attribution in the scholarly record. Explain inclusion, rejection or alteration in the edited score. New performance advice belongs to a separately profiled performing view linked to the critical text; it is not authorized merely by this native fingering capability. |

## Profile `diplomatic-2026-11`

Diplomatic documentary transcription. Role: **comparison**. Status: **draft**.

Draft: 18 of 55 strengths have individual basis notes. The remaining choices are authored proposals interpreted through the policy and literature account below. A literature citation does not establish adoption or endorsement by the cited project.

A proposed maximal-detail documentary comparison: retain specified graphical and documentary distinctions with close facsimile correspondence, without treating interpretation as avoidable.

**Editorial policy:**

| Dimension | Commitment |
|---|---|
| Purpose | Document one source at the finest declared practical level, including the position and character of signs that a normalised musical text would omit. This is a scoped diplomatic undertaking, not an unlimited promise to capture everything about an object. |
| Evidence | Use the identified document and its physical/image evidence. Record interpretation involved in reading it. Other evidence may explain a reading but cannot erase contrary document evidence. |
| Interventions | Retain source errors. Permit only registered, declared representational normalisations. Record uncertainty, unsupported marks and possible corrections in linked observations. A provisional display needed by software is labelled and is not an adopted emendation. |
| Uncertainty | Preserve ambiguity through MEI editorial states, alternatives, annotations and source-image locations. Where a sign cannot be identified as a musical object, retain its documentary evidence rather than forcing a nearest-endpoint or same-pitch reading. |
| Text or views | Keep documentary transcription and any interpretive or cleartext reading distinguishable and aligned. Capturing deletions as present marks does not by itself establish a genetic sequence. |
| Defaults | Do not replace source beaming, stems, accidentals, spelling, lineation or significant placement merely with destination defaults. Rendered glyph shape may differ; facsimile links carry details outside structured notation. |
| Recovery | Preserve declared musical and documentary features in MEI and link them closely to the facsimile. Exact visual and material properties remain properties of the source/image; the profile must enumerate any properties not captured. |

**Literature and attribution:**

These references link to the [account of editorial practice](editorial-practice.md); the complete entries are in [the bibliography](../references.bib).

- [driscoll2006levels](editorial-practice.md#ref-driscoll2006levels) (adaptation): Adapt the detailed/diplomatic end of transcription practice to music while specifying individual features.
- [bw2023diplomatic](editorial-practice.md#ref-bw2023diplomatic) (adaptation): Use the critique of apparently neutral diplomatic copying to make interpretive choices explicit.
- [bw2022annotated](editorial-practice.md#ref-bw2022annotated) (adaptation): An annotated documentary view can supply marked clarification without correcting the source reading.
- [mei5Facsimiles](editorial-practice.md#ref-mei5Facsimiles) (documentation): Use surfaces, zones and references for documentary alignment.

**Feature commitments:**

These rows declare what this profile requires. The format status is evidence about representability; conditions and fallback text still require review and testing in the chosen application. Recovery is from the encoding (`encoded`), associated records (`associated`), the linked source (`source`), or is not promised (`none`). A source link permits consultation; it is not reconstruction from encoded data.

| Feature | Requirement and treatment | Route / format status | Recovery | Policy, conditions and fallback |
|---|---|---|---|---|
| `fmt.version-profile` | MUST preserve | native / qualified | encoded | Use the declared MEI 5.1 scholarly customization. **Conditions:** Use the pinned MEI 5.1 All schema or an equivalent documented customization containing every adopted module; validate against that exact schema. |
| `fmt.written-sounding` | MUST preserve | native / direct | encoded | Retain source clefs, written pitches and evidenced transpositions without modernising the documentary view. |
| `fmt.visual-accidental` | MUST preserve | native / direct | encoded | Retain source accidental signs separately from interpreted sounding pitch. |
| `fmt.beam-geometry` | MUST preserve | native / direct | encoded | Retain source grouping, breaks and meaningful beam forms. |
| `fmt.stem-direction` | MUST preserve | native / direct | encoded | Retain source stem direction, including anomalous or inconsistent directions. |
| `fmt.spanner-geometry` | MUST preserve | native / direct | encoded | Retain identifiable spans and their documentary endpoints; link unresolved shapes to image evidence. |
| `fmt.lyrics-underlay` | MUST preserve | native / direct | encoded | Retain source spelling, language, segmentation and observed underlay, qualifying unclear relations. |
| `fmt.fingering` | MUST preserve | native / direct | encoded | Retain all source fingerings within the documentary scope, including inconsistent ones. |
| `fmt.editorial-status` | MUST preserve | native / direct | encoded | Distinguish source marks and errors from current annotations or supplied clarifications. |
| `fmt.certainty` | MUST preserve | native / direct | encoded | Qualify interpreted sign identities, attachments and ambiguous text; retain alternatives. |
| `fmt.gaps-damage` | MUST preserve | native / direct | encoded | Record visible gaps, damage and illegibility without silently supplying a reading. |
| `fmt.facsimile-zones` | MUST preserve | native / direct | encoded | Link encoded signs or meaningful groups to source image zones at the granularity declared by the project. |
| `fmt.source-description` | MUST preserve | native / direct | encoded | Record document identity, relevant physical features, hands and provenance, separating observation from inference. |
| `fmt.page-breaks` | MUST preserve | native / qualified | encoded | Retain source page and system sequence and lineation. **Conditions:** Represent breaks and their facsimile relation explicitly; inspect the documentary viewer because not every renderer honors the data. |
| `fmt.exact-appearance` | MUST preserve | facsimile / qualified | source | Preserve the identified source image as the authority for exact marks, spacing, ink and other visible properties beyond encoded distinctions. |

**Complete rule choices:**

| Strength | Rules |
|---|---|
| MUST | `read.preserve-distinctions`, `read.consistency-by-equivalence`, `read.preserve-errors`, `read.record-source-marks`, `read.source-language`, `encode.real-objects`, `declare.observations`, `declare.record-provenance`, `stance.documentary-purpose`, `read.documentary-detail`, `read.unresolved-readings`, `encode.bounded-defaults`, `normalise.profile-policy`, `declare.fidelity-contract`, `declare.decision-record` |
| SHOULD | `stance.portable-meaning` |
| MAY | None |
| OFF | `stance.faithful-reading`, `stance.meaning-over-appearance`, `stance.judgement-stays-out`, `stance.doubt-means-preserve`, `read.transcribe-all-marks`, `read.standard-instructions`, `read.composer-led-grouping`, `read.ornaments-as-printed`, `read.ambiguous-marks`, `encode.defaults-not-overrides`, `encode.layout-as-data`, `normalise.closed-list`, `normalise.beam-grouping`, `normalise.rest-grouping`, `normalise.tuplet-brackets`, `normalise.tremolo`, `normalise.stem-placement`, `normalise.accidental-conventions`, `normalise.clef`, `normalise.terms`, `normalise.spread-words`, `normalise.page-geometry`, `declare.mark-additions`, `declare.report-deviations`, `correct.error-test`, `correct.in-place`, `correct.layer`, `correct.record`, `stance.critical-purpose`, `stance.genetic-purpose`, `stance.performance-purpose`, `edition.source-assessment`, `edition.establish-text`, `edition.evidence-argument`, `edition.apparatus`, `edition.reading-view`, `edition.genetic-states`, `edition.performance-layer`, `normalise.clef-equivalence` |

**Ranked aims** (highest first):

1. `stance.documentary-purpose`
2. `stance.portable-meaning`

**Resolution of tensions:**

| Wins | Over | Scope | Reason |
|---|---|---|---|
| `stance.faithful-reading` | `stance.meaning-over-appearance` | Neither older aim is adopted by this profile; the resolution is retained for registry compatibility. | The new documentary purpose and feature commitments define the practical undertaking; inactive rules do not authorize or require changes. |
| `read.source-language` | `read.standard-instructions` | Where original wording and a playback-oriented replacement differ. | Retain source wording or its documentary record; encoded playback instructions can be separate. |
| `read.preserve-errors` | `correct.in-place` | The source-internal correction regime is not permission to make other editorial changes. | Documentary profiles retain errors; critical and practical profiles use their explicitly adopted editorial obligations. |
| `stance.documentary-purpose` | `stance.portable-meaning` | A required source distinction versus a convenient default. | Retain the distinction; portability governs only the presentation choices permitted by this profile. |

**Format of the version of record:** `mei`. MEI 5.1, MEI All customization with the required critical-apparatus, editorial, analysis and facsimile modules; project pins the distributed schema or an equivalent documented ODD. MEI Basic alone is not this binding.

Extensions accepted: none.

**Categories of source mark.** The treatment combines format evidence with explicit profile commitments. Qualified or unknown capability needs review; an associated record or facsimile is distinguished from native encoding. The editorial policy and adopted rules determine whether the material is retained, normalised or omitted.

| Category | Treatment | Derived from |
|---|---|---|
| Fingering (`fingering`) | **Transcribed** | fmt.fingering in mei: direct. fing and fingGrp. Retain all source fingerings within the documentary scope, including inconsistent ones. |

## Profile `documentary-2026-11`

Source-documentary transcription. Role: **primary**. Status: **draft**.

Draft: 19 of 55 strengths have individual basis notes. The remaining choices are authored proposals interpreted through the policy and literature account below. A literature citation does not establish adoption or endorsement by the cited project.

A single identified source as close as reasonably possible in MusicXML 4.0, with bounded defaults and explicit associated records for unsupported detail.

**Editorial policy:**

| Dimension | Commitment |
|---|---|
| Purpose | Represent one identified source, including its errors and editorial marks, as closely as the named format and a declared practicable workflow permit. This is documentary in purpose, not a claim of an exact facsimile or exhaustive diplomatic transcription. |
| Evidence | The designated source and declared notational conventions establish the transcription. Other witnesses or works can inform an observation but cannot silently replace its reading. Identify source edition or manuscript, file, pages and image versions. |
| Interventions | Retain source errors. Permit only registered, declared representational normalisations. Record uncertainty, unsupported marks and possible corrections in linked observations. A provisional display needed by software is labelled and is not an adopted emendation. |
| Uncertainty | Preserve ambiguity through alternatives, qualification and source locations; use a stable associated record where MusicXML cannot express it. Do not force nearest-endpoint or same-pitch heuristics to settle disputed readings. |
| Text or views | One source reading is the documentary object. An independently corrected or critically selected text is a separate product with its own policy and link to the source version. |
| Defaults | Allow font, ordinary spacing, page geometry and equivalent rendering defaults under normalise.page-geometry. Retain specified stems, beam groups, source accidental signs, wording, fingering and source breaks as data where representable. Check the chosen exporter does not erase them. |
| Recovery | The commitments identify native values, associated records and facsimile-only detail separately. The encoding alone does not reconstruct the page image, and a declaration of a normalisation does not reconstruct discarded values. Keep source images or stable versioned source references available. |

**Literature and attribution:**

These references link to the [account of editorial practice](editorial-practice.md); the complete entries are in [the bibliography](../references.bib).

- [driscoll2006levels](editorial-practice.md#ref-driscoll2006levels) (adaptation): Adapt the feature-specific account of transcription levels to musical notation; documentary is a purpose, not a universally fixed level.
- [bw2022annotated](editorial-practice.md#ref-bw2022annotated) (adaptation): Source errors and evidence remain inspectable; the present pragmatic MusicXML binding does not reproduce Beethovens Werkstatt methodology.
- [musicxml4Supports](editorial-practice.md#ref-musicxml4Supports) (documentation): Use encoding support declarations and check actual software behavior.
- [teiNormalization](editorial-practice.md#ref-teiNormalization) (comparison): Distinguish a declared normalisation policy from instance-level preservation of original values.

**Feature commitments:**

These rows declare what this profile requires. The format status is evidence about representability; conditions and fallback text still require review and testing in the chosen application. Recovery is from the encoding (`encoded`), associated records (`associated`), the linked source (`source`), or is not promised (`none`). A source link permits consultation; it is not reconstruction from encoded data.

| Feature | Requirement and treatment | Route / format status | Recovery | Policy, conditions and fallback |
|---|---|---|---|---|
| `fmt.version-profile` | MUST preserve | native / direct | encoded | Use MusicXML 4.0 and record application versions, support declarations and settings in the project provenance. |
| `fmt.written-sounding` | MUST preserve | native / direct | encoded | Retain written pitch, clefs and transposition separately; do not resolve an ambiguous octave by silently changing notes. |
| `fmt.visual-accidental` | MUST preserve | native / direct | encoded | Encode the effective pitch and the accidental actually printed, including source courtesy or cancelling signs; default accidentals cannot stand in for that evidence. |
| `fmt.time-signature-symbol` | MUST preserve | native / direct | encoded | Retain the source distinction between common time, cut time and numeric signatures. |
| `fmt.phrase-slur-tie` | MUST preserve | native / qualified | encoded | Encode identified ties and slurs as distinct objects. Analytical phrase meaning beyond MusicXML tie/slur semantics is recorded separately. **Conditions:** Tie and slur meaning must be established; numbered spans, notation and playback ties are handled explicitly. Do not infer phrase semantics from a rendered slur. **Fallback:** Keep unresolved identity or endpoints in the associated uncertainty record, with source image location. |
| `fmt.beam-geometry` | MUST preserve | native / direct | encoded | Retain source beam grouping, including meaningful cross-beat groups; ordinary engraving geometry may vary. |
| `fmt.stem-direction` | MUST preserve | native / direct | encoded | Retain source stem directions where observable and representable, especially where they distinguish voices; do not overwrite them wholesale with application defaults. |
| `fmt.nested-tuplets` | MUST preserve | native / direct | encoded | Retain tuplet ratios, grouping and displayed numbers or brackets; distinguish missing signs from generated display defaults. |
| `fmt.lyrics-underlay` | MUST preserve | native / direct | encoded | Retain wording, language, syllabification, elisions and assignment to musical events; report unclear underlay. |
| `fmt.voice-dynamics` | MUST preserve | native / qualified | encoded | Retain the source dynamic and its voice or staff attachment. **Conditions:** Use the appropriate voice/staff association and test the chosen application rendering and playback treatment separately. **Fallback:** If attachment cannot survive the chosen workflow, record it by stable event and source location and amend the declared route before delivery. |
| `fmt.cross-staff` | MUST preserve | native / direct | encoded | Retain cross-staff assignment and beam relations as musical data; inspect importer/exporter results. |
| `fmt.fingering` | MUST preserve | native / direct | encoded | Retain fingering actually present in the source; do not supply new fingerings in the documentary text. |
| `fmt.page-breaks` | MUST preserve | native / qualified | encoded | Record source system and page breaks as source-layout data while allowing the reading view to reflow. **Conditions:** Use explicit print/new-system/new-page information and check that the exporter retains it; a renderer need not reproduce source spacing. **Fallback:** Keep a source-page concordance if rendering ignores the breaks; do not claim exact source pagination for a reflowed view. |
| `fmt.editorial-accidentals` | MUST preserve | native / direct | encoded | Preserve the source brackets, parentheses or other editorial accidental status and distinguish them from marks added by the current project. |
| `fmt.editorial-status` | MUST preserve | sidecar / qualified | associated | Record source errors, proposed corrections and any representational additions with source/encoded readings and decision types. The documentary text retains the source error. |
| `fmt.certainty` | MUST preserve | sidecar / workaround | associated | Record alternative readings, confidence explanations and unresolved attachments by stable musical and source locations. |
| `fmt.gaps-damage` | MUST preserve | sidecar / workaround | associated | Record missing or illegible content, its extent where known, and the evidence location; do not silently supply music. |
| `fmt.persistent-addresses` | MUST preserve | native / qualified | encoded | Assign stable MusicXML IDs where supported and maintain a versioned event-to-source concordance. **Conditions:** Use the MusicXML 4.0 elements permitting IDs; verify uniqueness and preservation through the actual exporter. **Fallback:** Keep a versioned external concordance for objects without native IDs or a changed export. |
| `fmt.source-description` | MUST preserve | sidecar / qualified | associated | Identify the source, pages, source-image version, transcriber, reviewer and access limitations in the associated project record. |
| `fmt.exact-appearance` | MUST preserve | facsimile / qualified | source | Retain or link the identified source image as the reference for exact visual details; MusicXML is not promised to reproduce its page image. |

**Complete rule choices:**

| Strength | Rules |
|---|---|
| MUST | `read.preserve-distinctions`, `read.consistency-by-equivalence`, `read.preserve-errors`, `read.record-source-marks`, `read.source-language`, `encode.real-objects`, `declare.observations`, `declare.record-provenance`, `stance.documentary-purpose`, `read.documentary-detail`, `read.unresolved-readings`, `encode.bounded-defaults`, `normalise.profile-policy`, `declare.fidelity-contract`, `declare.decision-record` |
| SHOULD | `normalise.page-geometry`, `stance.portable-meaning` |
| MAY | None |
| OFF | `stance.faithful-reading`, `stance.meaning-over-appearance`, `stance.judgement-stays-out`, `stance.doubt-means-preserve`, `read.transcribe-all-marks`, `read.standard-instructions`, `read.composer-led-grouping`, `read.ornaments-as-printed`, `read.ambiguous-marks`, `encode.defaults-not-overrides`, `encode.layout-as-data`, `normalise.closed-list`, `normalise.beam-grouping`, `normalise.rest-grouping`, `normalise.tuplet-brackets`, `normalise.tremolo`, `normalise.stem-placement`, `normalise.accidental-conventions`, `normalise.clef`, `normalise.terms`, `normalise.spread-words`, `declare.mark-additions`, `declare.report-deviations`, `correct.error-test`, `correct.in-place`, `correct.layer`, `correct.record`, `stance.critical-purpose`, `stance.genetic-purpose`, `stance.performance-purpose`, `edition.source-assessment`, `edition.establish-text`, `edition.evidence-argument`, `edition.apparatus`, `edition.reading-view`, `edition.genetic-states`, `edition.performance-layer`, `normalise.clef-equivalence` |

**Ranked aims** (highest first):

1. `stance.documentary-purpose`
2. `stance.portable-meaning`

**Resolution of tensions:**

| Wins | Over | Scope | Reason |
|---|---|---|---|
| `stance.faithful-reading` | `stance.meaning-over-appearance` | Neither older aim is adopted by this profile; the resolution is retained for registry compatibility. | The new documentary purpose and feature commitments define the practical undertaking; inactive rules do not authorize or require changes. |
| `read.source-language` | `read.standard-instructions` | Where original wording and a playback-oriented replacement differ. | Retain source wording or its documentary record; encoded playback instructions can be separate. |
| `read.preserve-errors` | `correct.in-place` | The source-internal correction regime is not permission to make other editorial changes. | Documentary profiles retain errors; critical and practical profiles use their explicitly adopted editorial obligations. |
| `stance.documentary-purpose` | `stance.portable-meaning` | A required source distinction versus a convenient default. | Retain the distinction; portability governs only the presentation choices permitted by this profile. |

**Format of the version of record:** `musicxml`. MusicXML 4.0 score-partwise or score-timewise; no private semantic extension. The project pins application/exporter versions, support declarations and import/export settings.

Extensions accepted: none.

**Categories of source mark.** The treatment combines format evidence with explicit profile commitments. Qualified or unknown capability needs review; an associated record or facsimile is distinguished from native encoding. The editorial policy and adopted rules determine whether the material is retained, normalised or omitted.

| Category | Treatment | Derived from |
|---|---|---|
| Fingering (`fingering`) | **Transcribed** | fmt.fingering in musicxml: direct. fingering inside technical. Retain fingering actually present in the source; do not supply new fingerings in the documentary text. |

## Profile `genetic-2026-11`

Genetic and process edition. Role: **comparison**. Status: **draft**.

Draft: 14 of 55 strengths have individual basis notes. The remaining choices are authored proposals interpreted through the policy and literature account below. A literature citation does not establish adoption or endorsement by the cited project.

A proposed genetic edition preserving revision evidence and distinct text states, with aligned documentary and cleartext views.

**Editorial policy:**

| Dimension | Commitment |
|---|---|
| Purpose | Investigate how a musical text developed, including alternative and abandoned states, rather than only presenting a chosen final text. |
| Evidence | Assess manuscripts, sketches, revisions and related witnesses within a declared scope. Document physical evidence for additions, deletions, hands and layers separately from inferred chronology. |
| Interventions | Identify and interpret text states and revision acts. Reconstruct a cleartext state only with an explicit hypothesis and evidence; do not silently complete gaps or force a total ordering where only partial relations are known. |
| Uncertainty | Qualify state boundaries, reading, authorship and temporal sequence. Preserve alternative reconstructions and distinguish observed material evidence from genetic inference. |
| Text or views | Maintain documentary evidence and explicitly identified text states. A normalized cleartext view makes one state legible and remains linked to the evidence and other states; it is not a replacement for the complete genetic representation. |
| Defaults | Allow readable defaults in separately labelled cleartext views. The documentary layer retains or links relevant layout, deletions, additions and writing features; changes of view do not erase process evidence. |
| Recovery | The master retains the declared revision acts and state relationships with source links. Cleartext views alone do not recover the process. Physical features outside the declared encoding require the facsimile or original document. |

**Literature and attribution:**

These references link to the [account of editorial practice](editorial-practice.md); the complete entries are in [the bibliography](../references.bib).

- [bwGenetic](editorial-practice.md#ref-bwGenetic) (adaptation): Adapt the investigation of compositional development and its evidence, not a highest-fidelity ranking.
- [bw2022cleartext](editorial-practice.md#ref-bw2022cleartext) (adaptation): Cleartext is an interpretive view of a specified text state with documentary links.
- [bw2022annotated](editorial-practice.md#ref-bw2022annotated) (adaptation): Documentary and annotated views help expose the basis of an interpretation.
- [mei5Scholarly](editorial-practice.md#ref-mei5Scholarly) (documentation): Genetic and editorial elements support additions, deletions and related states.

**Feature commitments:**

These rows declare what this profile requires. The format status is evidence about representability; conditions and fallback text still require review and testing in the chosen application. Recovery is from the encoding (`encoded`), associated records (`associated`), the linked source (`source`), or is not promised (`none`). A source link permits consultation; it is not reconstruction from encoded data.

| Feature | Requirement and treatment | Route / format status | Recovery | Policy, conditions and fallback |
|---|---|---|---|---|
| `fmt.version-profile` | MUST preserve | native / qualified | encoded | Use the MEI 5.1 scholarly customization with genetic, editorial and facsimile modules. **Conditions:** Use the pinned MEI 5.1 All schema or an equivalent documented customization containing every adopted module; validate against that exact schema. |
| `fmt.source-description` | MUST preserve | native / direct | encoded | Describe the witnesses, physical evidence, hands and relevant provenance. |
| `fmt.genetic-editing` | MUST interpret | native / direct | encoded | Represent additions, deletions, substitutions and document states, distinguishing visible revision evidence from inferred acts and order. |
| `fmt.diplomatic-normalized` | MUST interpret | native / direct | encoded | Keep documentary, annotated and cleartext views of identified states aligned and explicitly labelled. |
| `fmt.critical-apparatus` | MUST interpret | native / direct | encoded | Record alternative state readings or reconstructions without asserting a preferred lemma where none is justified. |
| `fmt.annotations` | MUST interpret | native / direct | encoded | Explain state identification, sequence hypotheses and competing interpretations. |
| `fmt.certainty` | MUST preserve | native / direct | encoded | State uncertain reading, agency and temporal relations rather than forcing a complete sequence. |
| `fmt.responsibility` | MUST preserve | native / direct | encoded | Attribute encoded observations and interpretive reconstructions separately. |
| `fmt.facsimile-zones` | MUST preserve | native / direct | encoded | Link revision acts and state readings to the relevant image regions. |
| `fmt.persistent-addresses` | MUST preserve | native / direct | encoded | Give states, revisions, musical objects and annotations stable identifiers. |
| `fmt.gaps-damage` | MUST preserve | native / direct | encoded | Represent unreadable, damaged and supplied content with distinct status. |
| `fmt.exact-appearance` | MUST preserve | facsimile / qualified | source | Retain the source image for visible details not fully represented by the genetic encoding. |
| `fmt.edition-selection` | MUST interpret | native / qualified | encoded | Provide a declared selection of a particular state for any cleartext reading view. **Conditions:** The selection/rendering workflow must implement the encoded state model and distinguish editorial reconstruction from attested content. **Fallback:** Publish checked static cleartext views with state IDs and source links where an interactive renderer cannot do so. |

**Complete rule choices:**

| Strength | Rules |
|---|---|
| MUST | `encode.real-objects`, `declare.record-provenance`, `stance.genetic-purpose`, `read.documentary-detail`, `read.unresolved-readings`, `encode.bounded-defaults`, `normalise.profile-policy`, `declare.fidelity-contract`, `declare.decision-record`, `edition.source-assessment`, `edition.evidence-argument`, `edition.genetic-states` |
| SHOULD | `normalise.page-geometry`, `stance.portable-meaning` |
| MAY | None |
| OFF | `stance.faithful-reading`, `stance.meaning-over-appearance`, `stance.judgement-stays-out`, `stance.doubt-means-preserve`, `read.preserve-distinctions`, `read.consistency-by-equivalence`, `read.preserve-errors`, `read.record-source-marks`, `read.transcribe-all-marks`, `read.source-language`, `read.standard-instructions`, `read.composer-led-grouping`, `read.ornaments-as-printed`, `read.ambiguous-marks`, `encode.defaults-not-overrides`, `encode.layout-as-data`, `normalise.closed-list`, `normalise.beam-grouping`, `normalise.rest-grouping`, `normalise.tuplet-brackets`, `normalise.tremolo`, `normalise.stem-placement`, `normalise.accidental-conventions`, `normalise.clef`, `normalise.terms`, `normalise.spread-words`, `declare.mark-additions`, `declare.report-deviations`, `declare.observations`, `correct.error-test`, `correct.in-place`, `correct.layer`, `correct.record`, `stance.documentary-purpose`, `stance.critical-purpose`, `stance.performance-purpose`, `edition.establish-text`, `edition.apparatus`, `edition.reading-view`, `edition.performance-layer`, `normalise.clef-equivalence` |

**Ranked aims** (highest first):

1. `stance.genetic-purpose`
2. `stance.portable-meaning`

**Resolution of tensions:**

| Wins | Over | Scope | Reason |
|---|---|---|---|
| `stance.faithful-reading` | `stance.meaning-over-appearance` | The older unbounded meaning-over-appearance rule is not adopted by this profile. | Use the explicitly scoped purpose and feature commitments instead; an inactive rule does not authorise a change. |
| `read.source-language` | `read.standard-instructions` | Where original wording and a playback-oriented replacement differ. | Retain source wording or its documentary record; encoded playback instructions can be separate. |
| `read.preserve-errors` | `correct.in-place` | The source-internal correction regime is not permission to make other editorial changes. | Documentary profiles retain errors; critical and practical profiles use their explicitly adopted editorial obligations. |

**Format of the version of record:** `mei`. MEI 5.1, MEI All customization with the required critical-apparatus, editorial, analysis and facsimile modules; project pins the distributed schema or an equivalent documented ODD. MEI Basic alone is not this binding.

Extensions accepted: none.

**Categories of source mark.** The treatment combines format evidence with explicit profile commitments. Qualified or unknown capability needs review; an associated record or facsimile is distinguished from native encoding. The editorial policy and adopted rules determine whether the material is retained, normalised or omitted.

| Category | Treatment | Derived from |
|---|---|---|
| Fingering (`fingering`) | **Transcribed** | fmt.fingering in mei: direct. fing and fingGrp. |

## Profile `openscore-2026-11`

OpenScore-inspired limited-correction comparison (draft). Role: **comparison**. Status: **draft**.

Draft: 21 of 55 strengths have individual basis notes. The remaining choices are authored proposals interpreted through the policy and literature account below. A literature citation does not establish adoption or endorsement by the cited project.

A migrated comparison preserving the earlier pragmatic normalization policy and narrow source-internal correction regime; this is a draft design, not an endorsed current project policy.

**Editorial policy:**

| Dimension | Commitment |
|---|---|
| Purpose | Illustrate a limited-correction position informed by OpenScore practice: a useful source-based score, with clearly justified source-internal corrections. This is not a description of every current OpenScore corpus. |
| Evidence | The identified source and its own notational conventions and internal parallels govern the narrow correction test. Evidence from other scores can be observed but does not meet that test by itself. |
| Interventions | Apply the declared normalization menu and make source-internal clear-error corrections in place only where both test conditions are documented. Broader editorial reconstruction needs a different profile. |
| Uncertainty | Do not turn the earlier nearest-endpoint heuristic into certainty. Record alternatives and any provisional display realization through read.unresolved-readings. The unique minimal correction condition still requires reviewer judgement and documentation. |
| Text or views | A single source remains the textual basis; presentation is standardized according to the listed rules. This is less documentary in graphical detail than the primary documentary profile. |
| Defaults | Permit the earlier beam/rest/tuplet/stem/accidental/wording normalizations as explicitly listed. Known clef substitutions follow normalise.clef-equivalence; ambiguous octave changes are not silently resolved. |
| Recovery | Do not claim complete reconstruction from the normalized file. Original graphical details normally require the identified source; specific corrections retain before/after readings in their record. Each omitted category and any missing associated data is declared. |

**Literature and attribution:**

These references link to the [account of editorial practice](editorial-practice.md); the complete entries are in [the bibliography](../references.bib).

- [teiNormalization](editorial-practice.md#ref-teiNormalization) (comparison): A global normalization policy does not retain original values automatically.
- [driscoll2006levels](editorial-practice.md#ref-driscoll2006levels) (comparison): The practical level of transcription is specified feature by feature.
- [openscoreQuartets2023](editorial-practice.md#ref-openscoreQuartets2023) (comparison): The quartet project discusses more substantial intervention; this limited-correction comparison does not represent its full policy.

**Feature commitments:**

These rows declare what this profile requires. The format status is evidence about representability; conditions and fallback text still require review and testing in the chosen application. Recovery is from the encoding (`encoded`), associated records (`associated`), the linked source (`source`), or is not promised (`none`). A source link permits consultation; it is not reconstruction from encoded data.

| Feature | Requirement and treatment | Route / format status | Recovery | Policy, conditions and fallback |
|---|---|---|---|---|
| `fmt.version-profile` | MUST preserve | native / qualified | encoded | Identify the actual MuseScore 4 build and template used by an adopting project; the historic policy reconstruction does not itself fix a software build. **Conditions:** Pin the native format and exporter workflow for the project and verify behavior in that build. |
| `fmt.written-sounding` | MUST preserve | native / direct | encoded | Retain musical pitch and record known clef/transposition substitutions. |
| `fmt.visual-accidental` | MUST normalise | native / qualified | encoded | Apply the declared accidental display defaults while preserving effective pitch; source-specific display choices may require source consultation. **Conditions:** Distinguish pitch alteration, displayed cautionaries and accidental bracket state in the tested native workflow. |
| `fmt.stem-direction` | MUST normalise | native / direct | encoded | Use the declared default stem-direction policy. |
| `fmt.beam-geometry` | MUST normalise | native / direct | encoded | Apply default grouping except where the source grouping has musical meaning or remains uncertain. |
| `fmt.fingering` | MUST preserve | native / direct | encoded | Retain fingerings printed in the source; this limited-correction comparison does not authorize new performance guidance. |
| `fmt.editorial-status` | MUST preserve | sidecar / workaround | associated | Record each correction with source reading, corrected reading and the evidence for both clear-error-test conditions. |
| `fmt.certainty` | MUST preserve | sidecar / workaround | associated | Record unresolved readings and alternatives separately from any provisional display. |
| `fmt.page-breaks` | MUST normalise | native / direct | encoded | Retain useful source breaks as data while allowing default page geometry and the declared template. |
| `fmt.exact-appearance` | MUST preserve | facsimile / qualified | source | Consult the source image for original graphical values not retained by the practical output. |

**Complete rule choices:**

| Strength | Rules |
|---|---|
| MUST | `stance.judgement-stays-out`, `stance.doubt-means-preserve`, `read.preserve-distinctions`, `read.consistency-by-equivalence`, `read.record-source-marks`, `read.source-language`, `read.standard-instructions`, `read.ornaments-as-printed`, `encode.real-objects`, `encode.defaults-not-overrides`, `normalise.beam-grouping`, `normalise.rest-grouping`, `normalise.tuplet-brackets`, `normalise.stem-placement`, `normalise.accidental-conventions`, `normalise.spread-words`, `normalise.page-geometry`, `declare.mark-additions`, `declare.observations`, `declare.record-provenance`, `correct.error-test`, `correct.in-place`, `correct.record`, `stance.portable-meaning`, `read.documentary-detail`, `read.unresolved-readings`, `encode.bounded-defaults`, `normalise.profile-policy`, `declare.fidelity-contract`, `declare.decision-record` |
| SHOULD | `stance.faithful-reading`, `read.preserve-errors`, `read.composer-led-grouping`, `encode.layout-as-data`, `normalise.terms`, `normalise.clef-equivalence` |
| MAY | `normalise.tremolo` |
| OFF | `stance.meaning-over-appearance`, `read.transcribe-all-marks`, `read.ambiguous-marks`, `normalise.closed-list`, `normalise.clef`, `declare.report-deviations`, `correct.layer`, `stance.documentary-purpose`, `stance.critical-purpose`, `stance.genetic-purpose`, `stance.performance-purpose`, `edition.source-assessment`, `edition.establish-text`, `edition.evidence-argument`, `edition.apparatus`, `edition.reading-view`, `edition.genetic-states`, `edition.performance-layer` |

**Ranked aims** (highest first):

1. `stance.portable-meaning` (Within the declared feature and recovery commitments.)
2. `stance.faithful-reading`
3. `stance.judgement-stays-out`

**Resolution of tensions:**

| Wins | Over | Scope | Reason |
|---|---|---|---|
| `stance.faithful-reading` | `stance.meaning-over-appearance` | The older meaning-over-appearance rule is not adopted. | Its unbounded report/recovery dependency is replaced by explicit profile commitments. |
| `read.standard-instructions` | `read.source-language` | Instructions that have a standard encoding in the tool. | Standard entries drive playback, part extraction and export. |
| `correct.in-place` | `read.preserve-errors` | Source errors that pass correct.error-test. | A clear error is corrected; every other error stays as printed, and read.preserve-errors still applies to it. |
| `stance.portable-meaning` | `stance.faithful-reading` | Only the expressly adopted normalization rules, with their declared recovery limits. | This pragmatic comparison accepts specified graphical changes while retaining the source-based textual policy. |

**Format of the version of record:** `musescore`. MuseScore 4 native project (MSCZ/MSCX), documented 4.x workflows.

Extensions accepted: none.

**Categories of source mark.** The treatment combines format evidence with explicit profile commitments. Qualified or unknown capability needs review; an associated record or facsimile is distinguished from native encoding. The editorial policy and adopted rules determine whether the material is retained, normalised or omitted.

| Category | Treatment | Derived from |
|---|---|---|
| Fingering (`fingering`) | **Transcribed** | fmt.fingering in musescore: direct. Fingering text objects. Retain fingerings printed in the source; this limited-correction comparison does not authorize new performance guidance. |

## Profile `performing-2026-11`

Attributed performance layer. Role: **comparison**. Status: **draft**.

Draft: 11 of 55 strengths have individual basis notes. The remaining choices are authored proposals interpreted through the policy and literature account below. A literature citation does not establish adoption or endorsement by the cited project.

A proposed performing version with separable and attributed guidance, preserving access to the named underlying source or critical text.

**Editorial policy:**

| Dimension | Commitment |
|---|---|
| Purpose | Make a named musical text usable for a defined performance purpose through explicit, attributable guidance or realization. Practical layout by itself does not make a critical edition a performing edition. |
| Evidence | Identify the underlying source or critical edition and its version. Explain the historical, technical, pedagogical or performer-specific basis of additions; do not present performance advice as documentary evidence. |
| Interventions | Supply fingerings, bowings, realizations, translations or other declared guidance in a separately identifiable layer or linked marked version. Adaptations changing musical substance require an explicit purpose and record. |
| Uncertainty | Present realizations as proposals, retain alternatives where useful and distinguish editorial preference from necessity. Do not hide unresolved problems in the underlying text through a convenient performing solution. |
| Text or views | Keep the unmarked underlying text available. Mark or otherwise distinguish practical additions, and identify their responsible editor or performer. A performing version need not reopen the whole source criticism of a well-identified base edition. |
| Defaults | Allow ordinary readable engraving, spacing and page-turn choices for the intended use. Record template and tool versions. Added music or instructions are editorial guidance rather than formatting defaults. |
| Recovery | Retain the pinned underlying score plus a marked version and an addressable change/guidance record. Where native format layers cannot separate them reliably, use linked files; do not promise that an exported part alone can recover the base. |

**Literature and attribution:**

These references link to the [account of editorial practice](editorial-practice.md); the complete entries are in [the bibliography](../references.bib).

- [henleUrtext](editorial-practice.md#ref-henleUrtext) (adaptation): Marked and unmarked parts, attributable fingerings and separable performance overlays motivate this comparison.
- [ballinLieder](editorial-practice.md#ref-ballinLieder) (adaptation): An example of explicitly signalled ornament execution suggestions informed by historical practice.
- [musescoreMusicXML](editorial-practice.md#ref-musescoreMusicXML) (documentation): Import/export settings can change appearance and require workflow checks.

**Feature commitments:**

These rows declare what this profile requires. The format status is evidence about representability; conditions and fallback text still require review and testing in the chosen application. Recovery is from the encoding (`encoded`), associated records (`associated`), the linked source (`source`), or is not promised (`none`). A source link permits consultation; it is not reconstruction from encoded data.

| Feature | Requirement and treatment | Route / format status | Recovery | Policy, conditions and fallback |
|---|---|---|---|---|
| `fmt.version-profile` | MUST preserve | native / qualified | encoded | Record the exact MuseScore 4 build, template and native/export versions. **Conditions:** A specified and tested 4.x application build defines this native format workflow; MSCX/MSCZ compatibility is not an independent universal format guarantee. |
| `fmt.fingering` | MUST interpret | native / direct | encoded | Distinguish source fingerings from supplied performance fingerings in the marked score and guidance record. |
| `fmt.ornament-realization` | MUST interpret | native / qualified | encoded | Retain the source ornament and provide explicitly identified execution suggestions or a linked realized version. **Conditions:** Check the chosen native notation and any playback realization separately; displayed small notes and generated playback are not the same claim. **Fallback:** Use an associated alternative score or diagram when a native ornament object cannot express the intended realization. |
| `fmt.diplomatic-normalized` | MUST interpret | sidecar / workaround | associated | Keep linked unmarked and marked scores with a versioned concordance identifying supplied guidance. |
| `fmt.responsibility` | MUST preserve | sidecar / workaround | associated | Attribute each class of advice and any substantial individual intervention to a named editor or performer. |
| `fmt.annotations` | MUST interpret | sidecar / workaround | associated | Record the base location, supplied guidance, reason, alternatives and the marked output location. |
| `fmt.editorial-status` | MUST preserve | sidecar / workaround | associated | Keep the source/edited text distinct from current performance additions in the associated record. |
| `fmt.page-breaks` | MUST normalise | native / direct | encoded | Choose useful system breaks, page turns and readable spacing for the intended performing materials. |
| `fmt.linked-parts` | MUST interpret | native / direct | encoded | Check score-to-part consistency and the visibility of each class of guidance in extracted parts. |
| `fmt.source-description` | MUST preserve | sidecar / workaround | associated | Identify the base edition or source, its version, and the conditions of the performing adaptation. |

**Complete rule choices:**

| Strength | Rules |
|---|---|
| MUST | `encode.real-objects`, `normalise.page-geometry`, `declare.record-provenance`, `stance.performance-purpose`, `stance.portable-meaning`, `read.unresolved-readings`, `encode.bounded-defaults`, `normalise.profile-policy`, `declare.fidelity-contract`, `declare.decision-record`, `edition.performance-layer` |
| SHOULD | None |
| MAY | None |
| OFF | `stance.faithful-reading`, `stance.meaning-over-appearance`, `stance.judgement-stays-out`, `stance.doubt-means-preserve`, `read.preserve-distinctions`, `read.consistency-by-equivalence`, `read.preserve-errors`, `read.record-source-marks`, `read.transcribe-all-marks`, `read.source-language`, `read.standard-instructions`, `read.composer-led-grouping`, `read.ornaments-as-printed`, `read.ambiguous-marks`, `encode.defaults-not-overrides`, `encode.layout-as-data`, `normalise.closed-list`, `normalise.beam-grouping`, `normalise.rest-grouping`, `normalise.tuplet-brackets`, `normalise.tremolo`, `normalise.stem-placement`, `normalise.accidental-conventions`, `normalise.clef`, `normalise.terms`, `normalise.spread-words`, `declare.mark-additions`, `declare.report-deviations`, `declare.observations`, `correct.error-test`, `correct.in-place`, `correct.layer`, `correct.record`, `stance.documentary-purpose`, `stance.critical-purpose`, `stance.genetic-purpose`, `read.documentary-detail`, `edition.source-assessment`, `edition.establish-text`, `edition.evidence-argument`, `edition.apparatus`, `edition.reading-view`, `edition.genetic-states`, `normalise.clef-equivalence` |

**Ranked aims** (highest first):

1. `stance.performance-purpose`
2. `stance.portable-meaning`

**Resolution of tensions:**

| Wins | Over | Scope | Reason |
|---|---|---|---|
| `stance.faithful-reading` | `stance.meaning-over-appearance` | The older unbounded meaning-over-appearance rule is not adopted by this profile. | Use the explicitly scoped purpose and feature commitments instead; an inactive rule does not authorise a change. |
| `read.source-language` | `read.standard-instructions` | Where original wording and a playback-oriented replacement differ. | Retain source wording or its documentary record; encoded playback instructions can be separate. |
| `read.preserve-errors` | `correct.in-place` | The source-internal correction regime is not permission to make other editorial changes. | Documentary profiles retain errors; critical and practical profiles use their explicitly adopted editorial obligations. |

**Format of the version of record:** `musescore`. MuseScore 4 native MSCX/MSCZ; project pins the exact 4.x build, engraving template and exporter settings. Underlying text and guidance records are versioned separately.

Extensions accepted: none.

**Categories of source mark.** The treatment combines format evidence with explicit profile commitments. Qualified or unknown capability needs review; an associated record or facsimile is distinguished from native encoding. The editorial policy and adopted rules determine whether the material is retained, normalised or omitted.

| Category | Treatment | Derived from |
|---|---|---|
| Fingering (`fingering`) | **Transcribed** | fmt.fingering in musescore: direct. Fingering text objects. Distinguish source fingerings from supplied performance fingerings in the marked score and guidance record. |

## Profile `sos-2026-11`

Scores of Scores pragmatic transcription (draft). Role: **comparison**. Status: **draft**.

Draft: 15 of 55 strengths have individual basis notes. The remaining choices are authored proposals interpreted through the policy and literature account below. A literature citation does not establish adoption or endorsement by the cited project.

A migrated comparison preserving the earlier pragmatic normalization policy and narrow source-internal correction regime; this is a draft design, not an endorsed current project policy.

**Editorial policy:**

| Dimension | Commitment |
|---|---|
| Purpose | Produce a portable, pragmatically normalized source transcription. Preserve source errors in the transcription and record eligible corrections separately. |
| Evidence | The identified source and its own notational conventions and internal parallels govern the narrow correction test. Evidence from other scores can be observed but does not meet that test by itself. |
| Interventions | Apply the declared normalization menu. Keep source errors; the optional corrected view uses the separately pinned corrections layer. |
| Uncertainty | Do not turn the earlier nearest-endpoint heuristic into certainty. Record alternatives and any provisional display realization through read.unresolved-readings. The unique minimal correction condition still requires reviewer judgement and documentation. |
| Text or views | A single source remains the textual basis; presentation is standardized according to the listed rules. This is less documentary in graphical detail than the primary documentary profile. |
| Defaults | Permit the earlier beam/rest/tuplet/stem/accidental/wording normalizations as explicitly listed. Known clef substitutions follow normalise.clef-equivalence; ambiguous octave changes are not silently resolved. |
| Recovery | Do not claim complete reconstruction from the normalized file. Original graphical details normally require the identified source; specific corrections retain before/after readings in their record. Each omitted category and any missing associated data is declared. |

**Literature and attribution:**

These references link to the [account of editorial practice](editorial-practice.md); the complete entries are in [the bibliography](../references.bib).

- [teiNormalization](editorial-practice.md#ref-teiNormalization) (comparison): A global normalization policy does not retain original values automatically.
- [driscoll2006levels](editorial-practice.md#ref-driscoll2006levels) (comparison): The practical level of transcription is specified feature by feature.
- [bw2022annotated](editorial-practice.md#ref-bw2022annotated) (comparison): Compare an error-preserving transcription with a more detailed annotated documentary treatment.

**Feature commitments:**

These rows declare what this profile requires. The format status is evidence about representability; conditions and fallback text still require review and testing in the chosen application. Recovery is from the encoding (`encoded`), associated records (`associated`), the linked source (`source`), or is not promised (`none`). A source link permits consultation; it is not reconstruction from encoded data.

| Feature | Requirement and treatment | Route / format status | Recovery | Policy, conditions and fallback |
|---|---|---|---|---|
| `fmt.version-profile` | MUST preserve | native / qualified | encoded | Use only the declared core **kern and explicitly accepted VHV extensions. **Conditions:** The selected tools must implement the named Humdrum/VHV dialect, with no unstated **text, **dynam or other extensions. |
| `fmt.written-sounding` | MUST preserve | native / direct | encoded | Preserve musical pitch and identify any declared clef/transposition transformation. |
| `fmt.visual-accidental` | MUST normalise | native / qualified | encoded | Preserve effective pitch under the declared normalized accidental policy; source-specific courtesy and cancellation choices require source consultation. **Conditions:** Use the named **kern accidental syntax and distinguish sounding alteration from displayed/cautionary sign choices. |
| `fmt.stem-direction` | MUST normalise | native / direct | encoded | Apply the declared normalized stem-direction policy; original directions are not promised in the encoding. |
| `fmt.beam-geometry` | MUST normalise | native / qualified | encoded | Apply declared default beam grouping except meaningful or unresolved source grouping. **Conditions:** Use representable **kern beam tokens; documentary placement and some geometry remain outside the dialect. |
| `fmt.editorial-accidentals` | MUST preserve | extension / extension | encoded | Use the accepted VHV editorial-accidental signifier and declare it in !!!RDF**kern. |
| `fmt.page-breaks` | MUST preserve | extension / extension | encoded | Record source system and page break markers through the accepted VHV conventions. |
| `fmt.fingering` | MUST omit | none / extension | none | The historical pragmatic comparison excludes encoded fingering because **fing is not among its accepted extensions; declare this omission in each project report. |
| `fmt.lyrics-underlay` | MUST preserve | sidecar / extension | associated | The narrow dialect does not include a lyric spine. Retain source wording and alignment in associated records where relevant, or adopt a broader dialect before claiming native lyric transcription. |
| `fmt.voice-dynamics` | MUST preserve | sidecar / extension | associated | The narrow dialect does not include a dynamic spine. Record dynamic signs and attachments in associated data, or revise the dialect explicitly. |
| `fmt.cross-staff` | MUST preserve | sidecar / extension | associated | Retain significant cross-staff assignment in an associated record because the relevant extension is not accepted. |
| `fmt.editorial-status` | MUST preserve | sidecar / qualified | associated | Keep the source reading and the separate correction record with location, before/after readings and both clear-error-test conditions. |
| `fmt.certainty` | MUST preserve | sidecar / extension | associated | Retain unresolved alternatives and their source locations in the project report. |
| `fmt.exact-appearance` | MUST preserve | facsimile / qualified | source | Use the identified source image to inspect details erased by the declared normalization policy. |

**Complete rule choices:**

| Strength | Rules |
|---|---|
| MUST | `stance.faithful-reading`, `stance.judgement-stays-out`, `stance.doubt-means-preserve`, `read.preserve-distinctions`, `read.consistency-by-equivalence`, `read.preserve-errors`, `read.record-source-marks`, `read.source-language`, `read.standard-instructions`, `read.ornaments-as-printed`, `encode.real-objects`, `normalise.beam-grouping`, `normalise.rest-grouping`, `normalise.tuplet-brackets`, `normalise.stem-placement`, `normalise.accidental-conventions`, `normalise.spread-words`, `normalise.page-geometry`, `declare.mark-additions`, `declare.observations`, `declare.record-provenance`, `correct.error-test`, `correct.layer`, `correct.record`, `stance.portable-meaning`, `read.documentary-detail`, `read.unresolved-readings`, `encode.bounded-defaults`, `normalise.profile-policy`, `declare.fidelity-contract`, `declare.decision-record` |
| SHOULD | `read.composer-led-grouping`, `encode.defaults-not-overrides`, `encode.layout-as-data`, `normalise.terms`, `normalise.clef-equivalence` |
| MAY | `normalise.tremolo` |
| OFF | `stance.meaning-over-appearance`, `read.transcribe-all-marks`, `read.ambiguous-marks`, `normalise.closed-list`, `normalise.clef`, `declare.report-deviations`, `correct.in-place`, `stance.documentary-purpose`, `stance.critical-purpose`, `stance.genetic-purpose`, `stance.performance-purpose`, `edition.source-assessment`, `edition.establish-text`, `edition.evidence-argument`, `edition.apparatus`, `edition.reading-view`, `edition.genetic-states`, `edition.performance-layer` |

**Ranked aims** (highest first):

1. `stance.portable-meaning` (Within the declared feature and recovery commitments.)
2. `stance.faithful-reading`
3. `stance.judgement-stays-out`

**Resolution of tensions:**

| Wins | Over | Scope | Reason |
|---|---|---|---|
| `stance.faithful-reading` | `stance.meaning-over-appearance` | The older meaning-over-appearance rule is not adopted. | Its unbounded report/recovery dependency is replaced by explicit profile commitments. |
| `read.standard-instructions` | `read.source-language` | Instructions that have a standard encoding in the tool (for example arco, pizz., con sord., senza sord.). | Standard entries drive playback, part extraction and export. Almost no other terms have this status. |
| `read.preserve-errors` | `correct.in-place` | Every source error, including clear ones. | The transcription records what the source prints. A clear error is corrected only in the separate layer (correct.layer). |
| `stance.portable-meaning` | `stance.faithful-reading` | Only the expressly adopted normalization rules, with their declared recovery limits. | This pragmatic comparison accepts specified graphical changes while retaining the source-based textual policy. |

**Format of the version of record:** `krn`. Core **kern as defined in the Humdrum guide, plus the VHV editorial-accidental signifier declared in !!!RDF**kern and the VHV system and page break conventions. No other extension.

Extensions accepted: `fmt.editorial-accidentals`, `fmt.page-breaks`.

**Categories of source mark.** The treatment combines format evidence with explicit profile commitments. Qualified or unknown capability needs review; an associated record or facsimile is distinguished from native encoding. The editorial policy and adopted rules determine whether the material is retained, normalised or omitted.

| Category | Treatment | Derived from |
|---|---|---|
| Fingering (`fingering`) | **Unsupported** | fmt.fingering in krn: extension (omission declared). Separate **fing spine. The historical pragmatic comparison excludes encoded fingering because **fing is not among its accepted extensions; declare this omission in each project report. |

**Source types not covered:** manuscript.

**Structural precedence (all profiles):** an adopted rule that is an `exception-of` another wins over it within its scope. A rule set to OFF does not enable an exception. `refines` and `see-also` never conflict.

## Concordance with earlier codes

| Earlier code | Rule |
|---|---|
| TP1 | `stance.faithful-reading` |
| TP2 | `stance.meaning-over-appearance` |
| TP3 | `read.preserve-distinctions` |
| TP4 | `stance.judgement-stays-out` |
| TP5 | `read.consistency-by-equivalence` |
| TP6 | `read.transcribe-all-marks` |
| TP7 | `read.preserve-errors` |
| TP8 | `read.composer-led-grouping` |
| TP9 | `read.source-language` |
| TP10 | `read.standard-instructions` |
| TP11 | `read.record-source-marks` |
| TP12 | `read.ornaments-as-printed` |
| TP13 | `encode.real-objects` |
| TP14 | `encode.defaults-not-overrides` |
| TP15 | `normalise.closed-list` |
| TP15.1 | `normalise.beam-grouping` |
| TP15.2 | `normalise.rest-grouping` |
| TP15.3 | `normalise.tuplet-brackets` |
| TP15.4 | `normalise.stem-placement` |
| TP15.5 | `normalise.accidental-conventions` |
| TP15.6 | `normalise.clef` |
| TP15.7 | `normalise.terms` |
| TP15.8 | `normalise.spread-words` |
| TP15.9 | `normalise.page-geometry` |
| TP15.10 | `normalise.tremolo` |
| TP16 | `encode.layout-as-data` |
| TP17 | `declare.mark-additions` |
| TP18 | `declare.report-deviations` |
| TP19 | `declare.record-provenance` |
