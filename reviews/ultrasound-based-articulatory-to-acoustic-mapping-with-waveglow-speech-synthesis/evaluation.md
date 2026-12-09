# Evaluator: a language model separate from the writer

Target: Csapó, Zainkó, Tóth, Gosztolya, Markó, "Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis", Interspeech 2020, 2727–2731 (doi 10.21437/Interspeech.2020-1031; arXiv 2008.03152v1, 2020-08-06).

Confirmed correct (no action): the target text is the article itself (arXiv v1, same as the ISCA text). Table 1 values. Fig. 3 values (average 93/8/22/28/30; #102 26/25/26). The quote "22 native Hungarian speakers (24 females, 2 males ...)" is in full and sums to 26. No p values and no correction in Sec. 3.3. No copy-synthesis condition. Mean MCD gain 0.10 dB, and EN 5.37 vs HU 5.38. The four bundled changes (Secs. 2.4–2.6). The 2019 Fig. 3 values (natural 86.49, continuous copy-synthesis 55.03). SottoVoce uses a 64-bin mel spectrum with Griffin-Lim (CHI 2019, 2019-05, prior). Angrick et al. use a 40-bin logMel with a WaveNet trained on about 24 h of LJ-Speech (bioRxiv 2018-11, prior), and the target cites neither. The authors' F0 caveat is in Sec. 4. Every DOI resolves to the stated title, authors and pages, including Hueber & Bailly 2016 = 10.1016/j.csl.2015.03.005. The chronology window 2020-02 to 2021-02 and the [later] labels on [4] and [5] are correct. The three reused topic tables are append-only against origin/main 63b95f0: only `read_fulltext` was appended, and the new keys carry this slug, so `tally`, `candidates`, `usual_approach` and the other existing keys are unchanged.

Counts: High 3, Medium 6, Low 7.

---

## 1. High — M12 prior described with the wrong speaker condition

- Location: `### M12`, State of the art paragraph ("60.4% word accuracy (modal speech, two French speakers, 210 test words)"). notes.json c8/c9 also has this.
- Evidence: Hueber & Bailly 2016, Sec. 4.1.3, says the perceptual tests used only speaker A, the male speaker with the best objective scores: "we considered therefore the 'best case scenario' by keeping only the speaker who gave the best results ... (i.e. speaker A)". Ten listeners heard two sets of 15 sentences, one set per mapping. The speech was MLSA with white-noise excitation, so it "sounded like whispered speech" (Sec. 4.1.3.2). The 60.4% figure is the GMM+dyn set only. The 210 words are the test set, and the authors give a ±10% CI and call the two methods equivalent. c9 takes "two French speakers" from the Abstract, which describes the corpus and not the transcription test.
- Fix: replace the parenthesis with "(GMM mapping, one male French speaker, noise excitation, 15 sentences, 10 listeners, 210-word test set)". Correct c9 to quote the Sec. 4.1.3 sentence.

## 2. High — M12 "behind": the ≥3-prior rule is met only in name for ultrasound, and the setting is not applied consistently

- Location: `### M12` closing paragraph ("The rule for behind is met: three earlier ultrasound studies ran listener transcription ..."); Verdict sentence on M12; verdict.json `position`.
- Evidence: of the three ultrasound priors, only Hueber & Bailly 2016 scores listener transcription of speech produced by the mapping.
  - Hueber et al. 2010: listeners transcribed speech synthesized from the correct phonetic transcription (Speech Commun. 52, Sec. on Fig. 10: "when the phonetic prediction is correct"). It is an oracle condition, not image-driven synthesis.
  - Hueber et al. 2011: the transcription by 3 listeners is reported without a score (Sec. 5: "more acceptable ... not possible to synthesize intelligible speech consistently"). The published review of that paper calls its M12 an "unscored transcription". It also records "listener test of image-driven synthesis 0".
  - The rule needs ≥3 comparable priors in the same setting. Within the ultrasound setting used for M06/M08, that holds for 1 prior, not 3.
  - The population of 17 any-signal studies meets the rule easily. Under that definition, though, the best comparable work has to come from the 17. The published review of the group's 2019 predecessor does exactly that: it names Taguchi & Kaburagi 2018 as best comparable (30.1% listener-transcription WER from EMA). That paper is the target's own ref. [4] and is in this review's list of 17.
  - rules.txt requires one setting definition across slots, or an explicit justification for a narrower one.
- Fix (choose one, stated in the text):
  - (a) Keep `behind` on the any-signal yardstick. Name and cite Taguchi & Kaburagi 2018 as best comparable. Add it to the M12 `read_fulltext` as a prior if it has not been read. Report the ultrasound subset as "3 of 15, one scored from image-driven synthesis".
  - (b) Stay ultrasound-only. Then the rule is not met, and the verdict becomes `standard` (the usual approach in the group's lineage is MUSHRA, 4 of 15).
  - Either way, drop "the best comparable work" from the Verdict unless (a) is applied.

## 3. High — M06 state of the art is not a result on the slot's step and conflicts with a later read paper and the published Conformer review

- Location: `### M06` State of the art; table row M06; slots.json M06 `sota`; extra.json `topics.M06...state_of_the_art`; audit `state_of_the_art_<slug>` (M06).
- Evidence:
  - "p = 0.037" is a significance level, not a performance value.
  - In Ibrahimov et al. 2025, both arms (Conformer + bi-LSTM vs 2D-CNN) use mel + HiFi-GAN. The comparison therefore measures the network, not the acoustic target and vocoder that this paper changed. It is not like-for-like with the M06 change under review.
  - Tongue2Speech (2026), which this review cites and has read, reports the Conformer-U2S architecture at near-saturated WER (~99%, "effectively unintelligible") under its setup (Sec. 6.1).
  - The published review `conformer-based-ultrasound-to-speech-conversion` rates that paper's M06 `behind` against Tongue2Speech 15.93% WER.
- Fix: use Tongue2Speech as the M06 state of the art, with its conditions (mel + HiFi-GAN, 15.93% Whisper-Medium WER, TaL1, one male English speaker, Day 1 excluded) [later]. Move [4] to a single lineage clause, or drop it. The sentence "MCD values across corpora ... no numeric gap is drawn" can then go, which saves about 90 characters.

## 4. Medium — Tongue2Speech lines omit the conditions that decide the result; M12 state of the art contradicts the topic's own inclusion rule

- Location: `### M08` and `### M12` State of the art; table rows M08 and M12; slots.json `sota`; extra.json `metric` strings.
- Evidence: the WER is from OpenAI Whisper Medium ASR (Sec. 6: "Synthesized speech is evaluated using OpenAI Whisper Medium ASR"). That system carries its own language model, and the task is open-vocabulary English read speech. TaL1 is one male speaker over several sessions, with Day 1 excluded. The 31.64% figure comes from a 95/5 utterance-level split with all 81 speakers seen, so it is not held-out speakers. rules.txt requires the deciding conditions: LM, vocabulary and speaker dependence. The M12 Appendix inclusion rule excludes "ASR-only evaluation", yet the M12 state of the art is an ASR-only result. Sibling published reviews write "Whisper-Medium WER" explicitly.
- Fix: write "15.93% Whisper-Medium WER (open vocabulary, one male TaL1 speaker)". For M12, either use a listener-transcription state of the art, or label this one "ASR proxy, outside the topic's listener population". The continuous-vocoder review gives "43.75% median listener WER, intracortical, 2025" [later] as the listener-based figure.

## 5. Medium — "only the proposed path is interpolated and Savitzky-Golay smoothed" overstates the source and contradicts the review's own question

- Location: "Where the claims outrun the evidence", bullet 2; "Questions for the authors" ("Were the baseline's predictions smoothed?"); verdict.json `position` ("bundles representation, network split, smoothing and vocoder").
- Evidence: notes.json t21 records only that "No smoothing of the baseline's predicted parameters is described". Sec. 2.3/2.5 is silent on baseline smoothing. The review states as fact what it also asks the authors.
- Fix: "interpolation and Savitzky-Golay smoothing are described only for the proposed path (Sec. 2.4)". This adds about 15 characters.

## 6. Medium — the copy-synthesis inference does not follow from the cited numbers

- Location: "Where the claims outrun the evidence", bullet 2 ("a ceiling that could explain the whole 22-to-30 gap (inference)").
- Evidence: in the 2019 test the continuous vocoder scored 55.03 on copy-synthesis. With all parameters predicted it fell to 18.59 (Fig. 3, 'f' vs 'h'), and with predicted spectra the two vocoders came out roughly equal. This shows the mapping, not the vocoder ceiling, as the dominant loss. The published review of that paper concludes "Spectral mapping limits quality more than excitation does". A ceiling of 55, far above both 22 and 30, cannot by itself explain an 8-point gap. Listeners and sentences also differ between the two tests (23 vs 22 or 26 listeners, 12 vs 16 sentences).
- Fix: "In the group's 2019 test the continuous vocoder alone scored 55.03 against 86.49 for natural speech [8]; without a WaveGlow copy-synthesis condition the 8-point gain cannot be split between vocoder and mapping (inference)." The length is about the same.

## 7. Medium — M12 table and slots count is not a usual-approach count

- Location: table row M12 ("Listener transcription (17 prior) (confirmed 17)"); slots.json M12 `n` = `matched` = 17, tier "confirmed (17 prior studies)"; `**Usual approach:**` line in `### M12`; extra.json M12 `n` 17 / `denominator` 17.
- Evidence: the population is defined by having the design, so the count is 17 of 17 and says nothing about what was usual. The writer brief (2026-11-25) requires a design count with a denominator from the stated population. In the ultrasound population of 15 used for M06/M08, listener transcription is 3 of 15 (1 scored, see finding 2) against MUSHRA naturalness only in 4 of 15. As written, the table presents transcription as the field's usual practice.
- Fix: state the denominator that matches the setting chosen in finding 2, for example "Listener transcription, 3 of 15 ultrasound priors (confirmed 3)" or the any-signal population with a real denominator. Set `matched`/`n` to match, and correct `denominator` in extra.json.

## 8. Medium — M08 state of the art is a whole-system WER, not a result on the excitation step

- Location: `### M08` State of the art; table row M08; slots.json M08 `sota`.
- Evidence: rules.txt says "state-of-the-art lines must cite a result on that slot's own step". Tongue2Speech reports no F0 or voicing measure. The sentence that follows ("The target has neither an F0 nor an intelligibility measure ...") concedes this. The published continuous-vocoder review uses an F0 measure for M08 (10.49 Hz F0 RMSE).
- Fix: state that no later mel-path ultrasound study in the topic table reports F0 error, and use "–" for M08 state of the art. Alternatively, cite an F0-error result on that step. Dropping the duplicated 15.93% / 31.64% line from M08 also saves about 150 characters.

## 9. Medium — Verdict presents an informal observation as the paper's "lasting result"

- Location: Verdict, last sentence; verdict.json `position`, last sentence; row `expert_take_long`.
- Evidence: Sec. 4 says "By informally listening to the synthesized sentences of the male speakers, we found that the 80-dimensional mel-spectrogram ... was not enough to capture changes in F0". It adds "here we did not measure the accuracy of F0 prediction separately". Sec. 2.2 gives a second cause for the same symptom: the single-female LJ-Speech WaveGlow "performs weakly with low F0 values". The review states it as an established result, which goes beyond what the authors claim.
- Fix: "The authors report, from informal listening only, that F0 changes are lost for male speakers (Sec. 4)."

## 10. Low — banned or process wording in published text and JSON values

- Location and evidence:
  - Appendix, 4 times: "term search 51 unique studies", "A neural-vocoder term search ...", "term search 51 unique studies" (M08), "term search 37 unique studies" (M12).
  - `<slug>.json` and extra.json `verification_status.open[0]`: "taken from the figure's text layer".
  - Audit entries written for this review, M06 and M08 `dated_counts_<slug>`: "which has no source available" in `population_rule` and "unclassified (no source text)" in `design_counts[5].design`. Both are process wording in the sense of "without text".
  - `verification_status.quotes`: "found in the source texts". This is borderline and better rephrased.
- Fix:
  - Appendix: "keyword match 51 unique studies"; "A search for neural-vocoder names (WaveNet, WaveGlow, HiFi-GAN ...) over the bodies of the table's 70 candidates ...".
  - `verification_status.open[0]`: "Fig. 3 bar labels (22, 28, 30, 93, 26, 25, 26) are read from the figure".
  - Audit entries: "paper unavailable" / "unclassified (paper unavailable)".
  - `verification_status.quotes`: "all notes.json quotes verified against the papers".

## 11. Low — per-speaker MCD range does not name the system

- Location: `### M06`, "The MCD gain over the baseline runs from 0.01 dB for speaker #049 to 0.27 dB for speaker #048 (inference)."
- Evidence: Table 1 gives 0.27, 0.01, 0.06 and 0.07 for WaveGlow-EN. For WaveGlow-HU, which listeners preferred, the gains are 0.20, 0.02, 0.08 and 0.04.
- Fix: insert "(WaveGlow-EN)" after "gain". This adds 14 characters.

## 12. Low — redundant table counts

- Location: table rows M06 "Vocoder parameters or units (14 of 15) (confirmed 14)", M08 "Explicit excitation (9 of 15) (confirmed 9)", M12.
- Evidence: the count appears twice. Sibling reviews use "..., of 8 prior (confirmed 6)".
- Fix: "Vocoder parameters or units, of 15 prior (confirmed 14)" and "Explicit excitation, of 15 prior (confirmed 9)". This shortens the text slightly.

## 13. Low — the group's earlier studies are counted but not named

- Location: `### M06` Usual approach ("including the group's six earlier studies (Sec. 1)"); Appendix M06.
- Evidence: rules.txt asks for the authors' own earlier papers to be counted and named as same-group priors. The six are:
  - Csapó et al. 2017 (Interspeech; Csapó, Grósz, Gosztolya, Tóth, Markó)
  - Grósz et al. 2018 (ICASSP, F0)
  - Tóth et al. 2018 (Interspeech, multi-task)
  - Moliner & Csapó 2019 (Acta Acustica)
  - Gosztolya et al. 2019 (IJCNN, autoencoder)
  - Csapó et al. 2019 (Interspeech, continuous vocoder, [8])
  - Only Moliner & Csapó is named in the Appendix.
- Fix: add one Appendix clause, "same-group priors 6: Csapó 2017, Grósz 2018, Tóth 2018, Moliner 2019, Gosztolya 2019, Csapó 2019 [8]". Pay for it by removing "(all years: parametric vocoder 34)" and the redundancy in finding 12.

## 14. Low — the any-signal precedent for mel + neural vocoder is one example, not a count

- Location: Verdict ("came first"); `### M06` paragraph 3; Appendix "Cross-signal prior: [3]".
- Evidence: M12 counts priors from any signal (17), but M06 gives no any-signal count of mel + neural-vocoder priors before 2020-02, only Angrick et al. This does not change the `standard` verdict. I searched the 2017–2020 papers for neural-vocoder names (WaveNet vocoder, WaveGlow, WaveRNN, LPCNet). Besides the target, the only other hit is LipSound (Interspeech 2019, lip video to mel), which uses Griffin-Lim. Angrick et al. therefore appears to be the only prior from any signal, so stating that as a count is possible.
- Fix: write "Cross-signal example: [3]", or give the count with its tier.

## 15. Low — row field not supported by the paper

- Location: `<slug>.row.json` `en.session`: "Single session per speaker".
- Evidence: Sec. 2.1 gives about 15 minutes per speaker and refers to [10] for the setup. It does not state the number of sessions, and no notes.json entry supports the claim.
- Fix: "Not stated (setup in Csapó et al. 2017)", or support it from [10] with a notes entry.

## 16. Low — Verdict wording: "0.10 dB mean MCD (inference)" and Hueber & Bailly in verdict.json

- Location: verdict.json `position`, "where 3 earlier ultrasound studies ran listener transcription [@hueber2016statistical]".
- Evidence: one citation stands behind a count of three, and two of the three are not scored image-driven tests (finding 2).
- Fix: update this sentence together with finding 2. Keep verdict.json, row `expert_take_long` and the .md Verdict identical.

---

Character budget: findings 3, 8 and 12 together remove about 250 characters. Findings 1, 2(a), 5, 11 and 13 add about 230. The body stays under 7,000.
