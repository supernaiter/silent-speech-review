# Evaluator: a language model separate from the writer

Target: Ahn et al., "SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization", Interspeech 2024, arXiv 2406.12233v1 (2024-06-18). Date: 2026-12-07.

## What I confirmed

- First public date 2024-06 (arXiv v1, 18 Jun 2024). The window (prior before 2023-12, [concurrent] 2023-12 to 2024-12) is correct. USR (2411.02256) is correctly [concurrent] and USR 2.0 (2602.19316) is correctly [later].
- Table 1: Transcription Alignment 93.1 / 94.8 against SyncVSR 93.2 ± 0.1 / 95.0 ± 0.0. The "trivial" quote is exact (Sec. 4). Table 4: 43.2 → 30.7 (video, CTC on, Sync off → on).
- CM-Aux: L1 regression onto pretrained ASR/VSR features at 25 fps, jointly with the VSR loss (Sec. 4, Fig. 1 caption). The Table 5 ablation row "− audio, visual aux, time masking" is 35.0 ± 0.5 on LRS2, trained on LRW+LRS2.
- VCVTS: Lip2Ind trained with frame-level cross-entropy on VQCPC unit indices (Eq. 5). Choi et al. 2023: speech units as an additional target with frame-level cross-entropy, auxiliary to mel. Both are video-to-speech systems.
- Kim et al. 2023: speech units predicted only for the masked region (Sec. 3.1, indicator M_t).
- Auto-AVSR at 1,902 h: 23.5% LRS3 WER (its Table 4; LM marked in USR Table 5). The VSR model has 250.4 M parameters (Sec. 2.3). RAVEn Base has 41 M and Large 328 M parameters.
- USR at 433 + 1,326 h, with LM: 21.5%. USR 2.0 Huge at 656 + 2,649 h, without LM: 17.6%.
- Code: the first commit is 2024-07-07. The code uses vq_groups 2 × 320 codes, lambda_audio 10.0, adim 768 with 12 encoder and 6 decoder layers, and monitor="decoder_acc_val".
- The ninefold ratio is 1,459 / 157 = 9.3.
- All six DOIs resolve to the right titles at Crossref.
- No Japanese text and no model names appear in the outputs. check_review.py gives 0 FAIL and 1 WARN (read budget). Body length is 6,954 characters, so the fixes below must cut at least as much as they add.

## Findings

### 1. High: the state-of-the-art line names a WER that is not the lowest, without its deciding conditions
- **Location:** M02 `**State of the art:**`; M12 `**State of the art:**`; table cells M02 and M12; extra.json `state_of_the_art`.
- **Evidence:** The review gives USR 2.0 Huge at 17.6% as the state of the art. USR 2.0's own Table 7 (arxiv-2602.19316, the source the review read) lists lower LRS3 VSR WERs:
  - SynthVSR, 16.9% (6,720 h, LM; 2023, prior);
  - ViT3D-CM, 17.0% (90,000 h);
  - LP Conformer, 12.8% (100,000 h).

  ViT3D-CM and LP Conformer also appear in the target's own Table 3, so a reader sees lower values than the stated state of the art. The deciding conditions of the 17.6% result are missing from the text: Huge model, 656 h labelled + 2,649 h unlabelled (3,305 h), LRS2+LRS3 labels, VoxCeleb2+AVSpeech unlabelled (Sec. 4 / Table 7). The gap "3.9 points below SyncVSR's 21.5% with one" compares a no-LM Huge model at 3,305 h with an LM base-size model at 1,992 h. That is not like-for-like.
- **Fix:** Use this line (about the same length): "USR 2.0 Huge, 17.6% LRS3 WER without LM from 3,305 h of public video (2026) [7] [later], 5.8 points below SyncVSR's 23.4% without LM (inference); lower WERs use 6,720 to 100,000 h (SynthVSR 16.9%, LP Conformer 12.8%, both listed in [7])." Put the same conditions into the two table cells and into extra.json.

