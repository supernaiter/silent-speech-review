# Evaluator: a language model separate from the writer

Review: towards-closed-loop-speech-synthesis-from-stereotactic-eeg-a-unit-selection-approach (Angrick et al., ICASSP 2022, doi:10.1109/icassp43922.2022.9747300). Date: 2026-12-07.

Sources checked: target source text (repository copy of the version of record; title, authors, pages and DOI match the target, so the version check passes), notes.json, the four audits, slots/verdict/extra/row JSON, References, and the source text of [2] Herff 2019, [3] Angrick 2021, [5] Wilson 2020, [7] Chen 2025, [8] Angrick EMBC 2021, [9] Kohler 2021, [11] Wairagkar 2025, [14] Roussel 2020, [15] Angrick 2020, and the Verwoert 2022 dataset paper (pmc-9307753-spproddata / doi-10.1038-s41597-022-01542-9). DOIs were checked on Crossref (16) and DataCite (Chakrabarti dissertation).

Totals: 2 high, 6 medium, 9 low (17 findings).

---

## 1. HIGH: the rebuttal of the abstract's "unclear" claim misreads [3]

- Location: "Where the claims outrun the evidence", bullet 1 ("the group's sEEG synthesis had shown it [3]").
- Evidence: the abstract says it was unclear "whether similar reconstruction is feasible from deeper brain structures". Here "similar" refers to the intelligible cortical reconstructions just described. [3] does not show that. Its abstract says "The decoding models rely predominately on frontal" activity and "While reconstructed audio is not yet intelligible". Its Results also say "Electrode contacts in the anterior insular (deeper contacts of beige) were not selected for the decoding" and "Limited activations were also observed in the superior temporal sulcus (red) and hippocampal contact". So [3] decoded from sEEG shafts, but mainly from cortical contacts, and its audio was not intelligible. The open question still stood. The stronger point is already in the bullet's second sentence: there are no contact locations (Sec. 2.1), so this paper cannot answer the question either.
- Fix: replace the first clause with: "[3] decoded from sEEG but relied 'predominately on frontal' contacts, with audio 'not yet intelligible', so the question was open; this paper gives no contact locations or per-site results (Sec. 2.1), so it stays open." Add a notes entry for the [3] quote. The net length is about the same.

## 2. HIGH: the concurrent same-group CNN result on what look like the same five patients is left out, but it bears directly on M06

- Location: M06 "unit selection on sEEG" (the "no LDA or regression baseline" sentence and the "Two [concurrent] same-group sEEG papers" sentence), and Questions bullet 3.
- Evidence: [8] (EMBC 2021, [concurrent]) uses "open-loop recordings from 5 patients", who "read aloud 100 short utterances randomly drawn from the Mozilla Common Voice Dutch corpus [16], resulting in 8:20 min to 20:00 min of speech data". The target gives the same task and the same duration range (Sec. 2.1). [8] reports per-patient means of "r1 = 0.43 (±0.10), r2 = 0.71 (±0.16), r3 = 0.66 (±0.13), r4 = 0.67 (±0.16), r5 = 0.80 (±0.10)". The target reports 0.41, 0.64, 0.53, 0.50 and 0.62 (Sec. 3.1). Patient for patient, unit selection is lower in all five. The two papers do not use the same spectral representation: [8] uses 40 mel coefficients, and the target averages over time-frequency bins. The review now says only that [8] "ran regression decoders". It then leaves "how do the two decoders compare on them?" as a question, although the read text half-answers it.
- Fix: add one sentence to the M06 unit-selection section: "On what appear to be the same five patients (same task and 8:20-20:00 min, inference), the [concurrent] shaft CNN reports 0.43 to 0.80, above unit selection for each patient, with a mel rather than time-frequency representation [8]." Add notes entries for [8]'s numbers. Shorten Question 3 to "Are the five patients those of [8]?" To save space, delete the "108,000 training units" sentence (finding 13).

## 3. MEDIUM: the correlation comparison with Chen 2025 claims a direction the protocols cannot support

