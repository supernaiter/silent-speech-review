Evaluator: a language model separate from the writer

# Evaluation: ViCocktail (arxiv-2506.04635)

Date: 2026-12-11. Inputs: review .md, verdict.json, slots.json, .json, extra.json, the three audits, claims.md, notes.json, plan.json and linkedin.txt. I checked them against the target source (arXiv v1, 5 Jun 2025, the same text as the Interspeech version), the sources of ViSpeR, MuAViC, Zinonos 2023, Yeo 2023, Burchi 2024, Zero-AVSR, AVSRBench and Nguyen et al. 2506.02178, and against Crossref and web records. Gates as run: check_review.py 0 FAIL, 0 WARN, body 6,947 characters.

Things checked and found correct (no action needed): every Table 2 value quoted in the review (9.40, 12.78, 18.39, 14.28, 7.53, 57.67, 12.55, 41.34, 24.48, 27.41, 32.46, 42.26, 38.78). AV1's average works out to 12.78 and A3's to 38.78. The calculation 9.40/7.53 = +25% is right. The review correctly gives 2375 (Table 1) against "approximately 2475" (Sec. 3.1). Interferers are drawn from the test set (Sec. 3.1). MuAViC's multilingual model is the English AV-HuBERT fine-tuned on 8 non-English languages (MuAViC Sec. 4.2.1). ViSpeR (v1 27 May 2024, prior) uses scene detection, face tracks, SyncNet with active speaker detection and Whisper transcripts (ViSpeR Sec. 2.2). Yeo et al. report labelling WER of 7–12%. Burchi et al. Table 4, multilingual AV German, goes from 46.8 to 23.6. In Zinonos et al. Table 1, "Multilingual RE" beats English-only in all five non-English columns (Mandarin 15.9 against 16.2). Zero-AVSR (arXiv v1 March 2025) is correctly labelled [concurrent], since it falls within ±6 months of 2025-06. MARC lists Vietnamese at 32.9 h and Zero-AVSR has no Vietnamese test. AVSRBench (2026-09) is correctly [later], and it cites the target as ref. [17] but reports no results on it. The DOIs 10.21437/Interspeech.2025-1559, 10.21437/Interspeech.2024-503, 10.1109/ICASSP49357.2023.10094585 and 10.21437/Interspeech.2023-2279 each resolve to the stated title, venue and year, and every arXiv id matches its title. M02 `standard` is right: ViSpeR is a prior with the same collection chain and ASR labels.

## Findings

1. **Major: the standing and the M01 `ahead` rest on a false absence.** Text at fault: "No earlier audio-visual recognizer had been scored on Vietnamese (Appendix)" (Verdict, verdict.json `position`, `.json` expert_take_long). Also at fault: "\"the first-ever A VSR dataset for Vietnamese\" (Sec. 1) holds against prior work (Appendix)" (M01), the standing `basis` "no earlier decoder in the collection covers Vietnamese", and `short` "First audio-visual recognizer and test set for Vietnamese".
   - Evidence: Nguyen Thien Chuong and Josef Chaloupka, "Visual Feature Extraction for Isolated Word Visual Only Speech Recognition of Vietnamese," Proc. 36th TSP 2013, Rome, pp. 459–463. This paper runs Vietnamese isolated-word lip-reading on the authors' own recorded audio-visual database, compares LDA and HLDA front ends, and reports up to 8% accuracy gain (TACR/RIV record RIV/46747885:24220/13:#0002803).
   - Further evidence: Chuong's 2014 doctoral thesis at TU Liberec (supervisor Chaloupka), "Automatic speech recognition of Vietnamese." It covers a recorded Vietnamese audio-visual corpus and has chapters on isolated-word visual-only and audio-visual recognition. Its summary reports that adding the visual channel gives noticeable gains under noise. Corpus papers appeared at IDAACS 2011 and IDAACS 2013.
   - Evidence limits: I had abstract- and summary-level records only. The full TSP text was not reachable.
   - Consequence: the absence was established only inside the collection, so it does not hold. The paper's own "first AVSR system developed for the language" (Sec. 1) and "first-ever AVSR dataset for Vietnamese" (Sec. 2) are overclaims, yet the review endorses them.
   - Fix: narrow the standing task and M01 to sentence-level, large-vocabulary, in-the-wild Vietnamese AVSR with a public, manually transcribed test set. Under that scope, `first of its kind` and `ahead` (rule c) survive. Name Chuong and Chaloupka 2013/2014 as prior: isolated words, a lab-recorded corpus, not comparable. Add the two "first" sentences to "Where the claims outrun the evidence". Reword `short`, `position`, `basis` and linkedin.txt to match, for example "First sentence-level, in-the-wild Vietnamese audio-visual recognizer and public test set". Bound the Appendix absence to that scope.

