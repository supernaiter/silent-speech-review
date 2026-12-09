# Evaluator: a language model separate from the writer

Review: Liu, Zhang, Guimbretière, Zhang, "Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition", arXiv 2610.15671v1 (2026-10-11). Evaluated 2026-12-09 against the target text (work-aux/arxiv-new/arxiv-2610.15671/text.txt and plain.txt), the source texts of Benster 2024, Pandey 2021, SynthVSR, SoniSpeech, Hu et al. 2022 and the TaL corpus, the two topic audits, extra.json, slots.json, verdict.json, plan.json, linkedin.txt, and the published SoniSpeech review. DOIs checked against Crossref.

Findings: 2 high, 5 medium, 10 low (17 total).

## Checked and correct

- Standing numbers: 14.9% vs 26.3% (Table 1; §5.1 "a 43% relative reduction over the baseline"); 23.6% at 140 sessions without a language model (Table 1, §5.1); 25.9% to 23.6% = 2.3 points (§5.1 "The synthetic data is thus worth 2.3 points"); 26 h gives 24.6%, 51 h 23.8%, 104 h 23.6% (§5.1, "the last doubling to 104 h only 0.2").
- "New best on the SoniSpeech test set": correct. The only earlier result is the corpus baseline (26.3%, SoniSpeech Abstract and §5); no other result on this test set appears in the collection index. Labelling is consistent with the SoniSpeech review, which labels this paper [concurrent] (SoniSpeech first public 2026-08-01, target 2026-10-11; 2.3 months), and this review labels SoniSpeech [concurrent]. See finding L3 for the wording.
- Decoding steps: 22.2 → 18.8 → 17.1 → 14.9 (Table 1), total 7.3 points; 2.3/7.3 = 32% ("under a third") correct.
- Lexicon of 4,789 word forms (§3.2) and 1,684 test word types with 242 out of vocabulary (§4) correct; 242/1,684 = 14.4%.
- Controls: noise hurts by 1.7, replayed profiles by 0.3 (§5.2, Table 3: 27.6 and 26.2 vs 25.9). Generator ablations 0.4–0.9 (Table 3: 24.0–24.5 vs 23.6). Subtitle profiles 52.0 vs 29.0 (23 points). All quotes in the review ("Every term contributes downstream, each worth between 0.4 and 0.9 points"; "The generated profiles are as readable as real recordings"; "bounds rather than measures") are exact.
- Benster 2024: MONA 22.2% and MONA LISA 12.2% on silent EMG (Table 3) correct; 10.0 points, 45% relative correct.
- Pandey 2021: 12 participants (§4.2), Wizard-of-Oz (§4), word-level substitutions with similar-sounding words (§4.4), and "A post hoc analysis failed to identify a significant difference between 0–5% and 10–15% error rates for silent speech" (§4.7) all correct. The critique holds (see L5 for an addition).
- SynthVSR 36.7% → 27.9% with 438 h real plus 3,652 h synthetic (Sec. 4.5), 24% relative correct. Chen 2025 23.85% → 18.03% (Table III) and Liu 2024 92.0% on 93 sentences (n = 7) match the notes quotes.
- M07 counts: 17 of 31 n-gram/grammar/lexicon, 3 applying a large language model to the output, earliest Benster 2024; Appendix sums (17+4+7+3 = 31; 31+64+14+16 = 125; 11+13+10+1 = 35) are consistent.
- DOIs: SynthVSR 10.1109/CVPR52729.2023.01803 (pp. 18806–18815), Chen 2025 10.1109/ASRU65441.2025.11434781, SoniSpeech 10.21437/Interspeech.2026-1625 (pp. 849–854), STE-GAN 10.21437/Interspeech.2023-174 (pp. 1174–1178), Pandey 10.1145/3411764.3445430, Liu 2024 10.1126/sciadv.ado9576 (10(26)), DualLip 10.1145/3394171.3413623 (pp. 1985–1993), Cheng 2020 10.1109/ICASSP40776.2020.9054384 (pp. 4357–4361): all resolve to the stated titles, authors and venues.
- All 91 notes quotes found in their sources. Audit candidates: 35 and 125, none with a null pid. The reused M03 topic table is append-only (published keys and candidates unchanged; read_fulltext and used_by only appended).
- `<!--calc-->` marks: present on every sentence carrying the reviewer's own arithmetic (6 places); the arithmetic is right except where noted in H1.
- No pipeline vocabulary before the Appendix; `short` has no slot codes, leads with the standing, 178 characters; verdict.json `standing` complete. Body (Verdict to Appendix) 6,961 characters, within 2,500–7,000.
- linkedin.txt: English, 4 sentences, not promotional, link https://nao-ki-mura.com/r/linkedin/reviews/synthesizing-ultrasonic-echo-profiles-from-text-for-open-vocabulary-silent-speech-recognition correct, 3 hashtags, consistent with the current review text ("Cornell" matches the paper's affiliation line). It must follow H2 and M1 once those are fixed.

