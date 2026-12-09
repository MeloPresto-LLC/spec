# Format support for the rules

*Generated from `core/principles.yaml`, `formats/` and the profiles. Formats data version 2026-11, research date 2026-11-06. Do not edit by hand.*

Each rule that depends on what a format can express is linked to the relevant features. The table shows the status in each registered format and then the primary profiles' native capability. Profile commitments may instead use associated records or facsimiles; see [each profile's full contract](principles-rules.md). Status is a capability label, not a quality score. Documentation, inference and recorded conversion tests are distinct evidence (see [the formats reader](../site/formats.html) for mechanisms, conditions, test status and sources).

Profile columns show **yes** for direct capability, **conditional** for qualified capability, **yes (extension accepted)** for an accepted extension, and **unverified** when capability is unknown. **Associated** identifies an explicit sidecar or facsimile route; **omitted** identifies a declared omission. Check the mechanisms and conditions in [the formats reader](../site/formats.html); a declared condition does not establish that the actual application satisfies it. The build checks condition declarations, not their empirical truth.

**No** means the feature is not directly available or accepted as an extension under this derivation. A report or facsimile may meet the declared commitment, depending on the profile; the table does not establish conformance. The build checks that a promised native route has a direct or qualified capability, that qualified routes declare conditions, and that extension routes are accepted. It does not prove that the conditions hold in a particular application.

