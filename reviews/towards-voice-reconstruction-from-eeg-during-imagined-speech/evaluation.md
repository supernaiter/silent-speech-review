# Evaluator: a language model separate from the writer

Review: `towards-voice-reconstruction-from-eeg-during-imagined-speech.md` (Lee et al., NeuroTalk, AAAI 2023, arXiv 2301.07173). Date: 2026-12-01.
Checked against: target `source/text.txt` (wiki arxiv-2301.07173), the released code (NeuroTalk repo copy: `matlab/vector_embedding.m`, `matlab/proc_multicsp.m`, `config.json`, `train.py`, `eval.py`, `modules.py`), the M03/M06/M11/M12 audits and prior-decision files, and the source text of Angrick 2021, Clayton 2020, Lee 2022 (arXiv 2112.08569), Lee 2021 EEG-Transformer (arXiv 2112.09239), DAL, Gaddy and Klein 2021, Kim 2025 and Xiong 2025. DOIs checked on Crossref.

## Findings

### 1. must-fix: "numcsp = 4" is not a code/paper inconsistency
- Location: "Where the claims outrun the evidence", bullet 4; notes.json k3; claims.md row 23.
- Evidence: `proc_multicsp.m` takes `nComps` as "the number of Patterns for each class" and returns `w = zeros(nChan,size(way,1),nComps*2)`, keeping `lam([1:nComps,end-nComps+1:end])`. That is, it keeps both ends of the eigenvalue spectrum. With `numcsp = 4` and 13 one-vs-all classes this gives 13 × 8 = 104 filters. That is exactly the paper's "104 features × 16 time segments, where the features consist of 13 classes× 8 CSP features" (§Architectures). The code agrees with the paper.
- Fix: delete the "8 CSP features per class … sets numcsp = 4" half of the bullet and fix k3 in notes.json.

### 2. must-fix: the chance-CER numbers (75–225%, "75% of always emitting TV") do not use the code's metric, and "fails" overstates
- Location: Verdict, last sentence; "Where the claims outrun the evidence", bullet 2; verdict.json `position`; extra.json `open_items` ("takes CER over the class transcripts in config.json").
- Evidence:
  - In `train.py`, `cer_recon = CER(transcript_recon, gt_label)` with `gt_label = args.word_label[...]`. The config labels are `"STOP|"`, `"T|V|"`, `"AMBULANCE|"` and so on. The predictions are HuBERT greedy-CTC strings, which use `|` as the word separator (`modules.py` GreedyCTCDecoder).
  - With reference `STOP|` (5 characters), emitting the transcript of a trained class gives these CERs: TV 60%; CLOCK, PAIN, WATER, YES and "P|ME" 80%; HELLO, LIGHT, TOILET and empty/silent 100%; HELP|ME 120%; THANK|YOU 160%; AMBULANCE 180%. So the range is 60–180%, not 75–225%. The writer's numbers come from stripping `|` (`STOP` vs `TV` = 3/4). The open item claims config transcripts were used, which contradicts the figures.
  - Under a uniform-random choice among the 12 trained outputs, the expected CER is ≈103% (inference). The reported 83.06 ± 14.54% is below that and above the best fixed-word output (60%).
  - "Much lower than chance" is therefore undefined and unshown, but under the most natural chance (random class) it is not false.
- Fix: recompute with the code's strings: "60–180% (inference, CER on config.json transcripts, `STOP|`)". Replace "fails as stated" with "is not shown". The authors define no chance. 83.06 ± 14.54% sits between the best single-word output (60%) and a random-class output (≈100%), so a classifier biased toward "TV" would match it (inference). Keep the CSP-leak half, which is correct (see Verified). Update the bullet, the Verdict, verdict.json and open_items together.

### 3. should-fix: M12 "behind" is behind invasive work only; the scalp-EEG priors have no null, and the null count includes Clayton wrongly
- Location: M12 section; Verdict sentence 3; Appendix M12 tally.
- Evidence:
  - Clayton et al. 2020 is counted under "null_or_chance_reference" (M12 audit `prior_screen`). Its chance levels are for classification only (§5.1–5.2, Conclusions "greater-than-chance accuracy"). Its regression (§5.3, Table 5) reports log-spectral distortion with no null.
  - The other scalp-EEG prior, Krishna et al. arXiv 1908.05743, is not in the null list.
  - So none of the scalp-EEG synthesis priors uses a null. The condition is met by ECoG/sEEG work: Martin 2014 (covert), Herff 2019 (overt) and Angrick 2021 (imagined).
  - The ≥3 rule is still met in the declared M06 population, and the yardstick matches M06/M11, which use the same 13 priors. The text does not say that the comparison crosses the invasive/EEG line, and only 2 of the 3 named works are non-overt.