## Findings

### H1. M07 State of the art compares from different starting points ("from the same start")
- Severity: high
- Location: M07 section, **State of the art** line, sentence "Here 22.2% falls to 18.8%, 17.1% and 14.9% (Table 1): 7.3 points, 33% relative, against 10.0 points, 45% relative, for the EMG pipeline from the same start"; also the Verdict's "That decoder (M07) repeats the silent-EMG pipeline".
- Evidence: the review's own preceding sentence says Benster's 22.2% is after "4-gram beam search". Benster §4.5: "During training, we use a 4-gram language model with a beam size of 150 for beam search"; the audit's state_of_the_art metric: "4-gram beam search plus a large language model over ensemble predictions (22.2% without the language-model step)". The target's 22.2% is greedy CTC "without a language model" (Abstract; Table 1, row "+ 20 noisy-channel sessions"). The two 22.2% values coincide numerically but sit before (target) and after (Benster) the 4-gram step.
- Fix: compare like with like: from the 4-gram stage, the target goes 18.8% → 14.9% (3.9 points, 21% relative<!--calc-->) where Benster goes 22.2% → 12.2% (10.0 points, 45% relative); the target's lexicon-plus-4-gram step (3.4 points) has no counterpart in Benster's reported numbers. Delete "from the same start". This strengthens rather than weakens the review's point that the language-model stage gains less here.

### H2. The M03 absence claim ("none ... generates an active acoustic signal") has an in-collection counterexample under the table's own boundary
- Severity: high (carries the only `ahead` and the LinkedIn post)
- Location: Verdict sentence 2; M03 section (Usual approach, Verdict); Appendix M03 ("active acoustic or radio sensing 0"); slots.json M03 note; extra.json note; linkedin.txt sentence 2.
- Evidence: Hu, Xie, Geng, et al., "Exploiting Cross-Domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech Recognition", arXiv:2206.07327 (2022-06; wiki `arxiv-2206.07327`). Abstract: an A2A inversion model trained on the parallel audio and ultrasound tongue imaging of the TaL corpus is adapted to three corpora "to produce UTI based AFs ... incorporating the generated AFs consistently outperforms the baseline"; §3.1: "The UTI based articulatory features are used in both AASR system training and evaluation stages." Ultrasound tongue imaging is active acoustic sensing. The M03 table already includes the same group's sibling design `isca-liu20d_interspeech` (visual features generated from audio for disordered-speech recognition) as one of the 11, so by the same rule Hu 2022 is a 12th prior with a generated ultrasound signal. It is not among the 35 candidates; the keyword search (nouns "data, samples, signals or pairs") misses "generated AFs" / "generated features".
- Fix: decide Hu 2022 in the topic table (include under the boundary applied to `isca-liu20d`); change the counts (12 priors; speech-driven 8; active acoustic 1, as generated ultrasound features used alongside audio). Narrow the `ahead` claim to what still holds and what the authors claim (§1 contribution 1 "The first text-to-echo-profile generator"; §2.2 "no prior work has attempted to synthesize"): first raw active-sensing signal (wearable FMCW echo profiles) generated from text to pretrain a silent-speech recognizer, with Hu 2022 named as the closest prior (generated ultrasound articulatory features from audio, as an auxiliary input to an audio recognizer, not a silent-speech decoder). `ahead` under rule (c) survives with that wording. Update linkedin.txt sentence 2 accordingly.

### M1. Verdict misstates the scope of the authors' "first below 15%" claim and omits that the threshold claim is borrowed from prior EMG work
- Severity: medium
- Location: Verdict sentence 5 ("The claim to be the first wearable interface inside the error range users accept").
- Evidence: the paper claims "the first minimally obtrusive silent speech interface to fall inside the error range" (Abstract) and "the first time open-vocabulary silent-speech recognition from an eyewear-mounted sensor has fallen below 15% WER" (§5.1). "Wearable" is wider and would make the claim false on its face, because Benster 2024 [5] already reported 12.2% and wrote "this work represents the first instance where noninvasive silent speech recognition on an open vocabulary has cleared the threshold of 15% WER" (Abstract; also "below the critical 15% threshold", §5).
- Fix: quote the authors' scope ("minimally obtrusive", "eyewear-mounted"), and add that the 15% threshold and the "first below 15%" framing come from [5], so the Pandey critique applies to both papers.

