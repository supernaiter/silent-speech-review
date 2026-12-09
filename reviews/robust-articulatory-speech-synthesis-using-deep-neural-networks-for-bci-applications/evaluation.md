# Evaluator: a language model separate from the writer

Review evaluated: `robust-articulatory-speech-synthesis-using-deep-neural-networks-for-bci-applications.md` (Bocquelet, Hueber, Girin, Badin, Yvert, Interspeech 2014, doi:10.21437/Interspeech.2014-449). Date: 2026-12-09.
Sources checked: the target's text (isca-bocquelet14_interspeech, Sec. 1-4 and reference list), Aryal and Gutierrez-Osuna 2016 (doi-10.1016-j.csl.2015.02.003, Sec. 2.2 and reference list), Wu et al. 2022 (arxiv-2209.06337, Sec. 4.1, 7.3, Table 3), Liu et al. 2024 (arxiv-2409.02451, Abstract, Sec. 4, Tables 1 and 3), Csapó et al. 2022 (doi-10.3390-s22228601, Sec. 1), the published review of Csapó et al. 2017 in the reviews repository, both topic audits, claims.md, slots, verdict.json, extra.json, and the DOI resolver (all 11 DOIs resolve to the cited works).
Mechanical checker on the current files: 0 FAIL, 0 WARN, body 6,789 characters.

Findings: 2 high, 5 medium, 9 low (16).

## High

### H1. M06 "ahead by design": the deciding priors are not read, and neural-network priors in the setting are missing
- **Location:** Verdict, sentence 3 ("the first network with more than one hidden layer among 15 earlier decoders"); M06 section; Appendix M06 entry; slots M06 note "first deeper network".
- **Evidence:**
  - Rule (a) needs the deciding priors read. The closest prior design, Kello and Plaut 2004 (a neural network for the forward mapping), was not read. Both the audit and extra.json `verification_status.open` say it was given a family "from the target's own description". The target calls it "a single-layer neural network" (Sec. 1). The concurrent Aryal and Gutierrez-Osuna paper says "a single-layer multilayer perceptron (MLP)" (Sec. 2.2). Both descriptions are second-hand, and "single-layer" does not say whether the network had one hidden layer or none.
  - Two neural-network ultrasound-to-speech priors are absent from the 15: Denby and Stone 2004 (ICASSP, pp. I-685-688), which Csapó et al. 2022 call "the earliest UTI-based direct synthesis study" (Sec. 1), and Denby et al. 2006 (MLP to LSF). The repository's published review of Csapó et al. 2017 (dnn-based-ultrasound-to-speech-conversion-...) names both as neural-network priors ("Denby and Stone 2004 (a simple neural network)", "an MLP to LSF in Denby et al. 2006"). Their layer counts are not established anywhere in this review.
  - Deep regression networks on articulatory data existed before 2014-03, but in the inverse direction. Uria et al. 2012, "Deep Architectures for Articulatory Inversion", is in the collection (isca-uria12_interspeech) and was excluded as inversion. The concurrent paper the writer read cites Uria et al. 2012 and Zen et al. 2013 (DNN TTS) as the models for a DNN forward mapping. Under SKILL step 4, a component that existed elsewhere and is first made to work for this task is `ahead` only under rule (b) or (c), not under rule (a) alone.
  - The authors' own definition sets the bar higher than the review's: "Compared to simple neural networks, DNNs have more than one or two hidden layers" (Sec. 2.3). They also say back-propagation "could not converge with more than 2 layers". On the authors' terms, the design difference is 3 hidden layers against 2 or fewer. Fig. 1 holds the 2-layer accuracy, but the review does not report it.
- **Fix:** Read Kello and Plaut 2004 and Denby and Stone 2004, or Denby et al. 2006, for their hidden-layer counts, and add both ultrasound papers to the population. If either has 2 or more hidden layers, drop the "first" claim. If they cannot be read, the design leg does not meet rule (a). Remove "the first network with more than one hidden layer" from the Verdict and the slot note, and judge M06 on the result leg alone (see H2). In either case, say in the M06 section that deep regression networks were already used for EMA inversion [Uria et al. 2012] and for TTS acoustic mapping, so the step is a transfer into this task.