### 2. High: the M12 count of 33 of 35 is wrong, and the population includes non-systems
- **Location:** M12 `**Usual approach:**`; M12 verdict sentence ("2 of 35"); Appendix M12; slots.json M12 (n 35, matched 33); extra.json `run_spread_reported`; M12 audit.
- **Evidence:** u-HuBERT (arxiv-2207.07036, App. B.4, Table 15) reports LRS3 V-WER as mean ± SD over five fine-tuning runs (29.57 ± 0.29). It is in the 35, so spread is reported in 3, not 2. The 35 also contains studies that are not LRS3 lip-reading systems:
  - arxiv-2008.09586, an overview of audio-visual speech enhancement and separation (a survey);
  - arxiv-1907.04975, audio-visual speech enhancement;
  - arxiv-2104.02775, audio-visual speech separation;
  - arxiv-2005.03846, SBL: word-level LRW / LRW-1000, which mentions LRS3 only when comparing.

  This breaks the population rule ("decoders/systems only — exclude reviews").
- **Fix:** Remove the 4, giving 31 systems with spread in 3: "28 of 31 prior LRS3 lip-reading systems report one WER with no run spread". Update slots.json (n 31, matched 28), extra.json, the audit `counts_*` and `usual_approach_*`, and the Appendix. Name u-HuBERT among the spread reporters.

### 3. High: "the 5 recognizers with discrete units predict masked frames only" is contradicted by AV-HuBERT, and the deciding priors were not read
- **Location:** M02 `**Usual approach:**`; Appendix M02 ("the 5 recognizers with discrete units use masked frames"); extra.json `same_design_as_target.note`.
- **Evidence:**
  - AV-HuBERT (arxiv-2201.02184, Eq. 1) defines the loss "over the masked regions and optionally over unmasked ones (when α ≥ 0)".
  - App. D, Table D.1 ablates α = 1.0, which adds cross-entropy on every unmasked frame: 46.7 / 55.7 dev/test WER against 46.8 / 55.3 at α = 0. So a prior recognizer already tested all-frame discrete-unit cross-entropy and found no gain. This supports the "standard" verdict more directly than the video-to-speech priors do.
  - The statement about the 5 recognizers (AV-HuBERT, u-HuBERT, VATLM, Zhang et al. 2022, Kim et al.) is not backed by a reading in this review: papers_read_in_full has only Kim et al.
- **Fix:** Replace the clause with "the 5 recognizers with discrete units weight masked frames by default; AV-HuBERT's all-frame variant (α = 1) gives 55.7% against 55.3% LRS3 WER [n] (App. D)". Add arxiv-2201.02184 to `read_fulltext` (role prior). Correct the extra.json and audit notes.

### 4. High: the closest recognizer prior for the review's own "driver" is not named, and a JSON note is false
- **Location:** M02 body ("the driver is dense frame-level supervision from audio-derived labels"); Verdict; extra.json and audit note "CM-Aux is the one recognizer with an all-frame auxiliary audio loss".
- **Evidence:** Afouras et al. 2020, "ASR is all you need" (arxiv-1911.12747), is the target's [39] and the "KD + CTC" row in its Table 3. It minimizes "the KL-divergence between the teacher and student CTC posterior distributions or, equivalently, the frame-wise cross-entropy" at every frame, combined with CTC. This is the design the Transcription Alignment control reproduces: frame-level character targets from an ASR model on the paired audio.
  - Zhao et al. 2020 (arxiv-1911.11502) also distils at frame level.
  - Both are already among the 23 (distillation family), so the "one recognizer" note is wrong.
- **Fix:** In the M02 body, replace the CM-Aux-only sentence with "In recognition, KD + CTC already applies frame-wise cross-entropy on ASR character posteriors at every frame [n], and CM-Aux an all-frame L1 loss on ASR features [4]". Correct the extra.json and audit notes.

### 5. Medium: same-design priors are missing and the video-to-speech boundary is applied inconsistently
- **Location:** M02 `**Usual approach:**`; Appendix M02 counts (23; same design 3); audit decisions.
- **Evidence:**
  - Missing same-design prior: ReVISE (arxiv-2212.11377, 2022-12, prior, in the wiki). Its P-AVSR is trained "with a cross-entropy loss" on the "one-hot discrete unit label of the t-th frame" (HuBERT units) from video. That is a 4th same-design prior.
  - Missing continuous-latent priors:
    - Lip2Vec (arxiv-2308.06112 / cvf23-djilali_lip2vec, 2023-08), a recognizer that regresses audio latents from video;
    - LipSound (isca-qu19-lipsound, 2019), read for the LiRA review.
  - The boundary is applied inconsistently. Lip2Wav (arxiv-2005.08209) is excluded as "lip-to-speech with audio only as output", yet VCVTS, whose discrete units are likewise the synthesis target, plus RobustL2S and LipSound2 are included.