### M2. `ahead` on one speaker without stating the form of repetition, and rule (c) without a named closest prior
- Severity: medium
- Location: M03 section, Verdict paragraph; Verdict sentence 2.
- Evidence: rules.txt: "'ahead' needs repetition across seeds/subjects/datasets ... A single-participant study needs another form of repetition to be judged — state which." The study has one speaker, one test set and no seed spread (questions log: "Five seeds appear only as the members of the final ensemble"). The text does offer repetition: seven separate pretraining runs (26 h, 51 h, 104 h, and the four generator ablations) all land at 23.6–24.6% against 25.9% without pretraining, while both controls are worse (27.6%, 26.2%) (Table 1, Table 3). SKILL step 4 rule (c) also asks to name the closest prior; the review names none explicitly.
- Fix: one sentence stating that the gain repeats across seven independently pretrained recognizers in the same direction and that both controls go the other way, and name the closest prior (Hu 2022 after H2; otherwise Chen 2025 [7]). The 2.3-point size does not veto rule (c); say that it is a first demonstration, not a result-margin verdict.

### M3. "The matched gain comes from synthetic pretraining" overstates: 0.4 of the 2.7 matched points come from the recognizer change
- Severity: medium
- Location: Verdict sentence 2; contrast with verdict.json standing.basis ("the matched-data gain is 2.7 points").
- Evidence: Table 1: 26.3 (SoniSpeech) → 25.9 (SoniGAN recognizer, cross-contrast loss) → 23.6 (with 104 h synthetic). §5.1: "The synthetic data is thus worth 2.3 points, over five times the architectural change it sits on."
- Fix: "2.3 of the 2.7 matched points come from synthetic pretraining (M03); the other 0.4 from the recognizer with the cross-contrast loss."

### M4. The 20 recovered sessions: an authors' disclosure listed as an overreach, with the smaller of two values
- Severity: medium
- Location: "Where the claims outrun the evidence", bullet 4 ("The 14.9% includes 20 sessions the baseline discards (§5.1), worth 0.8 points").
- Evidence: the authors state it themselves in the Abstract ("Recovering the sessions SoniSpeech discards for a faulty microphone [6] brings the system to 22.2%") and Table 1 lists the row. The 0.8 is the "w/o dup." column (23.6 → 22.8, Table 2); on the path to 14.9% the sessions plus channel duplication are worth 1.4 points (23.6 → 22.2) and the sessions alone, with duplication, 1.3 (23.5 → 22.2).
- Fix: either drop the bullet or recast it as a comparability point credited to the authors: the 14.9% is not on the baseline's 140-session budget, and the extra sessions with their augmentation account for 1.4 points of the 11.4<!--calc-->. Use the same number in the M11 table note.

### M5. Same-group priors are not reported, and the authors' own "first" claim is not credited
- Severity: medium
- Location: M03 section and Appendix M03.
- Evidence: rules.txt: "Search for the authors' own earlier papers and count distinct earlier designs as same-group priors"; "Credit claims ... the authors make themselves (with section locations)". The group's earlier echo-profile sensing papers (EchoSpeech, CHI 2023, target ref [5], and other eyewear or wearable echo-sensing work from the same lab) are not mentioned in the Appendix; whether any of them trained on simulated or synthesized echo profiles is not stated. The M03 section presents "first" as the review's finding without saying the authors claim it (§1, contribution 1; §2.2).
- Fix: one Appendix line naming the same-group priors checked and their design (no synthetic training input, if so); in the M03 section, "the authors claim the first text-to-echo-profile generator (§1, §2.2); the topic table confirms it for speech decoders".

### L1. Appendix M07 "generated input 0" contradicts the audit
- Severity: low
- Location: Appendix M07; extra.json `prior_time_tally` design_counts (`generated_input` n = 1, `doi-10.1109-slt48900.2021.9383619`, the TaL corpus) vs the extra.json note "None of the 31 trains on generated input signals".
- Evidence: the TaL entry is a keyword match; the corpus paper reports no generated training input.
- Fix: set that design row to 0 (or mark it as a decided false match) so the Appendix, extra.json and the audit agree.

### L2. M03 wording should be bounded to speech decoding
- Severity: low
- Location: Verdict sentence 2 and M03 Verdict ("first demonstration for active acoustic sensing"); linkedin.txt.
- Evidence (outside knowledge, locators not checked here, so unverified): outside speech, synthetic active radio sensing data have trained recognizers before 2026-04, e.g. Vid2Doppler (Ahuja et al., CHI 2021; Doppler radar data synthesized from video for activity recognition) and RF-Genesis (Chen and Zhang, SenSys 2023; text-prompted scenes rendered to mmWave signals by simulation and diffusion for activity and gesture recognition). These fall outside the topic's population, but the sentence as written is not limited to speech.
- Fix: "first for an active acoustic or radio speech sensor" (or "for silent-speech decoding").