### H2. M06 "ahead by result" is not on a like-for-like prior condition and counts M12's protocol a second time
- **Location:** M06 section, last paragraph ("Verdict: ahead, by design and by result on the matched noisy condition"); Verdict sentence 2 ("both are ahead").
- **Evidence:**
  - On the only condition the field used at the time (clean measured input), the GMM baseline is significantly better on phones: 75.68% against 71.13%, P < 10^-3 (Sec. 3.1.2, "The GMM performed slightly better than the DNN in the objective evaluation (P < 10-3)"). Listeners show no difference (P > 0.3).
  - Rule (b) asks the paper to beat "the best prior value". No prior work reported a value at SNR 10, which is the M12 claim itself. The 44.54% and 32.27% are the authors' own re-run of the trajectory GMM, not a prior value. The noisy lead is the same evidence that earns M12 its `ahead`, so it is counted twice.
  - The review itself says the GMM baseline is weakened for this test. Under "claims outrun" it says the GMM "commits to one Viterbi mixture sequence (Sec. 2.2)" and that model family is not separated from that choice or from noise-aware training. A result the review calls confounded cannot also carry `ahead` by result.
  - There is a second uncontrolled difference: the DNN predicts 3 stacked acoustic frames, while the GMM uses one frame plus its derivative (Sec. 2.1).
- **Fix:** Set M06 to `standard` and give the robustness advantage to M12 and to the Verdict. A suggested Verdict wording: "the deep mapping matched the GMM for listeners and trailed it on phones on clean input, and degraded far less when noise was added at test". If M06 stays `ahead`, the M06 section must say plainly that clean input favours the GMM (75.68 against 71.13, P < 10^-3) and that the lead exists only under the paper's own noise protocol against its own baseline re-run. Verdict sentence 2 ("both are ahead") changes with either choice.

## Medium

### M1. Standing "level with the best" overstates the clean result
- **Location:** Verdict sentence 1; verdict.json `standing.at_publication`, `basis`; `short` ("Level with the best prior method on clean articulatory input").
- **Evidence:** Sec. 3.1.2: GMM 75.68%, DNN 71.13%, P < 10^-3. The phone gap is 4.55 points<!--calc-->. Listeners: 66.59% against 69.77%, P > 0.3. The comparator is the authors' re-implementation of Toda et al. 2008 on PB2007, not a published prior value. The `prior_best` field does not say so.
- **Fix:** Use "below the best on phone accuracy, level for listeners" (or `at_publication: "below the best"`, with the listener tie in `basis`). Label the comparator as "the authors' run of the trajectory GMM [2] on the same folds". Change `short` to match, for example: "Matched a GMM baseline for listeners but trailed it on phones on clean EMA; far more robust when noise was added at test. One speaker, synthetic noise."

### M2. The "about five times the fold spread" comparison uses the SD from the wrong condition
- **Location:** M06 section, "at SNR 10 its lead of 14.05 points is about five times its fold spread of 2.75 points<!--calc-->"; claims.md row 12.
- **Evidence:** 2.75 is the DNN's SD on clean input ("ensuring an accuracy of 71.13 ± 2.75%", Sec. 3.1.1). The SNR-10 SDs of the DNN and the GMM are given only as error bars in Fig. 4 and are not in the text. The arithmetic is right (58.59 − 44.54 = 14.05; 14.05 / 2.75 = 5.1<!--calc-->), but it divides a noisy-condition difference by a clean-condition SD of one system. A fold SD is also not a run or seed spread. The significance test the authors report is P < 10^-4 across SNRs (Sec. 3.3).
- **Fix:** Cite the authors' test: "the DNN was better across SNRs (P < 10^-4, Sec. 3.3)". Alternatively, read the SNR-10 SDs from Fig. 4 and state them for both systems. Otherwise drop the ratio.

### M3. The state-of-the-art line leaves out a deciding condition and a later, stronger result
- **Location:** Verdict sentence 1; M06 "State of the art"; slots M06 `sota`; standing `today`.
- **Evidence:**
  - Wu et al. 2022 is confirmed at 18.5% listener WER (Table 3, "Human 18.5"; 70 English-speaking listeners, 120 transcriptions per model, open vocabulary, MNGU0, 60 test utterances). Its input is not EMA alone. "we concatenate them with estimated F0 sequences extracted using CREPE", taken from the real speech, and the palate location is estimated (Sec. 4.1). The target used constant or null pitch (Sec. 2.5.3), and an implant user would have no recorded audio to take F0 from.
  - A later result on the same corpus exists: Liu et al. 2024 (arXiv 2409.02451). On MNGU0 its DDSP vocoder reaches 6.67% WER, scored with Whisper-Large ASR rather than listeners, from EMA plus F0 and loudness. The ground-truth audio scores 6.59% and the HiFi-CAR baseline 8.31% (Table 1, Table 3). This is ASR WER, not listener WER, so it does not replace 18.5% on a like-for-like basis, but it is the best EMA-to-speech intelligibility figure in the collection.
- **Fix:** Add the condition: "from EMA plus F0 estimated from the recorded audio". Add one clause: "Liu et al. 2024 report 6.67% ASR WER on the same corpus with F0 and loudness supplied [later], near the 6.59% of the real recordings". Add the reference.

