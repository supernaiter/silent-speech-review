# Evaluator: a language model separate from the writer

Review: speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only (revision of 2026-12-10). Date: 2026-12-10.
Sources checked: target text (arXiv 2602.01879v1, ICASSP 2025 paper), notes.json, the three topic audits, Diff-ETS, DiffV2S and Scheck dissertation source text, TAP-ETS source text, GETS and SVA notes, DOI records for all nine references.

Findings: 19 (high 7, medium 6, low 6).

## Checked and correct

- DOI 10.1109/ICASSP49660.2025.10890579 resolves to this paper (Lee, Oh, Lee; ICASSP 2025, pp. 1-5); record created 2025-03-12, so first public 2025-03 holds. arXiv v1 (2026-02-02) states "This paper was presented at ICASSP 2025."
- Labels: DiffMV-ETS (Interspeech 2025, 2025-08) [concurrent]; GETS and SVA (Interspeech 2026), Scheck dissertation (submitted 2025-12-11, defended 2026-01-30, DOI 2026) [later]. Correct.
- Reference DOIs, authors and venues verified: Sheng 2023 ICASSP (10.1109/ICASSP49357.2023.10096464), DiffV2S ICCV 2023 (10.1109/ICCV51070.2023.00718, pp. 7778-7787), Diff-ETS EMBC 2024 (10.1109/EMBC53108.2024.10781553, six authors as listed), DiffMV-ETS, GETS, SVA, Gaddy and Klein 2021, dissertation (DataCite record, SuUB Bremen).
- Scheck dissertation quote "rely on acoustic reference audio to specify the synthesis voice" is exact (Sec. 5.3 Future Work, line break between "synthesis" and "voice").
- Table I values (Base 16.98/40.12/9.96/26.14; Flatten 17.48/38.91/13.28/24.28) and arithmetic: 3.0% relative silent WER gain, +33% voiced CER, Global F0 15%/18% vs 1%/3% below random, 0.0136 margin, 8.91-point gap.
- Gates rerun read-only: check_review 0 FAIL, 0 WARN, body 6,751 characters; verify_quotes 0 missing. No Japanese, no pipeline vocabulary or internal tag names before the Appendix in the .md, no slot codes in `short`, `matched` null for unaudited slots, all State of the art cells "–", no "single run".
- Counterexample hunt for the standing (EMG voicing with an unseen target voice set without that voice's audio, before 2025-03): none found. SU-ETS 2023 (target ref [5]) and DiffMV-ETS use reference audio; del Blanco 2026 (arxiv-2606.09667, Sec. E) uses surrogate laryngeal voices with their audio. "First of its kind" in EMG survives.

## Findings

### 1. High - M08 `ahead` should be `standard`
- Location: Verdict sentence 2; M08 section last paragraph; slots.json M08; extra.json verdicts.
- Evidence: rules.txt: "published reviews count precedents from any signal when deciding novelty — follow that, or justify a narrower boundary explicitly." The review's own M08 population is cross-signal (inclusion rule: EMG, video, ultrasound, articulography, neural) and it counts 23 face-image studies. The same capability (speech from a silent articulatory signal in a voice set from the face, with no audio of that voice) was shown in 2023 by [4] ("no reference speech of unseen speakers is necessary any more", Sec. 2) and [5]. The face-to-speaker-embedding and face-to-global-pitch modules are taken from the authors' own 2024 face-based voice conversion ("as in [7]", §III-A; "similar to [7]", §III-A1). The stated justification ("target audio is what a speaker who lost the voice lacks") applies equally to the lip-to-speech precedents, so it does not justify an EMG-only boundary. rules.txt also requires a stated form of repetition for a single-participant `ahead`; none is stated. The published version had `standard` with "only the transfer to EMG is new".
- Fix: set M08 to `standard`; keep "first for EMG" as the system-level standing (already `first of its kind`) and say in one sentence that the component is the cross-signal design transferred to EMG. Update Verdict sentence 2, slots note, extra.json.

### 2. High - Invented quotation
- Location: "Where the claims outrun the evidence", bullet 1: "Facial cues beyond gender" (§IV-C2).
- Evidence: the phrase does not occur in the paper. §IV-C2 says "beyond simple gender information from the face"; the pitch statement is §IV-C3: "the model is not merely utilizing gender information for global pitch estimation".
- Fix: quote "beyond simple gender information from the face" (§IV-C2) for timbre and cite §IV-C3 for pitch.

### 3. High - Relative change wrong
- Location: M12, State of the art: "30.0% WER ... 30% better relative than the target's face-voiced 38.91%<!--calc-->".
- Evidence: (38.91 − 30.0) / 38.91 = 22.9%. 30% is the target's excess over 30.0 ((38.91 − 30.0) / 30.0 = 29.7%), not a reduction.
- Fix: "23% lower than the target's 38.91%" or "the target's WER is 30% higher".

### 4. High - Standing anchor is not the best or closest prior
- Location: Verdict sentence 1; verdict.json `standing.prior_best`; M12 State of the art.
- Evidence: 30.0% is Diff-ETS's own retraining of the Gaddy and Klein encoder (Diff-ETS Sec. III-B: "The encoder is pre-trained on the EMG database for 100 epochs"), not "the published Gaddy and Klein encoder". Under the same Whisper-medium protocol on the 98-sample silent test, the same architecture is listed at 25.74% (GETS Table 1, notes n8), 25.12% (TAP-ETS Table 1) and 26.75 ± 0.99 over 10 seeds (SVA, n14). The closest prior system is SU-ETS 2023 (target ref [5]): multi-speaker EMG voicing in other voices from reference audio, and the source of the Whisper medium.en protocol the target follows (§IV-B1: "Similar to [5], we used the Whisper ... 'medium.en' model"); GETS lists it at 26.29% (n11). If 25.74 and 26.29 come from the 2023 SU-ETS paper, the best prior is about 26%, not 30.0%. This is unverified here because SU-ETS 2023 has no source text in the collection. The Verdict also sets 38.91 "against" an own-voice number while the `basis` says the two are not comparable.
- Fix: check SU-ETS 2023's own Whisper table. Name SU-ETS (reference-audio voices, prior) as the comparison, with its value and condition. Call the own-voice figure a reference point, not a competing result, and say "Diff-ETS's retrained Gaddy and Klein encoder".

### 5. High - Counted populations are unfiltered keyword-match sets over all years
- Location: M08 Usual approach ("Of 93 studies that synthesize speech from non-acoustic signals with a controllable voice"); M02 Usual approach ("54 synthesis studies"); M12 Usual approach ("16 Gaddy silent-voicing studies"); Appendix; slots `matched`.
- Evidence: the audits have no include/exclude decision (`confirmed_unique` 0, `population_unique` null). The M08 candidates include whisper-to-normal conversion (arxiv-2603.04296, arxiv-2603.08046), which its own inclusion rule excludes, plus EEG speaker verification (arxiv-2604.20229), a perception study (isca-gaudrain09), throat-microphone enhancement (arxiv-2508.02974), cochlear-implant coding (arxiv-2508.13576) and EMG speaker-ID classification (isca-diener20). The `speaker_label` regex ("speaker (id|label|...)") also matches speaker identification. The M02 set includes reviews (pmc-12460843, ib24-neural2speech), a perception study (isca-wang25w), an ASR-intelligibility paper and speech translation. The M12 set includes a Mandarin corpus (pmc-9312762), a text-output LLM study (arxiv-2509.04507), articulatory-feature prediction (arxiv-2505.13814), speech-to-EMG (STE-GAN) and the laryngectomy corpus, all excluded by its rule. None of the counts is restricted to work before 2025-03. For example, most of the 9 Whisper studies date from 2025-2026, and at the target's time Gaddy-corpus work mostly scored with DeepSpeech.
- Fix: record an include/exclude decision per candidate. Recount within the rule at 2025-03 (rules.txt: "never with all-years counts") and give denominators. Otherwise call the numbers "mention counts" in plain words and stop describing them as studies with a design.

### 6. High - Absence and novelty claims without the full-text step; same-group prior not named
- Location: Verdict ("first system ... (Appendix)", "still the only such EMG system (Appendix)"); Appendix M08 ("no earlier EMG study matches").
- Evidence: the M08 audit has `fulltext_pattern` null and an empty `recall_sample`. rules.txt requires "the full-text step in its usual form (fulltext_pattern, recall sample) over the whole wiki" for absence claims, and requires naming the authors' own earlier designs and priors from the target's reference list that are missing from the collection. The target's refs [7] (Lee, Oh, Hwang, Lee, "Hear your face", Interspeech 2024: face to speaker embedding and global pitch), [6] (Sheng et al., ACM MM 2023, face-driven zero-shot voice conversion), [14] (Lu et al., ACM MM 2021) and [13] (Face2Speech 2020) are not named, apart from a section pointer for [13]. plan.json M03 shows the writer knew the "Hear Your Face lineage".
- Fix: run the full-text pattern with a recall sample over the whole collection. Name "Hear your face" (Interspeech 2024, target ref [7], same group) as the design source of the M08 modules, labelled as cited by the target. Bound the "only" claim to what the search can match.

### 7. High - "Pitch disentanglement remains unsupported" overreaches and contradicts the review's own numbers
- Location: Verdict last sentence; M02 paragraph ("so the Abstract's ... is unsupported").
- Evidence: the review itself credits Flatten with Global F0 errors 15%/18% below a random same-gender voice, against 1%/3% for Base (Table III). Voiced Local F0 deviation falls from 20.52 to 17.39 (Table III). That comparison is against the paired voiced audio, so the nearest-interpolation critique does not reach it, and the review leaves it out. The authors report p < 0.05 paired t-tests for silent WER, similarity, Local F0 and Global F0 (§IV-C1-3). The review is right that no probe shows pitch removed from the embedding. Also, flattening is applied "in both the face-based conversion network and the EMG-based content estimation network" (§III-A4), so Base vs Flatten changes two networks, not only the training target. That confound is the real reason the M02 credit is unclear.
- Fix: say that the pitch effect is shown indirectly (Global F0, voiced Local F0, p < 0.05) but is not isolated: no embedding probe, and both networks change at once. Report the authors' significance tests before criticising them, and drop "unsupported".

### 8. Medium - Wrong location for the label-matched claim
- Location: M02: "Base and Flatten share data and phoneme labels (Table I)."
- Evidence: Table I holds only error rates. The support is §IV-C ("The Base model refers to the proposed framework without the pitch-flattening module") and §III-A2 (phoneme classification loss). §III-A4 shows the two variants differ in both networks (see 7).
- Fix: cite §IV-C and §III-A2, and add that the variants differ in both networks.

### 9. Medium - M12 `not reported`: justified for n_test and seeds; the named conclusion is missing
- Location: M12 section; slots M12.
- Evidence: `not reported` fits n_test (absolute value unstated, §IV-A3 gives only "40 times ... n_test") and training seeds. `behind` for the missing external baseline would need at least 3 earlier comparable studies with the best read. Only [8] and [2] are named; SU-ETS 2023 (target ref [5]) would make three, but it was not read. Rule 10 requires M12 to undo a named conclusion. The section names none, although §V ("the ability to generate comprehensible speech") and §VI ("achieves comprehensive speech quality") are the conclusions an external baseline would test.
- Fix: keep `not reported`. Quote §V or §VI as the conclusion left untested. Restate the usual approach at 2025-03 (see 5).

### 10. Medium - Three different "usual approaches" for M02
- Location: M02 text (mel targets 36 of 54); 13-components table "Mel targets (36)"; extra.json and <slug>.json `usual_approach.design` "supervision_kind=paired_audio", 11 of 22.
- Evidence: in a population defined by self-supervised targets, the Appendix's own count gives self-supervised units 53 of 54. By that count the target's ContentVec choice is the usual one, and the table's "Mel targets (36)" is the second-largest count. The 4 "pitch removed or perturbed" matches are not named, so the M02 novelty of flattening is not checked against them. Example: V2SFlow (arxiv-2411.19486, 2024-11, [concurrent]) separates pitch in video-to-speech.
- Fix: use one usual design across text, table and JSON. Name the 4 pitch-removal studies with dates.

### 11. Medium - Standing wording broader than the design
- Location: Verdict sentence 1; `short`; `standing.task`.
- Evidence: "voice silent EMG in a voice chosen without any audio of the speaker" would also cover EMG-to-text-to-speech systems with a stock voice. One example may be AlterEgo (2018); that example is unverified. The new part is direct synthesis in an unseen target voice predicted from a face image.
- Fix: "first EMG-to-speech system whose output voice is predicted from a face image of an unseen speaker, with no audio of that speaker".

### 12. Medium - Spot check of the hand-filled claims.md rows
- Row 1: entries support 38.91, Whisper medium.en, 30.0 and 11.89. "published ... encoder" is not supported; it is Diff-ETS's retrained encoder (see 4).
- Row 4: the tally supports 48/23/23. "every other face-image study takes video as content input" has no quote; extra.json only asserts it.
- Row 6: quote shows 3.91 and 0.625. The 0.770 audio-embedding value (n31) and "unseen" (n29) are missing from the quote. Insufficient quote, not wrong.
- Row 8: n1 ("This work 42.2") and n47 (split) do not support "reproduce the recorded speaker". Insufficient quote.
- Row 10: 0.5521 is not in the truncated quote and is not in Table II (see 13). Insufficient quote.
- Row 13: correct.
- Row 24: the "quote" ("98 test utterances (Sec. 4.1 of the later study); n_test unstated in the target") is a paraphrase plus a process note, not source text. The source text in n45 is "The 98 test samples were used for evaluation".
- Machine-filled rows 11, 15, 25, 26, 30, 31, 32 and 35 point to unrelated table rows: the Appendix counts are mapped to Table I-III quotes.
- Fix: correct rows 1, 4, 6, 8, 10 and 24; map the Appendix rows to "tally".

### 13. Low - Locations
- Location: M08 "0.5657 against 0.5521 ... (Table II)"; claims bullet 1 "(§IV-C2)" for the pitch claim.
- Evidence: 0.5521 is in the §IV-C2 text, not Table II. The pitch-beyond-gender statement is §IV-C3.
- Fix: cite "Table II; §IV-C2" and "§IV-C3".

### 14. Low - Compared numbers without condition
- Location: M08: "EER of 36.72% from the face against 26.57% from reference audio."
- Evidence: n21 and n22 give the condition: GRID, 13 unseen speakers.
- Fix: add "(GRID, 13 unseen speakers)".

### 15. Medium - JSON fields carry internal tags, banned wording or wrong values
- `<slug>.json` and extra.json: `usual_approach.design` "supervision_kind=paired_audio" (internal tag names). `note` "full-text pattern counts over ..." in M08 and M12 (a "full text" variant). The M08 design label "speaker label or reference-audio speaker embedding" does not match the text, where 48 is speaker label only.
- extra.json M08 `state_of_the_art.metric` "MOS voice matching to the face": wrong. DiffV2S voice matching "determines how well the results ... matches the voice of the target speaker" (Sec. 5.1.2), and its embedding comes from lip-centred video, not a face image.
- extra.json `verification_status.face_tts` ("... is not among the named works; the review dates the design by ...") and `comparability` ("... is assumed") are process notes.
- plan.json key "inherited" (banned word). row.json `review_basis` and `evidence_kind` "full_text" (schema value; rename if the schema allows). row.json `canon_before` typo "persons".
- Fix: replace each value as above.

### 16. Low - Audit inconsistencies
- M08 audit `read_fulltext` gives DiffMV-ETS role "prior" although it is [concurrent], and `tally.read_prior` lists it as prior. The dissertation [7], listed as read in the Appendix and in extra.json, is not in the audit's `read_fulltext`.
- Fix: role "concurrent"; add the dissertation entry (append-only keys).

### 17. Low - M08 state of the art not refreshed
- Location: M08 State of the art (DiffV2S 2023).
- Evidence: the audit's candidates include later face- or video-voice systems that were not compared: arxiv-2503.16956 "From Faces to Voices" (2025), arxiv-2503.05223 DiVISe (2025), LipSody (2026) and MuteSwap (2025). DiffV2S's vision-only embedding scores 0.625 similarity against 0.608 with no speaker embedding (Table 4). That margin is worth stating because it shows how little a visual embedding adds.
- Fix: check the later candidates for a better matched voice-similarity result, or state that DiffV2S remains the best on its measure. Add the 0.608 row.

### 18. Low - Split assumed in one place, questioned in another
- Location: M02 "Seed variation on the 98-utterance split"; Questions "is it the 98-utterance split?"
- Fix: "if the target used the 98-utterance split, ...".

### 19. Low - Bibliography field
- Location: .bib `scheck2026personalizing` `school = {Dissertation, University of Bremen}`.
- Fix: `school = {University of Bremen}`. Adding pages is optional: DiffV2S 7778-7787, Diff-ETS 1-4, DiffMV-ETS 5573-5577, GETS 5414-5418, SVA 5419-5423.

## Required fixes in order of impact
1 (M08 to standard), 4 (standing anchor), 2 (invented quote), 3 (arithmetic), 7 (disentanglement position and two-network confound), 6 (full-text step and same-group prior), 5 (populations), then 9, 10, 11, 12 and 15.

Scores: procedure 5/10, final text 6/10.
