# Faithful to the End: Clear but Nuanced Rules of Thumb for "Direct" Transcription of Musical Scores

## Abstract

In projects like the OpenScore lieder and string quartets,
we have aimed first and foremost to make scores that are useful to musicians and others.
Secondarily, we have tried to limit editorial interventions:
to simply "copy sources directly".
Naturally, these two principles of "useful" and "copy" are frequently in conflict,
and the feasibility of a no-editing policy is a long-running, interesting, and recurring question.
OpenScore aims to copy a source as directly as possible,
making changes only in the case of clear errors.
This is logical enough, but it calls for more clarity on what counts as an error,
and on what counts as an acceptable divergence simply because of a change of medium,
defined by the functional limits of a format (e.g., MuseScore, MusicXML, KRN).
This paper proposes a formal framework for such decisions
and uses it to characterise two profiles in terms of that framework.
One is the OpenScore approach, broadly of light pragmatic editing for use;
the second, complementary profile sets out what extreme proximity to the source might look like.
This latter case can be useful for example in reporting the contents of source exactly,
for instance, in OMR benchmarking;
here even clear errors are deliberately preserved and recorded as observations, rather than corrected.
Together, this pair serves as examples for any project making different decisions,
while still characterising them according to the same framework.

## Introduction: On "Neutral" Transcription from Page to Digital Document

A composer sits down and writes out a composition on paper, by hand.
The piece of paper is then filed away and largely forgotten.
Much later it is recovered, and we begin to attempt a transcription into modern notation software.

Among the many markings is what appears to be a slur.
First, note the hesitation: we do not always know enough even to make such a categorical assignment.
Is it really a slur, or a different semantic marking (such as a tie),
or even nothing at all (an accidental smudge to be ignored)?
Second, assuming we settle on "slur" as a category,
most modern software quite reasonably nudges us to identify the starting and ending notes to which it is attached.
Again the manuscript leaves this ambiguous, calling for more deduction.
(And this is a real issue in many more cases than the categorical question with which we began.)
Finally, with our "slur" category and its starting and ending notes assigned,
we may or may not choose to specify the position and curve more exactly,
for example to start a little to the right of the notehead, to capture the source more exactly.

These are perhaps especially pertinent questions in the transcription of manuscript sources,
but even professionally printed and edited sources do not remove them outright.
What a mark is, what it attaches to, and how much (of) its appearance matters are all open questions.
Moreover, printed sources often introduce new questions
such as publishers' editorial norms, e.g., how to group rests in 6/8.
These may be visually clear in the source, but not so clearly "important" to the essence of the piece:
does the choice reflect an editorial house style, or compositional intent?
Should this detail be encoded, even if it opposes the destination format/app's defaults?
Stem direction provides another example, with a distinction often offered between up, down, and auto/unspecified.
If auto/unspecified gives the wrong direction, should that be overridden with a commitment?
Does it matter?
Should there be some additional conditional editing,
such that if the piece is transposed, or the clef changed,
then the stem-direction details are correspondingly dropped or changed?