### M4. The prior population is incomplete, so the family counts and the denominator 15 are off
- **Location:** M06 "Usual approach"; Appendix M06 entry; slots M06 `field` "(11 of 15)"; M12 "15 of 15".
- **Evidence:** The reference list of the concurrent Aryal and Gutierrez-Osuna paper, which the writer read, names several forward-mapping decoders from measured EMA before 2014-03 that are not in the 15:
  - Toda, Black and Tokuda 2004 (SSW5, GMM mapping from articulatory movements to spectrum);
  - Nakamura, Toda, Nankaku and Tokuda 2006 (ICASSP, phonetic information in that mapping);
  - Aryal and Gutierrez-Osuna 2013 (ICASSP, articulatory inversion and synthesis);
  - Felps, Geng and Gutierrez-Osuna 2012 (IEEE TASLP, concatenative synthesis in the articulatory domain).

  Aryal and Gutierrez-Osuna 2014 (ICASSP, accent conversion through cross-speaker articulatory synthesis, May 2014) falls in the [concurrent] window and is missing from that list. Denby and Stone 2004 and Denby et al. 2006 are also missing (H1). With these added, GMM regression likely becomes the most frequent family. That contradicts the Appendix wording "no single dominant family" and supports the review's own sentence that the GMM is "the standard".
- **Fix:** Add these studies with include or exclude decisions. Recount the families and both denominators (M06 and M12), and update the "Usual approach" sentence and the table cells. If they cannot be dated or confirmed, list them in the Appendix as cited by [8] and keep them in the counts as "no source text", following the lesson on known studies.

### M5. M12: unread priors inside "0 of 15", an unsupported claim about later work, and a state-of-the-art line outside the setting
- **Location:** M12 section ("All 15 earlier decoders ... were scored on clean input only"; "No later study in the setting repeats the noise sweep (Appendix)"); M12 "State of the art"; slots M12 `sota`.
- **Evidence:**
  - 2 of the 15 (Toda et al. 2008 and Kello and Plaut 2004) were not read, yet they are counted as clean-only. Absence claims need read priors.
  - The authors' own statement (Sec. 1, "to date, there has been no evaluation of the performance of articulatory models in the case of noisy input signals") is credited correctly in the Verdict. It is the authors' claim, though, not independent confirmation.
  - "No later study ... repeats the noise sweep" rests on one keyword pattern with known-item recall 0.5 and a recall sample of 1 study. The inclusion rule is dated to the target's time and does not define a later population.
  - The state-of-the-art work (Anumanchipalli et al. 2019, ECoG) lies outside the declared setting; the Appendix itself says "the ECoG seed lies outside the setting". Its 0.54 dB MCD measures the cost of removing the articulatory intermediate stage, not robustness to degraded articulatory input.
- **Fix:** Read Toda et al. 2008 Sec. 4-5 for any test with estimated or perturbed articulatory input, or state the count as 0 of 13 read plus 2 cited and not read. Drop the later-work absence sentence, or bound it to the keyword search in the Appendix. Reword the state-of-the-art line as the nearest later step: "the acoustic stage was trained on ECoG-decoded kinematics [10], the noise-aware training this paper lacks". Do not present it as a measurement of the same test.

## Low

### L1. The twin-recording criticism is overstated and states an inference as fact
- **Location:** "Where the claims outrun", bullet 2.
- **Evidence:** Two repetitions exist for the 16 vowels, the 224 VCVs and the 109 CVC pairs, but the "117 sentences" were recorded once (Sec. 2.1). The shuffle unit is not stated (Sec. 2.5.1). If the shuffle was by frame, leakage would be worse than twin leakage. "Raising both systems' absolute scores" is the reviewer's inference.
- **Fix:** Write "each repeated item's twin may sit in training". Add <!--calc--> or rephrase as a condition ("would raise").

### L2. The SNR is a linear amplitude ratio, not decibels
- **Location:** Verdict sentence 3; M06 section ("SNR 10", "SNR above 20").
- **Evidence:** "the ratio of the peak-to-peak amplitude of each articulatory signal by the standard deviation of the filtered noise" (Sec. 2.4.1). Readers will take "SNR 10" as 10 dB.
- **Fix:** Define it once, for example: "SNR 10 (peak-to-peak amplitude over noise SD, Sec. 2.4.1)".

### L3. "Noisy 7-dimensional input" assumes where the noise was added
- **Location:** M12 section, "Noisy 7-dimensional input still gives 53.86%".
- **Evidence:** Sec. 3.3 says only "DNN-based mapping of DAE-reduced data (7 parameters) with and without noise addition". It does not say whether the noise was added to the 12 coordinates before reduction or to the 7-unit code.
- **Fix:** Write "Reduced input with noise", and add a question for the authors about where the noise was injected.