- **Fix:** State one boundary: video-to-speech systems are included when an audio-derived unit or feature sequence is a training target of the lip encoder. Then either include the mel-target video-to-speech systems or exclude them all. Add ReVISE (same design, 4), Lip2Vec and LipSound, and recount the 23 and the 8 / 6 split.

### 6. Medium: RobustL2S is not the target's design
- **Location:** Appendix M02 "Same design as the target … 3"; extra.json `same_design_as_target.pids`.
- **Evidence:** In RobustL2S (arxiv-2307.01233, Sec. 3), the unit variant fs2s-units takes "cluster IDs from the video encoder" (a frozen AV-HuBERT) as input and maps them to HuBERT units with a seq2seq model. The other variants use L1 on features. No lip-video network is trained with frame-level cross-entropy on audio units. The paper was also not read in full for this review.
- **Fix:** Drop it from the same-design set, or label it "on frozen AV-HuBERT units". ReVISE (finding 5) replaces it, so the count stays 3, or becomes 4 with VCVTS, Choi et al., ReVISE and the α = 1 AV-HuBERT ablation counted separately.

### 7. Medium: the LRS2 comparison with CM-Aux crosses protocols without stating them
- **Location:** M02 body, "On LRS2 the loss moves WER from 43.2% to 30.7% (Table 4), from a baseline 8.2 points worse than CM-Aux … 35.0% [4] (inference)".
- **Evidence:**
  - The CM-Aux 35.0 ± 0.5 row is a ten-run mean trained on LRW+LRS2 (380 h), using CM-Aux's decoding.
  - Table 4 gives no data, LM or decoding (notes u2, which the review itself asks about).
  - The choice of the "no time masking" row is not justified. The row with time masking but no auxiliary tasks is 33.2.
  - No relative change is given. Sync takes 43.2 → 30.7 (28.9% relative); CM-Aux's audio task takes 31.4 → 29.5 (6.1% relative).
- **Fix:** Cut the 8.2-point sentence, which also frees about 200 characters. Or write "43.2% → 30.7% (29% relative; data and LM not stated, Table 4), against 31.4% → 29.5% (6% relative) for CM-Aux's audio task on LRW+LRS2 [4] (inference)".

### 8. Medium: "The gain repeats over three runs" is not supported
- **Location:** M02 body, verdict sentence.
- **Evidence:** The three seeds (Sec. 3) give the absolute scores. The review itself states that Table 1 has no same-Transformer run without audio-derived targets (notes u4), and Table 4 gives no run count (u2). So no gain is shown with repetition.
- **Fix:** "Scores are three-seed means, but no gain over a no-audio baseline is measured with repetition (Table 1; Table 4)", or drop the clause.

### 9. Medium: the code date is wrong for the WhisperX labeller and the sentence-level model
- **Location:** M12 body, "made with WhisperX in the code released in 2024-07"; claims.md row 18 (mapped to k7).
- **Evidence:** In the git history of the clone, the 2024-07-07 commits hold only LRW and landmark code. "import whisperx" first appears in commit 02e5e37 (2024-08-08). LRS/video/preprocess/transcribe_whisper.py in its current form and LRS/video/config/lrs3.yaml (adim 768) date from 2024-10-03.
- **Fix:** "made with WhisperX in code released in 2024-08". If the 768-d size argument stays, add: "the sentence-level configuration was released in 2024-10".

### 10. Medium: the Verdict overstates the sentence-level failure
- **Location:** Verdict, last sentence; verdict.json `position`; row `expert_take_long`.
- **Evidence:** Even with the omitted Auto-AVSR 1,902 h row (23.5%, LM), SyncVSR at 21.5% (LM) still leads by 2.0 points. The claim "outperforms available methods given a similar amount of video data" (Sec. 4) holds against every prior row. What fails is the size of the margin (5.1 points at 438 h shrinks to 2.0 at about 1,900 h, as the M12 section itself computes) and parity with [concurrent] USR at fewer hours. The ninefold figure is the part with no stated comparison.
- **Fix:** "At about 1,900 h the sentence-level lead shrinks to 2.0 points against the same-size Auto-AVSR row that Table 3 omits [5], and the ninefold figure has no stated comparison."