These kinds of questions propagate through every symbol in every piece,
and can quickly move from a relatively peripheral position to become the whole story.
In extremely detailed editorial work of the kind seen in Beethovens Werkstatt,
it makes perfect sense to capture as much as possible, one way or another.
In more general use cases such as the OpenScore corpora, we seek a balance.
And although there are countless books on general editorial best practice
(of which Gould's _Behind Bars_ seems to be a firm favourite),
these guides tend to focus on abstract best practice, away from editorial house style and
(relatedly) the in-app, format-specific defaults
(which defaults might well be seen as their own kind of house style).

What is needed, then, is a balanced framework.
It should be robust enough to itemise rules, but flexible enough to treat them as rules "of thumb",
and to distinguish between kinds of decisions and the criteria for intervening.
In the digital age, it should also serve to define the known gap between a PDF source and a digital encoding:
which differences are presentation choices (gaps between defaults),
which are limits of the format,
which are editorial interventions to be debated, and
which are errors, to be corrected where clear, or otherwise recorded as observations?

Each project for a specific use case will take a view of the questions raised above.
That divergence only serves to enhance the motivation for creating a general framework which expresses those
priorities and (by extension) differences.
The framework, together with an inventory of what each format can express, is the primary technical goal of this repository.
This paper serves to introduce and motivate that effort.
Two positions serve to illustrate the range:
OpenScore, which copies a source relatively directly, but does correct clear errors;
and Scores of Scores, which sits at the extreme of proximity to the source,
recording what is printed, errors included, and keeping every judgement outside the transcription.

---

# Plan for the remaining sections

Overall, the framework is one set of options with several defensible settings.
The two positions explore this and recur throughout the paper.
The tables below are generated from the profiles, the rules and the formats data in the repository as it stands for reference.

## Background and related work

- Editorial and notation practice:
Gould; diplomatic versus critical editions; Beethovens Werkstatt as a _ne plus ultra_.
- What encoding formats can and cannot express
(MSCX, MusicXML, KRN, MEI):
the formats data, with evidence labels.
- Corpus and OMR ground-truth practice (KRN, OMR-NED).
- Wider standards this framework borrows from
(MEI, TEI, BCP 14, provenance and citation standards).

## Concepts

- Define: source, transcription, encoding, format, application, house style, position (a profile).
The glossary is the reference.
- Three separate axes, one per layer:
the kind of decision (does it need judgement or another source? the core and its tiers);
what the format can express (the formats data);
the strength a project assigns (the profile).
- Define "proximity to the source", "direct", "pragmatically faithful".
- At this stage, map the introduction's informal language onto the framework ... and perhaps revisit that intro ;) ...

| Introduction                 | Framework                                                                                                 |
|------------------------------|-----------------------------------------------------------------------------------------------------------|
| Neutral gap between defaults | Presentation tier: a registered normalisation (`normalise.*`)                                             |
| Neutral limit of the format  | The *unsupported* treatment, derived from the formats data                                                |
| Editorial intervention       | Editorial tier: kept out of "transcription"                                                               |
| Error                        | Kept (`read.preserve-errors`) or corrected only when clear (`correct.error-test`) and the profile permits |

## The framework

- Layers: core, formats, profile, local notes.
- Anatomy of a rule; permanent IDs in one namespace; versioning.
- The boundary test and the three tiers.
- Tensions and their explicit resolution by the profile.
- The closed list of presentation normalisations.
- The clear-error test, and its two placements (in the transcription, or in a separate layer).
- Mark categories and the *unsupported* treatment:
derived from the status of a format feature in the profile's format and the extensions the profile accepts
(a limit of the format, not a judgement).
- Describe the design; cite the repository by version and DOI.
- Box: "State as of 2026-11", generated:

<!-- BEGIN state-box -->
- Principles version 2026-12-05: 55 rules (9 stance, 12 read, 4 encode, 13 normalise, 6 declare, 4 correct, 7 edition).
- Profiles: `critical-2026-11` (primary, draft), `diplomatic-2026-11` (comparison, draft), `documentary-2026-11` (primary, draft), `genetic-2026-11` (comparison, draft), `openscore-2026-11` (comparison, draft), `performing-2026-11` (comparison, draft), `sos-2026-11` (comparison, draft).
- Local notes for `sos-2026-11`: 52.
- Formats data 2026-11: 78 features in 4 formats (312 assessments), 36 linked to a rule, 133 primary sources.
- Fixtures: 21, of which 8 are worked examples in this paper. Assessments with a recorded test: 0. Worked examples describe editorial outcomes; they do not count as executed conversion tests.
<!-- END state-box -->

## What the formats can express

The features that the worked examples use, in the four formats.
Status is a capability label, not a score, and every cell is documented, inferred or unverified.

<!-- BEGIN paper-formats -->
| Feature | KRN | MusicXML | MuseScore 4 (MSCX) | MEI |
|---|---|---|---|---|
| `fmt.phrase-slur-tie`: Ties, slurs and analytical phrases | Direct | Qualified | Qualified (inferred) | Direct |
| `fmt.spanner-geometry`: Spanner endpoints, curvature and open ties | Qualified | Direct | Qualified (inferred) | Direct |
| `fmt.beam-geometry`: Beam grouping, feathering and cross-bar beams | Qualified | Direct | Direct | Direct |
| `fmt.stem-direction`: Stem direction: explicit or automatic | Direct | Direct | Direct | Direct |
| `fmt.irregular-measures`: Pickups and incomplete / overfull bars | Qualified | Direct | Direct | Direct |
| `fmt.editorial-status`: Sic, interpretation and intervention | Qualified | Qualified | Workaround (inferred) | Direct |
| `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct |
| `fmt.fingering`: Printed fingering | Extension (inferred) | Direct | Direct | Direct |
| `fmt.critical-apparatus`: Multiple witnesses and alternative readings | Qualified | Workaround (inferred) | Workaround (inferred) | Direct |
| `fmt.source-description`: Physical source, hands and provenance | Qualified | Qualified | Workaround (inferred) | Direct |
| `fmt.responsibility`: Responsibility for individual interventions | Extension (inferred) | Workaround (inferred) | Workaround (inferred) | Direct |
| `fmt.exact-appearance`: Exact visual reproduction | Qualified (inferred) | Qualified | Qualified (inferred) | Qualified |
| `fmt.facsimile-zones`: Link notes to manuscript image regions | Extension (inferred) | Qualified (inferred) | Workaround (inferred) | Direct |
<!-- END paper-formats -->

## Two positions, one framework

One table of choices, then the reasoning behind each.
Rows come from the profile's dimensions.
The OpenScore column is a draft: it is a step towards fully formalising
[OpenScore's public-facing notes for transcribers](https://fourscoreandmore.org/scores-of-scores/notes-for-transcribers/).
Otherwise, it takes the core defaults, and the count of unconfirmed strengths is part of the table.

<!-- BEGIN two-positions -->
| Choice | Source-documentary transcription | Comprehensive critical edition |
|---|---|---|
| Purpose | Represent one identified source, including its errors and editorial marks, as closely as the named format and a declared practicable workflow permit. This is documentary in purpose, not a claim of an exact facsimile or exhaustive diplomatic transcription. | Establish the best-supported usable text for an explicitly stated work, version or historical state, while retaining a comprehensive scholarly record of its evidence and decisions. This can support an Urtext aim but does not assume that every project seeks a single final authorial text. |
| Evidence admitted | The designated source and declared notational conventions establish the transcription. Other witnesses or works can inform an observation but cannot silently replace its reading. Identify source edition or manuscript, file, pages and image versions. | Survey all relevant available witnesses within the declared scope and record inaccessible or excluded evidence. Evaluate dependence, authority and chronology. Consider relevant parallel passages, other works, contemporary practice and research as contextual evidence, with explicit reasoning and limits. |
| Interventions | Retain source errors. Permit only registered, declared representational normalisations. Record uncertainty, unsupported marks and possible corrections in linked observations. A provisional display needed by software is labelled and is not an adopted emendation. | Select readings, emend errors, supply missing material or propose conjectures where the argument supports them. Record attestation, editorial responsibility, alternatives and uncertainty. Broader critical decisions are not restricted to correct.error-test. |
| Uncertainty | Preserve ambiguity through alternatives, qualification and source locations; use a stable associated record where MusicXML cannot express it. Do not force nearest-endpoint or same-pitch heuristics to settle disputed readings. | Retain unresolved alternatives and qualify preferred readings. If practical output selects a provisional reading, label it and link to the apparatus. Stylistic plausibility and absence of corpus parallels are defeasible arguments, not proof or documentary attestation. |
| Text or view established | One source reading is the documentary object. An independently corrected or critically selected text is a separate product with its own policy and link to the source version. | Declare whether the edition presents a work, one authorized version, a particular historical state, or another editorial object. Source witnesses remain distinct from the edited reading text. Material variants and editorial decisions remain accessible even when the main score has a single readable line. |
| Destination defaults | Allow font, ordinary spacing, page geometry and equivalent rendering defaults under normalise.page-geometry. Retain specified stems, beam groups, source accidental signs, wording, fingering and source breaks as data where representable. Check the chosen exporter does not erase them. | Use declared readable engraving conventions, justified clef substitutions and routine layout defaults. Preserve or record source distinctions that bear on interpretation. Performance advice can be published in a separately profiled performing view; this critical profile does not itself adopt edition.performance-layer. Usability does not authorize unmarked additions. |
| Recovery commitment | The commitments identify native values, associated records and facsimile-only detail separately. The encoding alone does not reconstruct the page image, and a declaration of a normalisation does not reconstruct discarded values. Keep source images or stable versioned source references available. | The scholarly master preserves relevant attested and edited readings with source and responsibility links. Normalised purely visual details may require the source facsimile. A readable score is a selected view of the master and must retain links to its apparatus; neither the rendered score nor annot prose alone is the complete record. |
| Format of the version of record | MusicXML: MusicXML 4.0 score-partwise or score-timewise; no private semantic extension. The project pins application/exporter versions, support declarations and import/export settings. | MEI: MEI 5.1, MEI All customization with the required critical-apparatus, editorial, analysis and facsimile modules; project pins the distributed schema or an equivalent documented ODD. MEI Basic alone is not this binding. |
| Literature basis | [driscoll2006levels](../docs/editorial-practice.md#ref-driscoll2006levels) (adaptation); [bw2022annotated](../docs/editorial-practice.md#ref-bw2022annotated) (adaptation); [musicxml4Supports](../docs/editorial-practice.md#ref-musicxml4Supports) (documentation); [teiNormalization](../docs/editorial-practice.md#ref-teiNormalization) (comparison) | [grier1996Editing](../docs/editorial-practice.md#ref-grier1996Editing) (adaptation); [nmaEditorialPrinciples](../docs/editorial-practice.md#ref-nmaEditorialPrinciples) (adaptation); [henleUrtext](../docs/editorial-practice.md#ref-henleUrtext) (adaptation); [baerenreiterUrtext](../docs/editorial-practice.md#ref-baerenreiterUrtext) (adaptation); [mei5Scholarly](../docs/editorial-practice.md#ref-mei5Scholarly) (documentation); [mei5Annot](../docs/editorial-practice.md#ref-mei5Annot) (documentation); [mei5Metadata](../docs/editorial-practice.md#ref-mei5Metadata) (documentation) |
| Status | Draft; proposed adaptation, not an endorsement by cited projects | Draft; proposed adaptation, not an endorsement by cited projects |
<!-- END two-positions -->

The other profiles in the project are comparison profiles: distinct purposes or trade-offs under the same framework, not a ranking.

<!-- BEGIN comparison-profiles -->
| Comparison profile | Distinct purpose or trade-off | Format | Literature basis |
|---|---|---|---|
| `diplomatic-2026-11` | A proposed maximal-detail documentary comparison: retain specified graphical and documentary distinctions with close facsimile correspondence, without treating interpretation as avoidable. | `mei` | [driscoll2006levels](../docs/editorial-practice.md#ref-driscoll2006levels); [bw2023diplomatic](../docs/editorial-practice.md#ref-bw2023diplomatic); [bw2022annotated](../docs/editorial-practice.md#ref-bw2022annotated); [mei5Facsimiles](../docs/editorial-practice.md#ref-mei5Facsimiles) |
| `genetic-2026-11` | A proposed genetic edition preserving revision evidence and distinct text states, with aligned documentary and cleartext views. | `mei` | [bwGenetic](../docs/editorial-practice.md#ref-bwGenetic); [bw2022cleartext](../docs/editorial-practice.md#ref-bw2022cleartext); [bw2022annotated](../docs/editorial-practice.md#ref-bw2022annotated); [mei5Scholarly](../docs/editorial-practice.md#ref-mei5Scholarly) |
| `openscore-2026-11` | A migrated comparison preserving the earlier pragmatic normalization policy and narrow source-internal correction regime; this is a draft design, not an endorsed current project policy. | `musescore` | [teiNormalization](../docs/editorial-practice.md#ref-teiNormalization); [driscoll2006levels](../docs/editorial-practice.md#ref-driscoll2006levels); [openscoreQuartets2023](../docs/editorial-practice.md#ref-openscoreQuartets2023) |
| `performing-2026-11` | A proposed performing version with separable and attributed guidance, preserving access to the named underlying source or critical text. | `musescore` | [henleUrtext](../docs/editorial-practice.md#ref-henleUrtext); [ballinLieder](../docs/editorial-practice.md#ref-ballinLieder); [musescoreMusicXML](../docs/editorial-practice.md#ref-musescoreMusicXML) |
| `sos-2026-11` | A migrated comparison preserving the earlier pragmatic normalization policy and narrow source-internal correction regime; this is a draft design, not an endorsed current project policy. | `krn` | [teiNormalization](../docs/editorial-practice.md#ref-teiNormalization); [driscoll2006levels](../docs/editorial-practice.md#ref-driscoll2006levels); [bw2022annotated](../docs/editorial-practice.md#ref-bw2022annotated) |
<!-- END comparison-profiles -->

## Worked examples

Expand on the introduction's examples and the solutions in the two respective positions.
For each, give the tier or treatment and what is reported.
The table is generated from the fixtures; each example is also a test fixture for the formats.

<!-- BEGIN worked-examples -->
| Example | Rules | Source-documentary transcription | Comprehensive critical edition |
|---|---|---|---|
| A curve that may be a slur, a tie or a smudge (`fx.slur-ambiguity`) | `read.unresolved-readings`, `declare.decision-record`, `edition.evidence-argument`, `edition.apparatus` | Encode an established source reading; otherwise record alternatives and the source location in the associated record (`read.unresolved-readings`). Any provisional object is identified as provisional. Equal pitches alone do not settle tie versus slur. | Assess source conventions, witnesses and relevant context; encode the preferred reading only with its rationale and uncertainty. Keep alternatives as appropriate in the apparatus, with linked annotation (`edition.evidence-argument`, `edition.apparatus`). |
| Beaming in 6/8: composer-led or house style (`fx.beaming-6-8`) | `read.documentary-detail`, `encode.bounded-defaults`, `normalise.profile-policy`, `edition.establish-text` | Retain the source grouping where the named encoding supports it (`read.documentary-detail`). A rendering default may change geometry only within the declared policy; suspected musical significance is preserved or recorded for review. | Assess the grouping as evidence. Preserve a meaningful distinction; a change to beam grouping is an explicit editorial decision with its rationale in the apparatus, not an automatic metrical default (`edition.establish-text`, `normalise.profile-policy`). |
| Stem direction: default or override (`fx.stem-direction`) | `read.documentary-detail`, `encode.bounded-defaults`, `edition.reading-view` | Preserve source directions within the feature commitment; use only the declared, bounded defaults (`encode.bounded-defaults`). Retain or flag directions that distinguish voices, grouping or another substantive reading. | Establish voice and notation decisions from the evidence, and use a declared presentation policy for the reading view. A default must not silently change voice ownership or obscure an editorial intervention (`edition.reading-view`). |
| A bar that does not add up (`fx.bar-does-not-add-up`) | `read.preserve-errors`, `declare.decision-record`, `edition.establish-text`, `edition.apparatus` | Keep the durations and irregular measure as sourced; record the problem and any necessary encoding workaround. A suggested correction stays outside the documentary text (`read.documentary-detail`, `declare.decision-record`). | Evaluate the sources and context; correct when the argument warrants it, or retain the unresolved reading. Encode the original, intervention, responsibility and rationale. A conjecture is labelled as such, not presented as witness testimony (`edition.evidence-argument`, `edition.apparatus`). |
| Printed fingering (`fx.fingering`) | `read.documentary-detail`, `read.record-source-marks`, `edition.apparatus`, `edition.reading-view` | Retain printed fingering in MusicXML technical notation and identify the source. It remains source evidence even if the source edition calls it editorial (`read.documentary-detail`). | Record source fingering and its attribution; distinguish it from any newly supplied performance aid. A usable view may filter such material under a declared policy while keeping the underlying record available (`edition.apparatus`, `edition.reading-view`). |
| Two sources disagree on a note (`fx.conflicting-witnesses`) | `read.documentary-detail`, `edition.source-assessment`, `edition.establish-text`, `edition.apparatus` | Retain the note in the named source. Another witness can prompt an observation, but does not replace that source reading. A transcription of the other witness is a separate source record. | Assess the relationship and authority of the witnesses, select or leave open the reading, and link the alternatives to their actual sources in the MEI apparatus. Explain the choice; majority agreement alone is not decisive. |
| Hypothetical claim that Mozart never writes this in other quartets (`fx.contextual-evidence`) | `edition.source-assessment`, `edition.evidence-argument`, `edition.apparatus`, `declare.decision-record` | Keep the source reading. The stylistic concern may be linked as an observation, with the source and the argument kept distinct; it does not license a replacement in the documentary text. | Evaluate the specified corpus and counterexamples alongside the direct sources. An absence in that corpus changes the weight of an argument, not the status of a conjecture as source evidence. Record the rationale in annot and the reading or conjecture structurally where appropriate. |
| A source detail the named destination cannot represent (`fx.unencoded-detail`) | `declare.fidelity-contract`, `declare.decision-record`, `read.unresolved-readings` | Record the detail and source location in the declared associated record or linked image. State what MusicXML retains and what must be consulted in the source. A change of format requires reviewing this commitment. | Preserve the evidential detail through linked facsimile and annotation, and explain its bearing on the established text. The reading view may simplify appearance while the edition retains the evidence. |
<!-- END worked-examples -->

- The slur: a reading ambiguity (category, attachment and geometry are three separate levels).
- 6/8 beaming: composer-led versus house style.
- Stem direction: default versus override.
- A bar that does not add up: where the two positions diverge, and why "clear" is a matter of degree.
- Fingering: a format limit, derived rather than asserted.

Musical examples (images) would be useful here.

## Implementation

- The layers as data; validation, including the links between layers; generated documents and reports; provenance.
- Keep short.
- An illustration e.g., build catching a Note that cites a renamed rule, or a fixture whose expected treatment disagrees with the derivation.

## Evaluation

- Apply both profiles to the same excerpts; categorise where they differ
(cf [editorial notes PoC](https://fourscoreandmore.org/openscore/stringquartets/editorial)).
- Classify historical OpenScore reviewer comments against the rules to test coverage and consistency.
- Run the fixtures in the formats data, so that cells move from documented to tested.
- Optionally: inter-transcriber agreement on tiering and on the clear-error test.
- MG Mozart example and wider robust contextual evidence.

## Discussion

- "Clear error" as a matter of degree: the two conditions of the test, and what each excludes.
- What "in doubt, preserve" shifts onto downstream users.
- How format limits move over time: a changed cell changes a derived treatment in a new pinned version.
- Thesis to test: the OpenScore output can be derived from the extreme-proximity record plus a corrections layer, making the two positions layered rather than rivals.
The formats data bounds the thesis: the derivation holds only for what the target format can express, and the editorial-status and annotation rows show where it would lose information.
- Where usefulness lives (presentation and meaning over appearance); answer the abstract's first aim explicitly.

## Conclusion, Outlook, and Future work

- The corrections layer and the downstream editorial layer;
- uncovered topics;
- further profiles;
- other source types.

## Supplementary material

- A tagged release with a DOI;
- the rules table;
- a profile skeleton;
- the formats data and fixtures.
