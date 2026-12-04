# Evaluator: a language model separate from the writer

Review: watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling (Hong, Kim, Choi, Ro, CVPR 2023; wiki cvf-hong23-wol, sc_text.txt and paper.pdf; first public arXiv:2303.08536, 2023-03).
Sources opened: target sc_text.txt; wiki texts of arxiv-2102.06657, arxiv-2412.17129, arxiv-2508.07608, arxiv-2605.01673, arxiv-2504.18539, arxiv-1907.04975, arxiv-2204.01725, arxiv-1811.05250, doi-10.1109-tcyb.2013.2250954, isca-seymour05_postfusion, isca-yoshida10-twolayer, arxiv-2205.02058, arxiv-2109.06692; released code /tmp/opencode/AV-RelScore (commit 17b9f02) and /tmp/opencode/AVSR-linked (github.com/ms-dot-k/AVSR, commit 2a287f5); Crossref for all 18 DOIs.

Count: 4 High, 8 Medium, 7 Low (19 findings).

Body length is 6,991 of 7,000 characters. Every fix below is worded to replace existing text. The last section lists cuts that free room.

---

## 1. High: novelty boundary misses a direct audio-visual precedent for lip occlusion in training and test

- **Location:** Verdict sentence 2 ("Lip occlusion is new against the 134 earlier AVSR decoders"); M03 Usual approach ("Lip reading had the idea"); M12 ("none occluded the lips"); Appendix M03 "Any-signal counterexample: [2]"; slots M03/M12 notes; verdict.short ("Lip occlusion in AVSR training and tests is new").
- **Evidence:** Afouras, Chung, Zisserman, "My lips are concealed: Audio-visual speech enhancement through obstructions" (Interspeech 2019, arXiv:1907.04975, wiki arxiv-1907.04975). It is prior to the target and not cited by it (target reference list checked). Its abstract says: "The model is trained by blending audios, and by introducing artificial occlusions around the mouth region that prevent the visual modality from dominating". Fig. 3 is captioned "Example frames of occluded videos used during training end evaluation". So an audio-visual speech model was trained and tested with synthetic mouth occlusion four years before the target. The rules count precedents from any signal. The M03 inclusion rule searches only lip-reading decoders for counterexamples, so this audio-visual enhancement work was missed.
- **Fix:** Name it as an any-signal precedent in M03 and M12, and add it to the Appendix as a counterexample. Label it a missed citation: it is prior and the target does not cite it. Reword the Verdict so the claim is limited to recognition, e.g. "Lip occlusion is new among the 134 earlier AVSR decoders (Appendix), but mouth occlusion in audio-visual enhancement training and tests [new], face-patch occlusion in lip-reading training [2], ...". Do the same for verdict.short ("...new for AVSR...").

## 2. High: a same-group prior trains with visual corruption, but the Appendix says none does

- **Location:** Appendix, population bullet: "Same-group earlier papers checked: [15], [16], [17], [14]; none trains or tests with visual corruption...". Also M03 Usual approach, which presents Cutout [2] as the lone lip-reading precedent.
- **Evidence:** [16] is Kim, Yeo, Ro, AAAI 2022 (arXiv:2204.01725). It has the same senior author and second author Minsu Kim. Its implementation section says: "For training the word-level lip reading, data augmentation including random horizontal ﬂipping, random erasing, and mixup ... is applied". Random erasing is a zeroed spatial patch in training, the same corruption class as Cutout. Random erasing or Cutout was also routine in lip-reading and lip-to-speech training before 2022-09: LRWR (arXiv:2109.06692, Table 3 "CutOut") and SVTS (arXiv:2205.02058: "random erasing with a probability of 0.5"). The same-group prior counts must report this.
- **Fix:** Correct the Appendix to say that [16] trains word-level lip reading with random erasing. Count it as a same-group any-signal precedent for M03. In M03, change "Lip reading had the idea: Cutout zeroes a random face patch in training [2]" to something like "Patch erasure was routine in lip-reading training, including the authors' own [16] and Cutout [2]".

## 3. High: the state-of-the-art line for the target's occlusion protocol is out of date