- Location: M06 unit selection, "with sentences against 50 words, only the gap's direction holds".
- Evidence: the target correlates per-trial time-frequency representations and averages over bins (Sec. 3.1). Chen reports mel-spectrogram PCC on 50 words. The group's own numbers show that correlation does not rank systems across protocols. Herff 2019 [2], the method's origin, averaged r = 0.246 (best 0.574; notes c8), yet listeners identified its words at 66.1%. The group's sEEG LDA [3] reached "an average correlation of 0.62 ± 0.15 across all spectral bins" on overt words, with audio that was "not yet intelligible". The target's 0.41 to 0.64 is above Herff's ECoG average, while its audio is unintelligible. Rule: do not compare numbers from different protocols as if they were like-for-like.
- Fix: replace "with sentences against 50 words, only the gap's direction holds" with "the protocols differ (sentences, per-trial time-frequency correlation, against 50 words and mel PCC), and the 2019 unit selection was identifiable at r = 0.246 [2], so correlation does not rank these systems." Add a notes entry for [3]'s 0.62 if it is cited.

## 4. MEDIUM: the M12 "behind" verdict conflicts with the table and blames the authors for a caveat they state themselves

- Location: Verdict sentence 4; M12 section ("the target says its audio 'sounds very natural' and 'is not intelligible' ... and measures neither"); the slots.json M12 row.
- Evidence: (a) The table gives the usual approach as "No intelligibility test (of 11 prior) (pattern match 5)". That is the target's own design, yet the verdict is "behind". The text's yardstick is "best comparable work", which the rule allows, but the table row reads as a contradiction (a frequent-errors item). The verdict should say in one clause why the 4 assessing studies outweigh the 5 that did not. (b) "Not intelligible" is the authors' own concession (Sec. 3.1; also Sec. 4, "not yet intelligible"). Listing it beside "very natural" as something said "without a test" presents the authors' caveat as the reviewer's finding. The claim without measurement is "very natural". (c) The only sEEG prior, [3], explained why it used correlation instead of STOI: "certain trials might not satisfy the assumption of 400 ms of consecutive speech". That reason does not carry over to the target's sentence-length utterances, and it is the strongest argument that the target should have reported STOI.
- Fix: rewrite as follows: "The authors concede the output is not intelligible (Sec. 3.1, 4), but 'very natural' rests on no listening test, and no STOI is reported, although the sentence-length trials meet the 400-ms condition that led [3] to skip it." In the slots note, add: "behind the best comparable work (4 of 9 classified prior assessed intelligibility, all with ECoG)". The rule is met (4 of at least 3, Herff 2019 read and named), but the text should say how it is met. Add a notes entry for [3]'s 400-ms quote.

## 5. MEDIUM: the contamination criticism leaves out same-group [concurrent] tests with the same recording setup and overstates Roussel

- Location: M12 section, last sentence; "Where the claims outrun" bullet 2.
- Evidence: Kohler 2021 [9] (same group, [concurrent], laptop built-in microphone at 48 kHz) says: "We tested our data for acoustic contamination using the approach by Roussel et. al" (notes c70). The review cites [9] only as a regression decoder, and contamination appears only in its reference annotation. The group's [concurrent] sEEG dataset paper (Verwoert et al. 2022, bioRxiv 2022-04, Sci Data 2022-07; same "onboard microphone of the recording notebook (HP Probook)") ran Roussel's test and reports "We do not find any significant correlations (p > 0.01) on the diagonal of the contamination matrix for any of the participants". Both are concurrent, so neither is a prior or a missed citation. Fairness still requires saying that the group's concurrent work with this setup tested for contamination and found none, while the target did not test. Roussel's own wording is "Not all but several datasets ... showed significant evidence of acoustic contamination" (notes c30). "Roussel et al. found it" reads as universal.
- Fix: in M12, change to "Roussel et al. found it in several datasets, 'within the high-gamma band and above' [14]". Add: "The group's [concurrent] sEEG work with the same notebook microphone ran that test [9]; this paper does not." Add notes entries.

## 6. MEDIUM: the Verdict links contamination to the deep-structure conclusion, but the two are separate issues

- Location: Verdict, last sentence ("...with no contamination control (Sec. 2.1-2.2), so they do not yet show decoding from deep structures"); the same sentence in verdict.json position and in the row's expert_take_long.
- Evidence: missing contamination control bears on whether the correlations reflect neural decoding at all. What blocks the deep-structure conclusion is the missing contact locations and per-site results (notes t61, Sec. 2.1). As written, the reader takes contamination to be the reason.
- Fix: "...carry no contamination control, and with no contact locations (Sec. 2.1) they cannot be assigned to deep structures." The length does not change.

## 7. MEDIUM: the "about 10% lower" timing comparison is not like-for-like