| Rule | Feature | KRN | MusicXML | MuseScore 4 (MSCX) | MEI | `documentary-2026-11` | `critical-2026-11` |
|---|---|---|---|---|---|---|---|
| `stance.faithful-reading` | `fmt.version-profile`: Version and dialect are part of the answer | Qualified | Direct | Qualified | Qualified | yes | conditional (conditions declared; workflow review required) |
| `stance.faithful-reading` | `fmt.exact-appearance`: Exact visual reproduction | Qualified (inferred) | Qualified | Qualified (inferred) | Qualified | associated (retained via facsimile; not native support) | associated (retained via facsimile; not native support) |
| `read.preserve-distinctions` | `fmt.phrase-slur-tie`: Ties, slurs and analytical phrases | Direct | Qualified | Qualified (inferred) | Direct | conditional (conditions declared; workflow review required) | yes |
| `read.preserve-distinctions` | `fmt.time-signature-symbol`: Common and cut time symbols versus numeric signatures | Qualified | Direct | Direct (inferred) | Direct | yes | yes |
| `read.preserve-distinctions` | `fmt.grace-timing`: Grace-note timing versus written value | Qualified | Direct | Qualified | Direct | yes | yes |
| `read.preserve-errors` | `fmt.irregular-measures`: Pickups and incomplete / overfull bars | Qualified | Direct | Direct | Direct | yes | yes |
| `read.preserve-errors` | `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `read.record-source-marks` | `fmt.editorial-accidentals`: Editorial accidentals / musica ficta | Extension | Direct | Qualified (inferred) | Direct | yes | yes |
| `read.transcribe-all-marks` | `fmt.fingering`: Printed fingering | Extension (inferred) | Direct | Direct | Direct | yes | yes |
| `read.ornaments-as-printed` | `fmt.grace-timing`: Grace-note timing versus written value | Qualified | Direct | Qualified | Direct | yes | yes |
| `read.ornaments-as-printed` | `fmt.ornament-realization`: Ornament sign versus realised notes | Qualified | Qualified (inferred) | Qualified | Qualified (inferred) | conditional (conditions not resolved in profile) | conditional (conditions declared; workflow review required) |
| `read.ambiguous-marks` | `fmt.phrase-slur-tie`: Ties, slurs and analytical phrases | Direct | Qualified | Qualified (inferred) | Direct | conditional (conditions declared; workflow review required) | yes |
| `read.ambiguous-marks` | `fmt.spanner-geometry`: Spanner endpoints, curvature and open ties | Qualified | Direct | Qualified (inferred) | Direct | yes | yes |
| `encode.real-objects` | `fmt.phrase-slur-tie`: Ties, slurs and analytical phrases | Direct | Qualified | Qualified (inferred) | Direct | conditional (conditions declared; workflow review required) | yes |
| `encode.real-objects` | `fmt.spanner-geometry`: Spanner endpoints, curvature and open ties | Qualified | Direct | Qualified (inferred) | Direct | yes | yes |
| `encode.defaults-not-overrides` | `fmt.stem-direction`: Stem direction: explicit or automatic | Direct | Direct | Direct | Direct | yes | yes |
| `encode.defaults-not-overrides` | `fmt.visual-accidental`: Printed accidental versus effective pitch | Qualified | Direct | Qualified (inferred) | Direct | yes | yes |
| `encode.layout-as-data` | `fmt.page-breaks`: Page/system breaks and spacing | Extension (inferred) | Qualified | Direct | Qualified | conditional (conditions declared; workflow review required) | conditional (conditions declared; workflow review required) |
| `normalise.beam-grouping` | `fmt.beam-geometry`: Beam grouping, feathering and cross-bar beams | Qualified | Direct | Direct | Direct | yes | yes |
| `normalise.tuplet-brackets` | `fmt.nested-tuplets`: Nested and complex tuplets | Qualified | Direct | Direct | Direct | yes | yes |
| `normalise.stem-placement` | `fmt.stem-direction`: Stem direction: explicit or automatic | Direct | Direct | Direct | Direct | yes | yes |
| `normalise.accidental-conventions` | `fmt.visual-accidental`: Printed accidental versus effective pitch | Qualified | Direct | Qualified (inferred) | Direct | yes | yes |
| `normalise.clef` | `fmt.written-sounding`: Written versus sounding pitch | Direct | Direct | Direct | Direct | yes | yes |
| `normalise.page-geometry` | `fmt.page-breaks`: Page/system breaks and spacing | Extension (inferred) | Qualified | Direct | Qualified | conditional (conditions declared; workflow review required) | conditional (conditions declared; workflow review required) |
| `declare.mark-additions` | `fmt.editorial-accidentals`: Editorial accidentals / musica ficta | Extension | Direct | Qualified (inferred) | Direct | yes | yes |
| `declare.observations` | `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `declare.record-provenance` | `fmt.metadata`: Bibliographic and source metadata | Direct | Qualified | Qualified | Direct | conditional (conditions not resolved in profile) | yes |
| `declare.record-provenance` | `fmt.source-description`: Physical source, hands and provenance | Qualified | Qualified | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `correct.layer` | `fmt.editorial-status`: Sic, interpretation and intervention | Qualified | Qualified | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `correct.layer` | `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `correct.layer` | `fmt.persistent-addresses`: Stable addresses for notes and annotations | Extension (inferred) | Qualified | Unverified (unverified) | Direct | conditional (conditions declared; workflow review required) | yes |
| `correct.record` | `fmt.editorial-status`: Sic, interpretation and intervention | Qualified | Qualified | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `correct.record` | `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `read.documentary-detail` | `fmt.visual-accidental`: Printed accidental versus effective pitch | Qualified | Direct | Qualified (inferred) | Direct | yes | yes |
| `read.documentary-detail` | `fmt.beam-geometry`: Beam grouping, feathering and cross-bar beams | Qualified | Direct | Direct | Direct | yes | yes |
| `read.documentary-detail` | `fmt.stem-direction`: Stem direction: explicit or automatic | Direct | Direct | Direct | Direct | yes | yes |
| `read.documentary-detail` | `fmt.fingering`: Printed fingering | Extension (inferred) | Direct | Direct | Direct | yes | yes |
| `read.documentary-detail` | `fmt.lyrics-underlay`: Lyrics, verses, elision and melisma | Extension | Direct | Direct | Direct | yes | yes |
| `read.documentary-detail` | `fmt.voice-dynamics`: Dynamics affecting one voice on a shared stave | Extension | Qualified | Direct | Direct | conditional (conditions declared; workflow review required) | yes |
| `read.unresolved-readings` | `fmt.certainty`: Uncertainty and confidence | Extension (inferred) | Workaround (inferred) | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `read.unresolved-readings` | `fmt.gaps-damage`: Missing, illegible and supplied material | Workaround (inferred) | Workaround (inferred) | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `read.unresolved-readings` | `fmt.phrase-slur-tie`: Ties, slurs and analytical phrases | Direct | Qualified | Qualified (inferred) | Direct | conditional (conditions declared; workflow review required) | yes |
| `read.unresolved-readings` | `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `encode.bounded-defaults` | `fmt.version-profile`: Version and dialect are part of the answer | Qualified | Direct | Qualified | Qualified | yes | conditional (conditions declared; workflow review required) |
| `encode.bounded-defaults` | `fmt.stem-direction`: Stem direction: explicit or automatic | Direct | Direct | Direct | Direct | yes | yes |
| `encode.bounded-defaults` | `fmt.visual-accidental`: Printed accidental versus effective pitch | Qualified | Direct | Qualified (inferred) | Direct | yes | yes |
| `encode.bounded-defaults` | `fmt.page-breaks`: Page/system breaks and spacing | Extension (inferred) | Qualified | Direct | Qualified | conditional (conditions declared; workflow review required) | conditional (conditions declared; workflow review required) |
| `encode.bounded-defaults` | `fmt.roundtrip`: Round-trip fidelity | Qualified | Qualified | Qualified (inferred) | Qualified (inferred) | conditional (conditions not resolved in profile) | conditional (conditions not resolved in profile) |
| `declare.fidelity-contract` | `fmt.version-profile`: Version and dialect are part of the answer | Qualified | Direct | Qualified | Qualified | yes | conditional (conditions declared; workflow review required) |
| `declare.fidelity-contract` | `fmt.source-description`: Physical source, hands and provenance | Qualified | Qualified | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `declare.fidelity-contract` | `fmt.facsimile-zones`: Link notes to manuscript image regions | Extension (inferred) | Qualified (inferred) | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `declare.fidelity-contract` | `fmt.preservation-strategy`: Choosing a preservation master | Qualified (inferred) | Qualified (inferred) | Qualified (inferred) | Qualified (inferred) | conditional (conditions not resolved in profile) | conditional (conditions not resolved in profile) |
| `declare.decision-record` | `fmt.persistent-addresses`: Stable addresses for notes and annotations | Extension (inferred) | Qualified | Unverified (unverified) | Direct | conditional (conditions declared; workflow review required) | yes |
| `declare.decision-record` | `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `declare.decision-record` | `fmt.responsibility`: Responsibility for individual interventions | Extension (inferred) | Workaround (inferred) | Workaround (inferred) | Direct | no | yes |
| `declare.decision-record` | `fmt.certainty`: Uncertainty and confidence | Extension (inferred) | Workaround (inferred) | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `edition.source-assessment` | `fmt.source-description`: Physical source, hands and provenance | Qualified | Qualified | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `edition.source-assessment` | `fmt.metadata`: Bibliographic and source metadata | Direct | Qualified | Qualified | Direct | conditional (conditions not resolved in profile) | yes |
| `edition.source-assessment` | `fmt.facsimile-zones`: Link notes to manuscript image regions | Extension (inferred) | Qualified (inferred) | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `edition.establish-text` | `fmt.critical-apparatus`: Multiple witnesses and alternative readings | Qualified | Workaround (inferred) | Workaround (inferred) | Direct | no | yes |
| `edition.establish-text` | `fmt.editorial-status`: Sic, interpretation and intervention | Qualified | Qualified | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `edition.establish-text` | `fmt.gaps-damage`: Missing, illegible and supplied material | Workaround (inferred) | Workaround (inferred) | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `edition.evidence-argument` | `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `edition.evidence-argument` | `fmt.corpus-analysis`: Corpus analysis and aligned derived features | Direct | Qualified (inferred) | Qualified (inferred) | Qualified (inferred) | conditional (conditions not resolved in profile) | associated (retained via sidecar; not native support) |
| `edition.evidence-argument` | `fmt.certainty`: Uncertainty and confidence | Extension (inferred) | Workaround (inferred) | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `edition.apparatus` | `fmt.critical-apparatus`: Multiple witnesses and alternative readings | Qualified | Workaround (inferred) | Workaround (inferred) | Direct | no | yes |
| `edition.apparatus` | `fmt.editorial-status`: Sic, interpretation and intervention | Qualified | Qualified | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `edition.apparatus` | `fmt.responsibility`: Responsibility for individual interventions | Extension (inferred) | Workaround (inferred) | Workaround (inferred) | Direct | no | yes |
| `edition.apparatus` | `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `edition.reading-view` | `fmt.edition-selection`: Producing a performable reading from an edition | Qualified | Qualified (inferred) | Qualified (inferred) | Qualified | conditional (conditions not resolved in profile) | conditional (conditions declared; workflow review required) |
| `edition.reading-view` | `fmt.linked-parts`: Linked score and instrumental parts | Qualified (inferred) | Qualified (inferred) | Direct | Qualified | conditional (conditions not resolved in profile) | conditional (conditions not resolved in profile) |
| `edition.reading-view` | `fmt.validation`: Syntax, schema and musical validation | Qualified | Qualified (inferred) | Qualified (inferred) | Qualified | conditional (conditions not resolved in profile) | associated (retained via sidecar; not native support) |
| `edition.genetic-states` | `fmt.genetic-editing`: Deletions, additions and revision layers | Extension (inferred) | Workaround (inferred) | Workaround (inferred) | Direct | no | yes |
| `edition.genetic-states` | `fmt.diplomatic-normalized`: Diplomatic versus normalized views | Qualified | Workaround (inferred) | Workaround (inferred) | Direct | no | yes |
| `edition.genetic-states` | `fmt.facsimile-zones`: Link notes to manuscript image regions | Extension (inferred) | Qualified (inferred) | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `edition.genetic-states` | `fmt.certainty`: Uncertainty and confidence | Extension (inferred) | Workaround (inferred) | Workaround (inferred) | Direct | associated (retained via sidecar; not native support) | yes |
| `edition.performance-layer` | `fmt.fingering`: Printed fingering | Extension (inferred) | Direct | Direct | Direct | yes | yes |
| `edition.performance-layer` | `fmt.ornament-realization`: Ornament sign versus realised notes | Qualified | Qualified (inferred) | Qualified | Qualified (inferred) | conditional (conditions not resolved in profile) | conditional (conditions declared; workflow review required) |
| `edition.performance-layer` | `fmt.diplomatic-normalized`: Diplomatic versus normalized views | Qualified | Workaround (inferred) | Workaround (inferred) | Direct | no | yes |
| `edition.performance-layer` | `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |
| `normalise.clef-equivalence` | `fmt.written-sounding`: Written versus sounding pitch | Direct | Direct | Direct | Direct | yes | yes |
| `normalise.clef-equivalence` | `fmt.annotations`: Machine-readable annotations and ranges | Qualified | Qualified | Workaround (inferred) | Direct | conditional (conditions not resolved in profile) | yes |

36 of 78 features are linked to at least one rule. The other 42 are context for choosing or comparing formats and carry no rule.

## Mark categories

| Category | Feature | `critical-2026-11` | `diplomatic-2026-11` | `documentary-2026-11` | `genetic-2026-11` | `openscore-2026-11` | `performing-2026-11` | `sos-2026-11` |
|---|---|---|---|---|---|---|---|---|
| `fingering` | `fmt.fingering` | transcribe | transcribe | transcribe | transcribe | transcribe | transcribe | unsupported |