### L3. Standing compares against a [concurrent] baseline; say so
- Severity: low
- Location: Verdict sentence 1; verdict.json standing.prior_best and basis.
- Evidence: SKILL: [concurrent] works are not prior work. The 26.3% comes from SoniSpeech, labelled [concurrent] here and labelling this paper [concurrent] in its own review (consistent). No prior result exists on the test set.
- Fix: keep "new best", but make basis say "the only earlier result on this test set, the corpus baseline released two months earlier ([concurrent], same group)". No change to the label.

### L4. "The pipeline matches the EMG one step for step" and "What differs is the lexicon" go beyond the evidence shown
- Severity: low
- Location: M07 section, Verdict paragraph.
- Evidence: Benster §4.5: a prompted (then fine-tuned) language model rewrites the transcription from the predictions of an ensemble of 10 models; the target rescores each model's n-best list with a 4B language model and then ensembles five runs (§3.2, §5.1; how the five are combined is unstated, as the review's own question notes). The order and mechanism differ. Whether Benster's 4-gram vocabulary is closed to the training words is not in the review's evidence.
- Fix: "uses the same ingredients (4-gram beam search, language-model correction, seed ensemble) in a different order"; keep the lexicon point as a property of the target (242 unseen test types it cannot output) rather than a difference from [5], unless [5]'s lexicon is checked.

### L5. Pandey critique: add the metric mismatch and the original authors' reading
- Severity: low
- Location: "Where the claims outrun the evidence", bullet 1.
- Evidence: Pandey §4.4 injects only substitutions, of words longer than three letters, never the first word, in short MacKenzie and Soukoreff phrases; the target's WER counts insertions and deletions on 10–25-word sentences after normalization (§3.1.1, §4). Pandey's authors read the null post hoc result as "users were willing to tolerate more errors in silent speech" (§4.7).
- Fix: one clause each; the "null result, not a boundary" point stands.

### L6. Chen 2025 reference lacks pages
- Severity: low
- Location: References [7].
- Evidence: Crossref and the target's reference [10]: ASRU 2025, pp. 1–8.
- Fix: add "1–8".

### L7. "The largest gain from generated input is still SynthVSR's" is unqualified
- Severity: low (insufficient evidence rather than wrong)
- Location: M03 State of the art.
- Evidence: the gains in the 11 priors use different metrics and baselines (Liu 2024 [8] trains on synthesized data only, so it has no matched gain; SynthVSR's own 30 h setting is not compared). The sentence asserts a ranking that the review does not show.
- Fix: "the largest matched gain on a public benchmark" or "on LRS3".

### L8. Body length at the cap
- Severity: low
- Location: whole body (6,961 characters).
- Evidence: rule 11, "the cap is not a target". H1–M5 add text.
- Fix: trim elsewhere while applying the fixes (e.g. M03 State of the art can drop the 92.0% sentence or shorten it; table notes repeat the text).

### L9. Process wording in JSON fields
- Severity: low
- Location: plan.json `population_from` ("same ledger pattern"); extra.json `fixed_version` ("the version read").
- Evidence: writer_lessons: no process notes in JSON fields; "ledger" banned in published JSON values. (The plan.json key `inherited` is the SKILL schema field and needs no change.)
- Fix: "components/M11/open-vocabulary-silent-speech-corpus.json (same population pattern)"; "arXiv:2610.15671v1 (2026-10-11)".

### L10. Non-English characters in the M07 audit
- Severity: low
- Location: M07 audit candidate `doi-10.7507-1001-5515.202107018` (excluded), title field with Chinese characters.
- Evidence: English-only rule for published files; the audit is published under components/.
- Fix: keep the bracketed English title only.

## Required fixes, by impact

1. H2: decide Hu 2022 in the M03 table and narrow the `ahead` wording (Verdict, M03, Appendix, slots, extra, linkedin.txt).
2. H1: replace "from the same start" with the like-for-like comparison from the 4-gram stage.
3. M1: restore the authors' scope ("minimally obtrusive", "eyewear-mounted") and credit Benster 2024's own "first below 15%" claim.
4. M2: state the form of repetition behind `ahead` and name the closest prior.
5. M3: 2.3 of 2.7 matched points.
6. M4: recast the 20-session bullet as the authors' disclosure; use 1.4 points.
7. M5: same-group priors in the Appendix; credit the authors' "first" claim.
8. L1–L10.

Scores: procedure 7/10; final text 7/10.