- Location: M06 streamed section ("The target's 6.565 ms is about 10% lower ..."); Verdict ("7.331 ms per 10-ms frame (Appendix)").
- Evidence: [3] Table 1 includes Griffin-Lim (1.652 ms) and dequantization (0.612 ms). It was measured on "the research laptop" (Windows 7; no CPU given). The target ran on an i5-6600 machine with 16 GB (Sec. 3.2). Front-end nodes with the same function differ several-fold: High-Gamma 0.773 vs 0.154 ms, and noise filtering 0.766 vs 0.282 ms. This points to a different machine or channel count, not a faster decoder. The 10% gap is therefore not evidence about the method. Also, 7.331 comes from [3] Table 1, not from the Appendix.
- Fix: delete "The target's 6.565 ms is about 10% lower, and" and start with "Unit selection takes 4.209 ms, about 64% of the 6.565 ms (inference, Table 1), on a different machine from [3]". In the Verdict, change "(Appendix)" after 7.331 to "[3]". This saves about 60 characters.

## 8. MEDIUM: banned process wording in the Appendix and in published JSON values

- Location: Appendix, opening paragraph: "Drawn from the pattern-match keys of the four reused tables and a title and slot-record search, every candidate decided" and "designs classified from the text of 9 and from title and metadata for 2". The audits' `target_time_population_*` → `tier` ("from title and metadata for 2") and `prior_pids` labels ("title and metadata only"), plus "by title and slot record" in decisions. These go into the published component tables.
- Evidence: "metadata", "title and metadata" and the search narration are on the banned list, and they describe the review's process, not the field.
- Fix: delete both phrases from the Appendix. The population definition and "11 prior unique studies" are enough. In the audit fields that will be published, replace "title and metadata" with "bibliographic record" or drop the clause. Finding 9 removes one of the two cases anyway. This saves about 170 characters.

## 9. LOW: Herff 2016 is left unclassified although a read paper describes its design

- Location: M06 unit selection ("1 is unclassified [6]"); Appendix M06 architecture and M12 identification counts; slots M06/M12 `matched`.
- Evidence: [15] Angrick 2020 (read; notes c45) says "In a pilot study, Herff et al. [6] synthesized an acoustic speech waveform by introducing a two-step approach: (1) Prediction of a spectrogram for the spoken utterance using linear regression models and (2) Phase information recovery through the application of the Griffin-Lim algorithm [7]. Results indicate that original and reconstructed waveform reveal significant correlations."
- Fix: classify [6] as regression (M06: regression 9, unit selection 2, unclassified 0). For intelligibility, use correlation only, so none 6, assessed 4, unclassified 1 (Angrick 2019 Neurocomputing). Contamination stays unclassified. Update the text, the Appendix and slots (M06 matched 9; M12 matched 6). No verdict changes.

## 10. LOW: the figures are per-patient means, not per-trial means

- Location: M06 unit selection, "The per-trial means, 0.41 to 0.64 (Fig. 2)".
- Evidence: Fig. 2 caption: "Mean Pearson correlation scores across all trials of each participant"; the values are in Sec. 3.1.
- Fix: "The per-patient means, 0.41 to 0.64 (Sec. 3.1, Fig. 2)".

## 11. LOW: a truncated quote

- Location: M06 unit selection, "quality output even when little training data is available" (Sec. 1); notes t82.
- Evidence: the source reads "a technique known to provide high-quality output even when little training data is available". The quote starts in the middle of a hyphenated word, and the claim is a general one about TTS unit selection [13 of the target], not a claim about this decoder.
- Fix: quote "high-quality output even when little training data is available".

## 12. LOW: an unsupported value in the row field `en.session`

- Location: <slug>.row.json / <slug>.json, `en.session`: "One recording per patient, 10-fold cross-validation".
- Evidence: notes t30 says the number of sessions is not reported (Sec. 2.1).
- Fix: "Session count not reported; 10-fold cross-validation within patient".

## 13. LOW: the 108,000-unit estimate is speculative and uses space

- Location: M06 streamed, "with 10 folds, the 20-min recording alone yields about 108,000 training units (inference)".
- Evidence: "20:00 min" is the amount of speech data, not the length of the recording (Sec. 2.1). The paper does not say which patient's codebook ran in the 1-min timing run (Sec. 3.2), or whether silence frames enter the codebook. The point (codebook size not given) is already made and is repeated in Questions.
- Fix: delete the clause. This saves about 90 characters and makes room for findings 2 and 5.