2. **Major: a [concurrent] sentence-level Vietnamese lip-reading system is missing.**
   - Text at fault: the M01 "State of the art" line, which names only Zero-AVSR as concurrent; the Appendix M01 "[concurrent]: Zero-AVSR …"; and the Verdict "opened the measure".
   - Evidence: Huu, P. N. and Sy, T. H., "A Novel Sentence-Level Visual Speech Recognition System for Vietnamese Language Using ResNet3D and Zipformer," *Modelling and Simulation in Engineering* (2025), article 2087573, doi:10.1155/mse/2087573. Crossref gives it as published online 2025-05-22, two weeks before the target, so it is [concurrent].
   - What it reports: it claims "the first sentence-level visual speech recognition (VSR) system specifically designed for the Vietnamese language". It uses about 115 h of video from more than 100 speakers and reports 27.14% WER and 20.45% CER on single-speaker tasks.
   - It is in reach of the population: the collection's Bangla VSR paper (rs-11207165-*), which the M01 audit excluded as "Vietnamese only mentioned", cites it as its ref. [13]. The citation was not followed.
   - Under SKILL step 4 it cannot remove `ahead`. It does belong in the M01 section, the standing basis and the Appendix as [concurrent], next to the paper's visual-only V1 at 41.34%. Its metric and test set differ, so it is not a like-for-like comparison.
   - Fix: add it as a [concurrent] reference, with a DOI locator, in M01 and in the Appendix [concurrent] list. Note that two Vietnamese video-speech systems appeared within weeks of each other.

3. **Minor: a same-group [concurrent] companion paper with the identical noise protocol is not mentioned.**
   - Text at fault: Appendix "Same-group priors: none".
   - Evidence: Thai-Binh Nguyen, Ngoc Quan Pham and Alexander Waibel, "Cocktail-Party Audio-Visual Speech Recognition," Interspeech 2025, arXiv 2506.02178 v1 (2 Jun 2025, in the collection). It has the same first author and the same nine-condition protocol: up to two interferers at SNR −5/0/5/10 dB plus a clean condition, with a "Model ID … Interferer SNR (dB) Avg" table. The English data is LRS2-based.
   - The statement about priors is literally true. But the M11/M12 test-set design is not new to this paper. It is shared with a [concurrent] same-group study.
   - Fix: in the Appendix, add "Same-group [concurrent]: Nguyen, Pham and Waibel 2025 (same cocktail-party protocol, English)". Optionally add one clause in the M12 bullet.

4. **Minor: the Zero-AVSR role is inconsistent in the M01 audit.**
   - Text at fault: the M01 audit `read_fulltext` has Zero-AVSR with `role: "prior"`.
   - The same entry's note says "[concurrent]". The review text labels it correctly.
   - Fix: set the role to "sota" or note it as concurrent, so that the audit does not count a concurrent work as a deciding prior.

5. **Minor: credit, and an overstated contradiction, in the M01 pipeline sentence.**
   - Text at fault: "are ViSpeR's chain, released with its data a year earlier [2], although the paper says such a solution 'is still lacking' (Sec. 1)" and the Verdict "ViSpeR above all, which the paper does not cite".
   - Evidence: ViSpeR states "The datasets and models are released" with a code link. It does not show that the collection pipeline itself was released.
   - The target's claim is narrower: "a fully comprehensive and open-source solution is still lacking". It also credits its sources. It says the pipeline is "inspired by [17]" (Chung and Zisserman) and cites Auto-AVSR [20] for "leveraging pre-trained ASR models to generate transcriptions for vast unlabeled A V datasets" (Sec. 1).
   - Fix: write "the chain ViSpeR described a year earlier" and quote the full "fully comprehensive and open-source" sentence. Credit the authors' own citations of [17] and [20] before noting that ViSpeR is missing.