- **Location:** M03 and M06 State of the art; Verdict context; 13-components table cells M03 and M06 ("[5] 9.5% vs 11.3%"); audit state_of_the_art for M03 and M06 (watch-or-listen keys); refs note for [5].
- **Evidence:** DPC-Net (Xu et al., arXiv:2605.01673, 2026, [later]; wiki arxiv-2605.01673) is among the candidates of both audits. Its Table VI ("AVSR robustness evaluation under joint audio-visual corruption on LRS2") gives, for Occlusion at −5 dB: AV-RelScore 11.3, AV-RelScore† 10.8 (re-trained under DPC-Net's protocol), and DPC-Net 9.1. For Noise + Blur at −5 dB: AD-AVSR 9.5 and DPC-Net 9.0. Its Table VII reports five runs, mean ± SD, "AVSR LRS2 −5dB AD-AVSR 9.44±0.13 9.05±0.12". DPC-Net therefore beats AD-AVSR, includes a re-trained AV-RelScore control, and reports repetition, which AD-AVSR does not.
- **Further problem with AD-AVSR:** AD-AVSR's AV-RelScore entries appear to be copied from the target, not re-run. The occlusion row 4.2/4.4/5.2/6.4/11.3 matches target Table 1 to rounding. Its noise row (−5 dB: 11.2) disagrees with target Table 1 (11.79). So "9.5 vs 11.3" compares AD-AVSR on its own regenerated test sets with AV-RelScore on the authors' original sets, which the README says may differ.
- **Fix:** Replace the M03 and M06 State of the art lines and table cells with DPC-Net. State the conditions: LRS2, target occlusion, babble −5 dB, 9.1% vs 10.8% for re-trained AV-RelScore (11.3% as published), five-run mean 9.05 ± 0.12 vs AD-AVSR 9.44 ± 0.13. State DPC-Net's training data and LM from its text. Mark it [later]. Keep AD-AVSR only as a secondary entry, or drop it.

## 4. High: the M12 state-of-the-art line misstates Lin and Harte's conditions and is not a state-of-the-art value

- **Location:** M12 State of the art ("add effective SNR gain at 0 dB pink noise and held-out occlusion: AV-RelScore gains 4.0 dB on LRS2 and 2.3 dB, the lowest of three, on LRS3"); table cell M12 "[6] 4.0 dB effective SNR gain (LRS2)"; audit M12 state_of_the_art metric "effective SNR gain at 0 dB pink noise and held-out inpainted lip occlusion".
- **Evidence:**
  - In arXiv:2412.17129, effective SNR gain (Sec. IV, Fig. 1) is measured across pink-noise SNRs with no occlusion, referenced to audio-only WER at 0 dB. The occlusion test is a separate experiment (Sec. V, Table I, pink noise 0 dB only). The line merges the two.
  - The value shown, 4.0 dB, is AV-RelScore's own figure, not the best. AVEC is highest: "the highest effective SNR gains, at 6.1 dB on LRS2 and 4.4 dB on LRS3" (Sec. IV-A).
  - The metric (dB of SNR gain) is not WER, and the compared systems were trained on different data (Auto-AVSR 3,448 h, AVEC 818 h, AV-RelScore per corpus). The rules require naming the deciding conditions.
- **Fix:** Rewrite along the lines of: "Lin and Harte (2025) [6] [later] measure effective SNR gain against audio-only WER at 0 dB pink noise, without occlusion: AVEC leads with 6.1 dB (LRS2) and 4.4 dB (LRS3); AV-RelScore has 4.0 and 2.3 dB (training data differ: 818 h vs per-corpus)." Put "AVEC 6.1 dB effective SNR gain (LRS2), [6]" in the table cell and the audit, and keep occlusion out of this metric.

## 5. Medium: the M03 state-of-the-art line does not measure M03's own step, and held-out evidence that qualifies "narrow" robustness is missing

- **Location:** M03 State of the art and its last paragraph ("The robustness is narrow: ... 65% relative [6] ..., close to Auto-AVSR in the same test (3.5% to 6.1%)").
- **Evidence:**
  - CAV2vec (ICLR 2025, arXiv:2504.18539, [later]; in the M03 audit candidates) trains with visual corruption "following Hong et al. (2023)". It evaluates on corruption types unseen in training (Sec. 4.1: "In evaluation, we apply unseen ... occlusion by hands, pixelated face"). Its Table 1 (LRS3, N-WER) gives re-implemented AV-RelScore (437M) 5.9 on seen object occlusion plus noise, 6.1 on hands occlusion and 5.8 on pixelated face. CAV2vec scores 5.1, 5.2 and 5.1. Corruption-modeling training is the M03 step, and this is the direct held-out test of it. AD-AVSR's and DPC-Net's gains come from architecture.
  - The "narrow" inference compares relative rises from very different starting points: AV-RelScore 13.0 vs Auto-AVSR 3.5 at 0 dB pink noise (Lin and Harte Table I). The rules say differing starting points are not evidence. In absolute terms, AV-RelScore rises 8.5 points and Auto-AVSR 2.6.
- **Fix:** Use CAV2vec for M03 state of the art, with LRS3, N-WER over four noise types and five SNRs, and the held-out hands and pixelation conditions. Replace "The robustness is narrow ... close to Auto-AVSR" with a statement based on both studies, e.g. "Held-out occluder types cost little in CAV2vec's benchmark (5.9 to 6.1 N-WER) [new], but inpainted lip removal at 0 dB pink noise raises WER from 13.0% to 21.5% [6]". Cite the CAV2vec numbers from its Table 1.

## 6. Medium: "Five corrupted both streams" includes a study that corrupted the streams separately, and misses one that corrupted both

- **Location:** M12 Usual approach ("Five corrupted both streams [11] [12] [13] [3] [10] ... none occluded the lips"); Appendix M12 ("6 after hand check ... 5 with both streams corrupted ... lip occlusion ... 0 tests"); refs note for [11].
- **Evidence:**
  - Seymour, Ming, Stewart 2005 ([11]) add white noise to test audio (Fig. 3) and, separately, MPEG-4 compression or blur to test video (Figs. 5–6). The conclusion speaks of corruption "in either the audio or video streams". No joint condition is reported.
  - Yoshida and Nakadai 2010 (isca-yoshida10-twolayer, prior, in the 349 population) test low-resolution video (one-third and one-fifth resolution) with noisy audio down to −5 dB. Their real test clip "includes occlusion of the face". This study is not among the 6 hand-checked degraded-video studies.
  - The counts should become: degraded video at test 7, clean video 127, joint corruption 5 (Yoshida 2010 in, Seymour 2005 out). "None occluded the lips" needs the qualifier "except one face-occlusion clip (Yoshida 2010)", or a hand-check note explaining why that clip does not count.
- **Fix:** Correct the counts, citations and slot M12 `matched` (127 if accepted), and the Appendix lists. Change the [11] refs note to "audio or video corrupted separately".

## 7. Medium: "one run" is asserted, but the paper gives no run count

- **Location:** Verdict ("in one condition and one run"); M06 ("2.5% relative (inference), one run"); verdict.json position; row.json expert_take_long.
- **Evidence:** notes t33 says "No run count, seeds, confidence intervals or significance tests for Tables 1-3". The released training code seeds by process rank (train.py:71–73, `random.seed(args.local_rank)`), which does not show a single run either. The review's own Questions ask "How many training runs underlie each cell". Stating "one run" turns an unreported quantity into a fact.
- **Fix:** Replace "one run" with "no run count" in all places (same length).

## 8. Medium: "test sets cannot be regenerated / not reproducible" overstates the README

- **Location:** Verdict ("the test sets cannot be regenerated"); verdict.short ("test sets are not reproducible"); verdict.json position ("the released code cannot regenerate the test sets"); slots M12 note ("test sets not reproducible").
- **Evidence:** The README says regenerated data "may be different from the actual corrupted test datasets that we have used", and "Please request us ... the actual test datasets for the fair comparisons". LRS2_audio_gen.py fixes `random.seed(1)`. What is verifiable is that public regeneration may not match, the originals are available only on request, and the LRS2 audio script omits −5 dB (LRS2_audio_gen.py:10, `snrs = [0, 5, 10, 15]`; this part of the review is correct).
- **Fix:** Use "the public scripts may not reproduce the test sets (README), which are shared only on request" or a shorter equivalent, e.g. "released test sets are on request only".

## 9. Medium: the training code is released, so the occluder-overlap point is settled, and the JSON says otherwise

- **Location:** extra.json verification_status.open[0] ("Training code is not released ... inferred"); extra.json code and notes target.read.code ("corruption code only"); notes k3; M12 ("test occluders come from the training object set (Sec. 3.2.1; Visual_perturb.py)"); Questions ("Are test occluder objects disjoint from training objects?").
- **Evidence:**
  - The authors' model and training code is public at github.com/ms-dot-k/AVSR, which Lin and Harte footnote as the AV-RelScore system (arXiv:2412.17129, Sec. II-B, footnote 3). It includes train.py and src/data/visual_corruption.py.
  - Training occluders are drawn from `./occlusion_patch/object_image_sr` (visual_corruption.py:9–17, `self.occlude_imgs = os.listdir(d_image)`, `random.choice`). The test script uses the same coco_object folder (AV-RelScore README step 6; Visual_perturb.py:64). The overlap is therefore shown in code, not inferred, and the question to the authors is already answered.
  - The training code adds babble at `snr_levels=[-5, 0, 5, 10, 15]` (src/data/transforms.py:189), while Sec. 4.3 says "-5dB to 20dB". This is a paper/code discrepancy the review could raise.
- **Fix:** Cite the training code for the overlap. Remove or replace the occluder question, e.g. with "Training noise in the code stops at 15 dB, Sec. 4.3 says 20 dB: which was used?". Correct extra.json `code` and `verification_status` and notes k3. Avoid "unverified" wording in the JSON.

## 10. Medium: the Eq. 1 point is framed as if no suppression were possible

- **Location:** M06 ("Eq. 1, h(a, b) = a + a⊙b with scores in [0, 1], leaves a zero-scored feature unchanged (inference), yet Sec. 3.3 says corrupted representations 'are suppressed'").
- **Evidence:** The equation and quote are exact (Sec. 3.3: "h(a, b) = a + a ⊙b"; "...while the corrupted representations are suppressed"). With s ∈ [0, 1], a reliable feature is scaled by up to 2 and a corrupted one by 1. That is relative suppression of at most 2:1, never attenuation. By contrast, modality attention [7] uses softmax weights that sum to 1 (Zhou et al. Eq. 8–9) and can drive a stream toward zero. The "yet" sentence reads as though no suppression occurs.
- **Fix:** "Eq. 1, h(a, b) = a + a⊙b, never attenuates a feature: a zero score at most halves its weight relative to a fully reliable one (inference), unlike softmax modality attention [7]".

## 11. Medium: the Table 3 like-for-like wording implies Ma et al. used extra data

- **Location:** Claims section, bullet 2 ("[4] reports 3.7% and 2.3% with the same labelled data plus LRW").
- **Evidence:**
  - The target also initialises its front-ends from LRW (Sec. 4.2: "front-ends are initialized using a pre-trained model on LRW"). Ma et al.'s rows "Ours (raw A + V) LRW (157) + LRS2 (224) 3.7" and "LRW (157) + LRS3v0.4 (438) 2.3" are therefore the like-for-like settings, not ones with extra data. Ma's LRS2-only result is 4.2, which the target's 4.1 does beat.
  - Ma's LM uses 16.2 M words (LibriSpeech, LRS2, LRS3; Sec. 4). The target's LM adds VoxForge, TED-LIUM 3 and Common Voice. The LM difference favours the target, which strengthens the point, and the review should say so.
- **Fix:** "[4] reports 3.7% and 2.3% with the same LRW-plus-LRS2/LRS3 data and a smaller LM, so the clean state-of-the-art claim (4.1%, 2.8%, Sec. 5.4) fails". This is about the same length once "the language models also differ (Sec. 4.3)" is dropped.

## 12. Medium: the 9.5 vs 11.3 comparison needs both conditions named, if AD-AVSR is kept

- **Location:** M03 and M06 State of the art (AD-AVSR).
- **Evidence:** In AD-AVSR (arXiv:2508.07608, Table 2) the 9.5 and 11.3 sit in the "Occlusion" column at −5 dB (occlusion only, not occlusion plus noise). The target's ablation and headline 13.36 are occlusion plus noise. AD-AVSR reports no repetition and no LM, and trains with Cutout and audio noise (Sec. 4.1, "SpecAugment (Time Masking) and Cutout"). Whether it uses the target's patch corruption in training is not stated.
- **Fix:** If AD-AVSR stays anywhere, say "occlusion only, −5 dB babble, LRS2". This is superseded if Finding 3 is applied.

## 13. Low: "crop and flip at most" is too strong for all 134

- **Location:** M03 Usual approach ("train on clean video, with crop and flip at most").
- **Evidence:** The audit's own hand check says "arxiv-2202.07428 masks modalities in time". Modality dropout and masking are common in AVSR before 2022-09. The inclusion rule excludes them from "corruption", but the sentence says crop and flip are the most any study applies.
- **Fix:** "train without spatial or pixel corruption of the video" (shorter).

## 14. Low: the authors' own framing of occlusion training is not credited

- **Location:** M03 Usual approach.
- **Evidence:** Sec. 2.2 already says: "many works tried to model the occlusion during training so that the trained network can robustly perform on its given task [59–62]" (face, object and expression tasks). The rules require crediting what the authors say before criticising.
- **Fix:** Add a clause such as "as the authors note for face tasks (Sec. 2.2)", or fold it into the Finding 2 rewrite.

## 15. Low: an older frame-wise weighting without reliability measurements is missing from the M06 contrast

- **Location:** M06 ("The paper learns a sigmoid score per step and channel without reliability inputs").
- **Evidence:** Stewart et al. 2014 ([13], already cited): MWSP "does not require any specific measurements of the signal in either stream to calculate appropriate stream weights during recognition" and selects weights frame by frame (Sec. III). It is not learned, so the count of 5 learned deep designs stands, but it undercuts "without reliability inputs" as a distinguishing feature.
- **Fix:** Optional. Add "[13]" after "without reliability inputs", e.g. "as MWSP did frame-wise [13]".

## 16. Low: the variability count in the body has no tier

- **Location:** M12 ("12 of the 134 earlier studies report variability (Appendix)").
- **Evidence:** The rules say every count names its tier. The Appendix lists "variability estimate 12" without saying whether it was hand-checked.
- **Fix:** Add "(pattern match)", or state in the Appendix that it was hand-checked.

## 17. Low: M06 rests partly on two designs that were not read

- **Location:** M06 Usual approach ([8] gates, [9] reliability-guided recurrent integration); Appendix M06 "Read in full".
- **Evidence:** read_fulltext for M06 lists arxiv-1811.05250, arxiv-2102.06657, arxiv-2104.09482, arxiv-2508.07608 and doi-10.3390-s22155501. [8] (arXiv:2001.01656) and [9] (arXiv:2109.04894) are cited as designs but were not read. The verdict is `standard`, so the rule is not breached, but the design descriptions of [8] and [9] are unconfirmed.
- **Fix:** Confirm both from their text, or describe them only by the target's own citation (the target cites [53] = Yu et al. 2020).

## 18. Low: the Lin and Harte occlusion figure lacks two conditions

- **Location:** M03 ("under held-out inpainted lip occlusion at 0 dB, AV-RelScore rises from 13.0% to 21.5% WER, 65% relative [6]").
- **Evidence:** Table I and Sec. V-A specify LRS2, pink noise at 0 dB, and inpainting of the initial or middle third of each word's frames. "Pink noise" and "a third of each word" are missing. The quote "a 65% relative increase for both initial and middle occlusions" is exact.
- **Fix:** Add "pink noise" (one or two words).

## 19. Low: row.json fields are empty or generic

- **Location:** watch-or-listen-...row.json `en`.
- **Evidence:** task, key_result and limitations are "", and speaker, session and mode are "Not stated". The study is an offline, speaker-independent sentence-level benchmark on LRS2/LRS3 test sets (Sec. 4.1).
- **Fix:** Fill these in briefly, in English. For example, task "Sentence-level AVSR under joint audio-visual corruption (LRS2, LRS3)", key_result "13.36% WER on LRS2 at −5 dB with occlusion plus noise (Table 1)", mode "Offline".

---

## Checked and found correct (no action)

- **Quotes:**
  - "first attempt to analyze the robustness of deep learning-based AVSR under the corruption of multimodal inputs including lip occlusions" (Sec. 1). The review's reading, that the claim holds only through "including lip occlusions" given [3], [10] and the target's ref. 52, is correct.
  - "are suppressed" (Sec. 3.3), "well reflect the degree of corruption" (Abstract), "only considered acoustic corruption" (Sec. 3), "it is key" (Sec. 1): all exact.
  - UDP: "each experiment is performed in 5 folds with different adaptation samples and the mean performance is reported" (Sec. 4): exact.
- **Table values:**
  - Table 2: 20.15 → 13.70 → 13.36. 2.5% relative is correct.
  - Five of six clean-audio cells trail ASR: LRS2 occlusion 4.16 vs 4.17 is the only win.
  - LRS2 visual noise at −5 dB: V-CAFE 11.62 vs AV-RelScore 11.79. The contradiction of Sec. 5.1 holds; this is the only −5 to 5 dB cell where AV-RelScore is beaten.
  - Table 3: Conformer [24] 4.7/3.2. Ma 2021 Tables 3–4: 3.7 and 2.3 with an LM.
  - Lin and Harte: 13.0 → 21.5 and 65%; Auto-AVSR 3.5 → 6.1; 4.0 and 2.3 dB.
  - AD-AVSR: 9.5 vs 11.3 (Table 2, occlusion, −5 dB).
- **Code:** the LRS2 audio script stops at 0 dB and LRS3 includes −5 dB. The README test-set caveat is quoted correctly.
- **M03, 0 of 134 within AVSR:** Yu 2021 trains with cropping and flips only, and its blur and salt-and-pepper corruption is test-only. Yu 2022 corrupts test video only. Stewart 2014: "the models were trained using corruption-free audio and video data". Searches of arxiv-1809.02108 (Deep AVSR), arxiv-1911.04890, arxiv-2201.01763 (robust AV-HuBERT) and arxiv-2201.02184 (AV-HuBERT) find no occlusion, blur, erasing or Cutout. The count holds inside AVSR; Findings 1 and 2 concern the any-signal boundary.
- **Counts:** 128 + 6 = 134. 134 + 40 + 152 + 22 excluded + 1 target = 349. 55 of 69 is labelled as a mention count, and M06 `matched` is null. The M03 and M12 `matched` values are integers with denominators.
- **Dates and identity:** first public 2023-03 (arXiv:2303.08536). The prior window ends before 2022-09 and the [concurrent] window is 2022-09 to 2023-09. UDP (2022-08), V-CAFE (2022-07) and Yu 2022 (Sensors, 2022-07) are prior. Chang 2023 (arXiv:2302.10915) is correctly [concurrent]. paper_id `arxiv_2303-08536` follows the fill_row convention, and all five wiki aliases (cvf-hong23-wol, cvf-hong23-watchlisten, cvf-hong23-avrelscore, arxiv-2303.08536, doi-10.1109-cvpr52729.2023.01801) appear in the target reference and in extra.json.
- **DOIs:** all 18 resolve on Crossref to the stated titles and pages, including 10.1109/CVPR52729.2023.01801 (pp. 18783–18794), 10.1145/3728425.3759905 (AD-AVSR, pp. 3–11) and 10.1109/ICASSP49660.2025.10888423 (Lin and Harte).
- **Wording:** no Japanese, model names or process wording ("unscreened", "inherited" as process, "redrawn") in the review, compact.md, claims.md, notes, slots, verdict, row, refs or extra JSON. The word "Inherited." in slots notes is the slot-status term. The only "Triage 2026-11-26" strings are in entries of the reused, already-published M12 topic table that belong to other reviews.

## Cuts to offset additions (body is 6,991 of 7,000)

- **M06:** drop "The paper learns a sigmoid score per step and channel without reliability inputs, then runs a Conformer over the time-concatenated streams (Sec. 3.3)." This is a method description; about 150 characters.
- **Claims bullet 3:** drop "(inference)". It is a direct table read; about 12 characters.
- **M12:** "The authors concede that with clean audio the ASR model performs best (Sec. 3.1)." duplicates claims bullet 3's "(Sec. 3.1)" credit; merge them, about 80 characters.
- **M12 state of the art (Finding 4):** keep the rewrite to one sentence.
- **Verdict:** use "no run count" for "one run" (Finding 7, same length), and "on request only" for "cannot be regenerated" (Finding 8, shorter).