### 11. Medium: the target's own LRW figure is used as the state of the art, with an unsupported "best"
- **Location:** M02 `**State of the art:**` ("SyncVSR's 93.2% … is the best like-for-like LRW figure"); table cell M02 `[1] LRW 93.2%`.
- **Evidence:** Using the target as its own state of the art is a known prep defect. "Best" has no Appendix count or citation in the sentence. The M02 topic audit records Ma et al. 2022 (arxiv-2209.01383) at 93.5% and 94.1% (word boundaries plus extra pre-training data) as the topic state of the art, which the review does not mention.
- **Fix:** Either add an Appendix line, "LRW without word boundaries from LRW video only: no ledger result above 93.2% (N candidates, tier)", and refer to it, or write "93.2% without word boundaries from 157 h; with word boundaries 95.0% against 93.5% for Ma et al. 2022 with extra pre-training data [n]".

### 12. Low: the M12 heading does not match the audited design
- **Location:** `### M12 Evaluation: comparisons at matched data and model size`.
- **Evidence:** The usual-approach count and the verdict concern run spread. The matched-comparator point is a separate critique with no count.
- **Fix:** Rename the heading to "M12 Evaluation: run spread and matched comparators".

### 13. Low: the VoxCeleb2 hours are inconsistent in the paper and the review does not raise it
- **Location:** M12 body ("1,323 h of VoxCeleb2", Sec. 3); Questions.
- **Evidence:** Auto-AVSR, whose "scheme" the target follows, gives VoxCeleb2 English as 1,307 h. Its 1,323 h figure is AVSpeech (Auto-AVSR Sec. 2.1 and 3.1). Also, 223 + 438 + 1,323 = 1,984 h, not the 1,992 h of Table 3.
- **Fix:** Add one question: "Which corpora and hours make up the 1,992 h row, given that Auto-AVSR lists VoxCeleb2 at 1,307 h?"

### 14. Low: one question is answered by the code, and the open item can be settled
- **Location:** Questions ("Which vq-wav2vec checkpoint and codebook produced the targets, trained on which audio?"); extra.json `verification_status.open_items[1]`.
- **Evidence:** The code gives the codebook (2 groups × 320) and the checkpoint name vq-wav2vec_kmeans.pt (notes k1, k5). The training audio of the public k-means checkpoint is given by the vq-wav2vec release [49] (LibriSpeech; confirm in its paper or the fairseq release).
- **Fix:** Ask "Is the public vq-wav2vec k-means checkpoint the source of the targets, and does it explain the gap to ASR character labels?" Resolve or remove the open item.

### 15. Low: the M13 cell says "Not reported" although the paper reports training cost
- **Location:** 13-components table, M13.
- **Evidence:** Sec. 3 gives 4×A100 GPUs, batch sizes 384 / 64, and 200 / 100 epochs. The Abstract claims the method works "at the cost of a forward pass".
- **Fix:** Cell: "Training on 4×A100; inference cost not quantified". Verdict not_reported can stay for inference cost.

### 16. Low: the USR parity hides a data-efficiency point
- **Location:** M12 `**State of the art:**` ("equal to SyncVSR at 1,992 h").
- **Evidence:** USR reaches 21.5% from 1,759 h with no external-ASR transcriptions. SyncVSR needs 1,992 h, including WhisperX labels.
- **Fix:** "…equal to SyncVSR with 233 fewer hours and no external-ASR labels [8]". This replaces the separate USR quote sentence, which can then be cut.

### 17. Low: process notes in verification_status
- **Location:** extra.json `verification_status.quotes` and `open_items[0]` ("Fig. 1 and Fig. 3 values are read only from captions and prose").
- **Evidence:** The caller's rules exclude process notes from every field.
- **Fix:** Restate as paper facts ("Fig. 1 and Fig. 3 give no numeric values in the text"), or drop.

### 18. Low: the Appendix does not report the same-group search or reuse the closer published topic table
- **Location:** Appendix.
- **Evidence:** The rules require a search for the authors' own earlier designs (Ahn, Park, Park, Choi J., Kim K.-E.), with the result stated. The published table components/M02/auxiliary-representation-prediction (used by the CM-Aux review) matches the target's joint auxiliary design more closely than audio-knowledge-transfer-to-video, and it is not reused or cited.
- **Fix:** Add one line, "Same-group priors: none (authors' earlier lip-reading designs searched)", once the search is done. Optionally tally the target against the auxiliary-representation-prediction table, append-only.

## Length budget

Findings 7 (cut the 8.2-point sentence) and 16 (cut the USR quote sentence) free about 350 characters. Findings 1, 3 and 4 add about 300. Shortening the RAVEn size sentence in M12 keeps the body under 7,000 characters.

## Counts

High 4, Medium 7, Low 7 (18 findings).