- Fix:
  - Write the null count as "at most 9" or note that Clayton's chance applies to classification.
  - Add one sentence: "The two scalp-EEG priors (Clayton [5]; Krishna 2019) score reconstruction without a null; the condition is met by intracranial work (Martin [4], covert ECoG; Herff [11], overt ECoG; Angrick [6], imagined sEEG), and a null reference does not depend on the sensor."
  - In the Verdict, name Angrick's condition: sEEG, one participant, imagined, model trained on audible speech.
  - Optionally add that the target cites Angrick et al. 2021 (reference list, "Angrick, M.; Ottenhoff, M. C.; Diener, L. …"). The authors knew the null precedent, which strengthens "behind".

### 4. should-fix: the setting boundary differs across slots without justification
- Location: Appendix (M02 vs M06/M12 inclusion rules).
- Evidence: M02 counts precedents from any signal (ultrasound, video, EMG), while M06/M11/M12 restrict to neural recordings. The rules require one setting definition, or an explicit justification for a narrower one. For M12 the choice matters: EMG, ultrasound and video synthesis studies are rarely scored against a null, so an any-signal population could weaken "behind".
- Fix: add one justification sentence in the M12 Appendix entry. For example: a null is needed only where the input may carry no speech information (neural recordings); articulatory-signal studies are excluded for that reason. Or recount over the M02 population.

### 5. should-fix: M06 state of the art is not like-for-like; Xiong et al. 2025 exists in the wiki and should be the EEG-imagined line
- Location: M06 "State of the art"; table M06 cell; extra.json open_items (Xiong noted there, but outside the text).
- Evidence:
  - Wairagkar 2025 is intracortical, 256 electrodes, one participant with ALS, attempted speech, open-vocabulary listener WER. The conditions are named, so the line is legitimate as the field-wide best, but it is not the setting of an EEG imagined-word paper.
  - Xiong, Ma, Li, "Synthesizing intelligible utterances from EEG of imagined speech", Frontiers in Neuroscience 19:1565848 (2025), doi:10.3389/fnins.2025.1565848, wiki `doi-10.3389-fnins.2025.1565848` / `pmc-12043648-*`. It covers scalp-EEG imagined speech, 13 valid subjects and Chinese words, and reports "the overall average intelligibility of each word exceeded 90%", with listener tests (2,715 evaluations) and MOS > 3.
  - It is closed-set like NeuroTalk, so the same classify-and-replay caveat applies.
  - Other later EEG imagined-to-voice work in the wiki: Park et al. arXiv 2512.22146 (EEG-to-Voice, spoken and imagined, no DTW).
- Fix: keep Wairagkar as the field-wide line and add Xiong 2025 [later] as the like-for-like line, stating its conditions: closed word set, listener forced choice, no null. Alternatively, say explicitly why Xiong is excluded. The "Kim 2025 … challenges remain" sentence can then go.

### 6. should-fix: M12/M11 state of the art (Kim 2025) omits metric and speech mode
- Location: M12 "State of the art"; table rows M11 and M12 ("[10] (2025): 36.83%, chance 11%").
- Evidence: Kim 2025 §IV-A: "When using EEG alone, the phoneme accuracy for overt speech was 36.83%". The figure is phoneme accuracy, for overt speech, and the audit's own SOTA row says "no imagined-speech result". As an M11 line (reference for trials without audio) it has no imagined number at all.
- Fix: write "phoneme accuracy 36.83%, EEG only, overt speech, 30 unseen sentences, 15 participants, chance = most frequent phoneme (11%); no imagined-speech figure". For M11, use "–" or a line with an imagined result (Angrick 2021 DTW correlation 0.32 vs 0.17 null).

### 7. should-fix: CTC-through-the-scorer critique is fair, but the "part of the gain is fit to the scorer" wording outruns the evidence, and the code location is wrong
- Location: M02 section, last paragraph.
- Evidence:
  - Fair reading: `train.py` uses the same frozen `HUBERT_ASR_LARGE` model (`model_STT`) for the CTC loss (`loss_ctc = criterion_ctc(emission_recon_ …)`) and for the reported CER (`cer_recon = CER(transcript_recon, gt_label)`).
  - `eval.py` only loads the bundle and writes transcripts into file names. It does not compute CER.
  - Table 2 "w/o CTC loss" also more than doubles mel RMSE (0.387 vs 0.175), which a scorer-only fit would not do (CTC weight 0.01, config `l_g`). That points to a single-run ablation instability as much as to scorer fit.