## 14. LOW: the Wairagkar reference and state-of-the-art line are incomplete

- Location: References [11]; M06 streamed, State of the art.
- Evidence: Crossref lists Nature 644(8075), 145-152. The 43.75% is from "open transcription tests by naïve human listeners". The same paragraph gives 94.34% mean accuracy for 6-way transcript matching.
- Fix: add volume, issue and pages in refs.json. Write "43.75% median WER in open listener transcription".

## 15. LOW: "New is ..." is novelty wording without an Appendix anchor

- Location: Verdict sentence 3.
- Evidence: a causal or simulated-online analysis already exists in the prior set ([2], Appendix: "offline with causal analysis 1"). What is new is the combination of sEEG and unit selection.
- Fix: "Its own addition is a simulated online run of unit selection on five sEEG patients at 6.565 ms per frame (Table 1; Appendix)".

## 16. LOW: the contamination state of the art is given without a result or condition

- Location: Appendix, M12 contamination topic ("state of the art [18] [later]"); the M12 section has no state-of-the-art line for this topic.
- Evidence: [18] is a denoising method tested on intraoperative DBS recordings (54 patients), with consonant classification "similar or better" after denoising. It is not a speech synthesizer and not sEEG reading. The rule requires the result and its deciding conditions.
- Fix: in the Appendix add "(phase-coupling denoising, intraoperative recordings of 54 patients, consonant classification similar or better than raw, Fig. 7b)", or drop [18] if space is needed.

## 17. LOW: the M06 "standard" verdict for unit selection does not state its reason

- Location: M06 unit selection, "Verdict: standard."; table row M06 (usual approach "Feature regression ... 8", verdict standard).
- Evidence: unit selection is the minority design (2 of 11). "Standard" therefore rests on "the difference is not supported well enough to call", because no baseline runs on the same patients. It does not rest on matching the usual approach. As it stands, the table row reads as contradictory.
- Fix: "Verdict: standard, because a precedent exists [2], [5] and no baseline on the same data shows a difference." Add the same reason to the slots note.

---

## Checked, no finding

- Population: Akbari 2019 (target ref. 10) is reconstruction of heard speech and is correctly excluded under the production boundary. The boundary is narrower than the reused tables (intracranial production only), and the Appendix justifies this explicitly. No intracranial production synthesizer first public before 2021-10 appears to be missing among the wiki titles screened (Guenther 2009, Martin 2014, Chakrabarti 2015, Herff 2016, Angrick 2019 JNE/Neurocomputing, Herff 2019, Anumanchipalli 2019, Angrick 2020, Wilson 2020, Angrick 2021 all present). Stavisky and Mugler are classifiers and are excluded correctly. The Verwoert 2022 dataset is concurrent, so its exclusion as a dataset does not change prior counts (see finding 5 for its use).
- Numbers checked against the source: 6.565 / 4.209 ms (Table 1), 64% (4.209/6.565), 7.331 ms ([3] Table 1), r = 0.523 ([5] abstract), best r = 0.528 preceding context ([2]), 55 listeners, 66.1% against 25% and STOI 0.15 ([2]), PCC 0.798, N = 9, 50 words, STOI+ 0.341 and the 0.54 to 0.77 range ([7]), 43.75% WER and "causally within 10 ms" ([11]), and the counts 8/2/1, 6/1/2/2, 5/4/2 and 5/1/2/1/2 (audits).
- Quotes "very natural", "not intelligible", "the linear models", "before deployment in closed-loop experiments", the Abstract "Thus far ..." sentence, the Sec. 4 concession, "within the high-gamma band and above" and "promise" are exact substrings of their sources.
- DOIs: all 17 DOIs resolve to the stated works (Crossref); 10.25777/he41-jj63 is a DataCite dissertation record (Chakrabarti, Old Dominion University, 2015). The arXiv id 2111.01457 matches Kohler et al.
- No Japanese characters and no model or tool names in the md or the JSON outputs. The labels "[wiki: ...]" in References are generated by build_refs.py as required by the format; if the ban on "wiki" is meant to cover link labels, that is a script-level change, not a change to this review.
- Character budget: findings 7, 8, 13 and 16 (dropping [18]) free about 300-400 characters; findings 2, 4 and 5 add about 350.