### L4. Claim-table quotes do not carry three claims
- **Location:** claims.md rows 5, 6 and 25.
- **Evidence:**
  - Row 5 assigns Kello and Plaut [5] to "one hidden layer" with no quote.
  - Row 6 supports "the GMM [2], also applied to surface EMG [6]" only with "form non-speech data to speech" (insufficient quote).
  - Row 25's quotes (the list of seven conditions and the not-intelligible option) do not contain "10 vowels or 10 consonants". The supporting text is Sec. 2.5.3, "10 French vowels ... and 30 vowel-consonant-vowel (VCV) pseudo words made of the 10 consonants". The extra "not intelligible" option means chance is at most 10%.
- **Fix:** Replace the quotes with ones that carry the claims. Mark row 5 as resting on the target's description, or remove the claim per H1.

### L5. The table cells repeat their counts
- **Location:** 13-components table, M06 "Parallel-data mapping (11 of 15) (11)"; M12 "Clean input only (15 of 15) (15)".
- **Fix:** Remove the count from the slots `field` text, or set the rendered count once. Recount after M4.

### L6. Page ranges are missing from the references
- **Location:** References 3, 4, 6, 9.
- **Evidence (from the DOI records):** Wu et al. 2022, pp. 779-783; Engwall 2005, pp. 1909-1912; Toth et al. 2009, pp. 652-655; Toutios and Narayanan 2013, pp. 2738-2742.
- **Fix:** Add the page ranges in refs.json and rebuild.

### L7. Process wording in the JSON
- **Location:** extra.json `verification_status.quotes` ("all notes.json quotes found in the source texts") and `open[0]` ("their source texts are not in the collection").
- **Evidence:** The writer lessons ban file and tool names and process notes in JSON values.
- **Fix:** Use "all quotes match the cited sources". Keep the open item as the substance, for example "Toda, Black and Tokuda 2008 and Kello and Plaut 2004: mapping family taken from the target's Sec. 1 description".

### L8. Missed confound: the training data of the objective recogniser
- **Location:** "Where the claims outrun" / "Questions for the authors".
- **Evidence:** "an HMM-based phonetic decoder trained on the spectral data of the reference speaker" (Sec. 2.5.2). The paper does not say whether its training excluded the test-fold utterances. If it did not, both systems' phone accuracies are optimistic, the clean gap is unaffected in sign, and the absolute values against 85.77% for natural audio are inflated.
- **Fix:** Add the question: "Was the HMM phone decoder trained only on training-fold utterances?"

### L9. The model-family claim leaves out the different output targets
- **Location:** "Where the claims outrun", bullet 1.
- **Evidence:** Sec. 2.1: 3 stacked acoustic frames are used for the DNN, and one frame plus its derivative for the GMM. "Contextualized" articulatory input is used, with the window not given. This is a second difference between the two systems besides model family (see H2).
- **Fix:** Add a short clause to bullet 1: "and the two systems predict different acoustic targets (Sec. 2.1)".

## Checks that passed
- Numbers in the review match the target: 71.13 ± 2.75; 75.68 ± 1.27; 69.77 and 66.59; 85.77 and 87.95 (not used); P < 10^-3 and P > 0.3; 25,920 and 274,560 parameters; SNR-10 values 58.59 and 44.54 (objective) and 59.32 and 32.27 (listeners); 53.86 for 7 DAE parameters; P = 0.01 and P > 0.2; DAE 7 against PCA 9 parameters for 60% accuracy; 5 folds; 11 listeners; GMM above 60% only at SNR above 20.
- Direct quotes "More robust to noise" and "Compatible with real time applications" are exact substrings of Sec. 4, apart from the capital letter.
- The authors' own absence statement (Sec. 1) is credited, not presented as the review's finding.
- Chronology labels: Aryal and Gutierrez-Osuna (online 5 March 2015) is [concurrent] within the stated window, and Wu 2022, Anumanchipalli 2019 and Bocquelet 2016 are [later]. None is treated as prior work.
- The model-size selection on cross-validation results (Sec. 3.1.1, 3.1.2; no separate validation set is described) and the 7-unit bottleneck point (reduced-then-recovered 12-D input, Sec. 2.4.2) are supported by the text.
- No pipeline vocabulary before the Appendix. <!--calc--> marks are present on the reviewer's ratio and chance level. `short` has no slot codes. No Japanese and no tool or model names were found in the md or the JSON.

## Scores
- Procedure: 6/10. The M06 deciding priors were not read, the population misses priors named in a paper the writer read, and the same evidence was counted for two `ahead` verdicts.
- Final text: 7/10. The numbers are accurate and the criticisms are well placed, but the standing and the M06 verdict overstate the paper against its own GMM baseline.