- Fix: write "NeuroTalk trains against and scores with the same frozen HuBERT (train.py), so the CER gain from CTC cannot be separated from fitting the scorer; the ablation's RMSE doubling (0.387 vs 0.175, Table 2) suggests the single-split runs also differ in other ways." Cite train.py, not eval.py.

### 8. should-fix: same-group priors incomplete; EEG-Transformer (first author's own 13-class study) is in the ledger but unnamed
- Location: M03 section; M12 "needed baseline" sentence.
- Evidence:
  - arXiv 2112.09239, "EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech" (Y.-E. Lee, S.-H. Lee; Dec 2021). It is in the M03 prior population (imagined trials only) and uses the same 13-class imagined and overt paradigm with 9 subjects: imagined 35.07%, overt 49.5% (§III-A).
  - Together with Lee 2022 [12] (46.54%, CSP+SVM) and DAL [2], it is a same-group prior. It also gives a second classify-and-replay baseline on the group's 13-class data.
  - The 46.54% figure is "pseudo-online" (1000 ms windows, 100 ms shift; arXiv 2112.08569 §II-C/III-A), not offline epochs, and comes from 9 subjects. NeuroTalk has 6 participants.
- Fix:
  - Name 2112.09239 as a same-group prior in M03.
  - In M12, write "the group's 13-class classifiers reach 35.07% (EEG-Transformer, offline) and 46.54% (CSP+SVM, pseudo-online), chance 7.7%".
  - Do not imply the same participants.

### 9. should-fix: "5-fold" is not contradicted by the code
- Location: "Where the claims outrun the evidence", bullet 4 (first half); Questions.
- Evidence: the paper says "divided in 5-fold into training, validation, and test dataset according to the random selection with random seed". `vector_embedding.m` does this: `randperm(100, 2*100/n_fold)` gives 20 validation and 20 test trials per class, with 60 for training, under seed 0. This is one 60/20/20 split, consistent with the text. What is missing is cross-validation, so the ± values cannot be fold spreads.
- Fix: replace the inconsistency claim with a plain fact: "One 60/20/20 split per class (seed 0, vector_embedding.m); no cross-validation, so the ± in Tables 1–2 are not fold spreads." This also sharpens the "What do the ± values denote?" question.

### 10. should-fix: M02 and M03 state-of-the-art lines are 2021 priors, not the best today
- Location: M02 and M03 "State of the art"; table cells.
- Evidence:
  - The M02 audit's own SOTA is a 2026 silent-EMG result (25.14% WER, Interspeech 2026). The review instead uses the Gaddy and Klein 2021 ablation, and extra.json open_items admits the swap. The ablation is good evidence for the effect of the auxiliary loss, but it is not "the best work now".
  - M03 uses DAL 2021 with no statement that no later work in the population does better.
- Fix: put the 2026 row (with its conditions) in the State-of-the-art line or table cell and move the Gaddy ablation into the evidence sentence. For M03, name the best later overt-to-imagined result in the 233 unscreened [concurrent]/[later] works, or state that DAL is kept as the deciding prior because no later work was screened.

### 11. should-fix: process notes in JSON; "read in full" claims inconsistent
- Location: extra.json `verification_status.reading` and `open_items`; Appendix "Read in full" lists.
- Evidence:
  - `reading` is a narrative of what was read ("Target read in full … Comparators read in the passages holding the cited designs"). That is a process note.
  - `open_items` mixes process notes with paper items. Process notes: "The M02 audit keeps the published state-of-the-art row … the review's M02 line uses the Gaddy and Klein ablation"; "Xiong et al. … is later … outside the prior population"; "Lee et al. (ACPR 2019) and Krishna et al. (ICASSP 2020) … absent from the wiki"; "Design counts are full-text pattern counts …".
  - The Appendix says "Read in full: [2], [4], [6], [13]" and so on, while `reading` says the comparators were read only in passages, and [13] only in its Abstract.
- Fix:
  - Make `reading` factual and consistent with the Appendix, or change the Appendix to "Read (cited passages)".
  - Keep only open items about the paper or the evidence: the chance definition, the ± meaning, CER for the silent class, whether the reported runs fit CSP with "stop", leave-one-subject-out numbers, and the Clayton null mis-tally.
  - Move the review-construction remarks out of the published JSON.

### 12. minor: arithmetic: 5.6% relative should be 5.9%
- Location: M03, "Without adaptation, imagined CER rises from 68.26% to 72.30% (Table 2), 5.6% relative (inference)".
- Evidence: a rise of 4.04 on 68.26 is 5.9%. The writer's 5.6% is 4.04/72.30, a reduction relative to the w/o-DA value.
- Fix: "5.9% relative (inference)", or reword as a reduction from 72.30.