6. **Minor: the M02 "ceiling" inference runs against the review's own cited evidence.**
   - Text at fault: "Since the audio-visual models learn the labeller's output, AV1's 9.40% on clean speech fits a ceiling set by the labeller<!--calc-->."
   - Evidence: Yeo et al. [5], Table 3, trains on automatic labels with labelling WER of 7.55–11.69%. The resulting VSR WER is level with training on human labels: ES 58.57 against 59.91, IT 59.17 against 60.40, PT 59.70 against 59.45. Only FR is worse, 69.33 against 65.25.
   - In addition, A1's 7.53% is measured on the test set, not on the training videos.
   - Fix: drop the ceiling sentence, or replace it with: "the paper gives no labelling WER on training videos; Yeo et al. found 7–12% labelling WER cost little VSR accuracy in three of four languages [5]".

7. **Minor: State-of-the-art cells are not on the same task and condition.**
   - Text at fault: M02 cell "German AV WER on MuAViC 46.8% to 23.6% …", and M03 cell "Multilingual 15.9% vs English-only 16.2% CER, CMLR".
   - Evidence: both are results on other languages and benchmarks. Zinonos et al. is visual-only self-supervised pretraining with 1,333 h matched hours, not fine-tuning of an AVSR checkpoint. The rule in the writer brief and SKILL "Frequent errors" asks for "–" unless the task and condition match.
   - In the M03 prose, also say that Zinonos's evidence comes from visual-only pretraining. Note too that its Sec. 5.3 finds monolingual target-language pretraining beats matched-hour multilingual pretraining.
   - Fix: put "–" in both cells. Keep the comparisons in the prose, with their conditions named.

8. **Minor: wrong language count in M01.**
   - Text at fault: "non-English audio-visual training sets … 9 in MuAViC [3]".
   - Evidence: MuAViC's 9 languages include English (Sec. 1), so it has 8 non-English languages.
   - Fix: "8 in MuAViC".

9. **Minor: an inference is stated as fact.**
   - Text at fault: "the off-the-shelf A1 and A2 were not trained on the paper's interfering-speech simulation" and "the paper's own audio-only model from the same setup" (Verdict, claims bullet 1). linkedin.txt goes further with "the paper's own noise-trained audio-only model" and "baselines that were never trained on interfering speech".
   - Evidence: the paper never states what A1 and A2 were trained on. Table 2 only leaves their fine-tuning cell empty. That A3 received the interferer augmentation is inferred from Sec. 3.1, as extra.json verification_status itself admits.
   - Fix: "Table 2 marks A1 and A2 as not fine-tuned, so they did not see the interferer simulation; A3 is fine-tuned under the Sec. 3.1 augmentation". Use the same wording in linkedin.txt.

10. **Minor: the rebuttal of the visual-only claim is weaker than the data allows.**
    - Text at fault: "V1 (41.34%) beats A1 only at −5 dB; at 0 dB A1 gives 24.48% and 27.41% (Table 2)".
    - Evidence: across the 5 audio-only models and 8 noisy conditions, V1's 41.34% is lower in 20 of 40 cells<!--calc-->. It wins against A5 in all 8, A4 in 5, A3 in 3, and A1 and A2 in 2 each. That makes "almost all" (Sec. 4) an overstatement by half.
    - Fix: state the 20-of-40 count with `<!--calc-->`.

11. **Minor: a text-extraction artefact inside a quotation.**
    - Text at fault: "the first-ever A VSR dataset for Vietnamese" (M01).
    - Fix: "AVSR". The location is the contributions list at the start of Sec. 2 (page 2), not Sec. 1.

12. **Minor: the LinkedIn text inherits findings 1 and 9.**
    - Text at fault: "the first audio-visual speech recognition corpus and test set for Vietnamese" and "rates the corpus ahead as a first for the language".
    - Fix: narrow the claim to a sentence-level, in-the-wild corpus with a public test set, and word the baseline-training point as in finding 9.

Checked with no finding: English only. No banned or pipeline words before the Appendix or in the JSON values. No M12 section. `short` has no slot codes. Body 6,947 characters. Years and venues in the References are correct.

Count: 12 findings (2 major, 10 minor).