### 13. minor: the M06 adversarial precedent is unnamed
- Location: M06 "Usual approach" ("1 an adversarial generator").
- Evidence: the single adversarial prior is Krishna et al. arXiv 1908.05743 (scalp EEG, MFCC regression and GAN; S-prior-decisions.json). It is the closest EEG precedent for NeuroTalk's GAN and is not named or cited in the text.
- Fix: name it, labelled as pattern match. No read is needed to name it, only to rest a verdict on it.

### 14. minor: the silent-class question can be partly answered from the code
- Location: Questions ("How is CER computed for the silent class?").
- Evidence: the silent class has reference `""` (config.json `word_label`). torchmetrics `CharErrorRate` pools errors over the batch, so silent-trial insertions add to the numerator with nothing added to the denominator.
- Fix (optional): state this as a fact. Keep the question only for whether silent trials enter Table 1.

### 15. minor: read budget (10 named reads plus target and code, against about 8)
- Location: Appendix "Read in full"; extra.json `reading`.
- Evidence: Lee et al. 2022 (arXiv 2212.02047, [13]) carries no verdict; it is only labelled [concurrent], and the JSON says only its Abstract was read. Herff 2019 is needed for the "≥3" naming in M12. The other reads all carry a verdict or a SOTA line. No wasted read materially affects the review. The missing read that would have mattered is Xiong 2025 (finding 5).
- Fix: none required beyond findings 5 and 11.

### 16. minor: quote capitalisation
- Location: "Where the claims outrun the evidence", bullet 2: `"Much lower CER than chance level"`.
- Evidence: the source reads "with much lower CER than chance level".
- Fix: lower-case "much".

## Verified correct (no change)
- The authors' concession is quoted exactly: "may be simply classifying the EEG as one of the training classes" (§Voice Reconstruction of Unseen Words, preceded by "Since we trained the model with limited words/phrases"). The class-template / replay critique is a fair reading. CSP is fit per class (one-vs-all; `proc_multicsp` 'one-vs-all' default). The discriminator has a class loss (`loss_d_real_cl`, train.py:379). The imagined target is the spoken recording of the same trial index (`e_tr` shared, vector_embedding.m).
- CSP leak: `vector_embedding.m` gathers training trials for all `num_class = 13` classes, including "stop", before `proc_multicsp`, so stop-specific one-vs-all filters enter the embedding. The generator and discriminator do not step on "stop" (`train_G`/`train_D` with `trainValid=False` for the unseen trials, train.py:108–125).
- Angrick 2021: 0.32 ± 0.26 vs chance 0.17 ± 0.22, DTW to the reference vocalization, null from non-speech-task segments.
- DAL: 48.41% vs 40.99% without overt data, which is 7.42 points; 8 subjects.
- Gaddy and Klein: 42.2% vs 51.7% without the phoneme loss.
- Lee 2022: 46.54 ± 9.37%, chance 7.7%, 9 subjects, class played as audio.
- Wairagkar: median WER 43.75%. The target's Table 1 and Table 2 values are reproduced correctly.
- "The target cites neither DAL nor Martin et al." is correct. The Proix et al. entry with Martin as co-author is a different work.
- M02, M03 and M06 "standard": these follow the rule. Each design has ledger precedents (3 aux-loss synthesis studies; 7 of 20 with overt data entering imagined decoding; 1 adversarial and 12 regression decoders). None of the three changes is shown with repetition, so "ahead" is excluded anyway. No counterexample found that would make any of them "behind".
- DOIs: all 12 resolve on Crossref with matching title, pages and volume, including AAAI 37(5) 6030–6038 and Nature 644(8075) 145–152.
- Tone: no disclaimers or model names in the review body. Positions are stated plainly. The only overstatement is "fails as stated" (finding 2).

## Required fixes by impact
1. Finding 1: remove the false numcsp inconsistency.
2. Finding 2: recompute the chance range (60–180%, random-class ≈100%) and change "fails" to "is not shown" in the Verdict, bullet, verdict.json and open_items.
3. Finding 3: state that M12 "behind" rests on intracranial priors; the EEG priors have no null; Clayton is miscounted.
4. Findings 5 and 6: add Xiong 2025 as the like-for-like M06 line; give Kim 2025's metric and mode.
5. Findings 7, 9 and 8: reword the scorer-fit claim, the "5-fold" claim and the same-group priors.
6. Findings 4, 10 and 11: justify the setting boundary, fix the SOTA lines and clean the process notes out of the JSON.
7. Findings 12–16: minor.
