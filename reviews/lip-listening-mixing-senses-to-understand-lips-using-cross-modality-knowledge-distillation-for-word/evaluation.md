Evaluator: a language model separate from the writer

# Evaluation: Lip-Listening (arXiv 2207.05692)

Scope checked: the review .md, verdict.json, slots.json, the review JSON, the M02 audit, claims.md and linkedin.txt, against the target source text (arXiv 2207.05692v1, first public 2022-06-05 per arXiv API) and the comparator source texts for arXiv 2108.03543, Feng et al. (2011.07557), SyncVSR (2406.12233), Ma et al. 2022 (2209.01383), Ren et al. CVPR 2021, MABM, Stafylakis et al. 2018 (1811.01194) and Chung et al. 2019 "Perfect match" (1809.08001). Gates: check_review.py gives 0 FAIL, 1 WARN (read budget), body 6,829 characters. No banned or pipeline words before the Appendix and none in the JSON. Every DOI and arXiv id I checked matches its title (MABM, LiRA, Ma 2021, Ma 2022, Zhao/Hearing Lips, Afouras, Feng, SyncVSR arXiv). Venues and years are correct. linkedin.txt ends with the required link https://nao-ki-mura.com/r/linkedin/reviews/lip-listening-mixing-senses-to-understand-lips-using-cross-modality-knowledge-distillation-for-word.

Results on the specific points I was asked to check:
- "Level with the best" (88.64% against Feng et al.'s 88.4%): the anchor is right. Feng et al. is the best earlier single model on LRW with a word boundary and LRW training data only. Stafylakis et al. 2018 (11.92% MCR, so 88.08%) is lower. Ma et al. 2022 list it at 88.8%, but that is a mis-citation. The verdict "level" can be defended, but the reason the review gives for it is wrong (finding 3).
- SyncVSR 95.0 ± 0.0% (LRW with word boundary, 157 h video, three seeds) is the highest later result I can find for this condition. But it does not use "LRW data only": its targets come from vq-wav2vec, a quantizer pretrained on LibriSpeech (finding 4).
- arXiv 2108.03543: the 88.64% and the distillation are the same. That preprint also credits the KD to "Mabrouk et al. ... Under Review", i.e. to this paper. So it is an earlier disclosure of the target's own work, not an independent earlier design (finding 1).
- M02 "standard" and the rebuttal of "first word-based": the conclusion is correct. Ren et al. (CVPR, June 2021), LiRA (June 2021) and MABM (ICCV, October 2021) all come more than six months before 2022-06-05. Two details are wrong, though: what the review says about Ren's condition and where LiRA used audio (findings 2, 5). There is also an earlier counterexample the review missed (finding 6).
- M06 "standard": acceptable. The comparison only varies the Gaussian width, and the gain from the frame-level term is itself smaller than the review's own noise yardstick. The way the usual approach is framed needs correcting (finding 7).

## Findings

1. **major.** The group preprint is counted as a separate earlier design and used as a reason for "standard".
   - Text at fault: "Of 7 earlier studies ... 4 distil an audio or audio-visual teacher [[8]], [[9]], [[5]], [[4]]"; "Verdict: standard. Ren et al. had applied the design to LRW, the group's own preprint reports Baseline + KD at 88.64% (Table 2 there) [[4]]"; and in the Appendix "distillation from an audio or audio-visual teacher 4 [[8]], [[9]], [[5]], [[4]]" with "Usual design: distillation, 4 of 7" and "Prior studies reporting LRW word accuracy: 4 of 7".
   - Evidence: arXiv 2108.03543 Sec. 4 says its KD row tests "the suggested knowledge distillation proposed in (Mabrouk et al., )". Its reference list cites "Mabrouk, H., Abugabal, O., Eraqi, H. M., and Sakr, N. Lip-listening ... Under Review." It reports the same Baseline 87.82% and Baseline + KD 88.64% as the target's Table 3. So this is the target's own result, disclosed ten months earlier. It is not a separate earlier design. The rules count same-group priors only as "distinct earlier designs". An earlier disclosure of the target's own method cannot show that the method was the field's usual approach.
   - Fix:
     - Drop [4] from the design count. The usual approach then reads "distillation 3 of 6 (Zhao, Afouras, Ren), memory 2, feature prediction 1". LRW-reporting earlier studies become 3 of 6.
     - Remove the preprint from the M02 verdict reason. Ren et al. alone supports "standard".
     - Keep the Verdict sentence about the earlier disclosure, but add that the preprint attributes the distillation to this paper ("credited there to this paper, then under review").
     - Rerun the audit tally.

2. **minor.** Ren et al.'s condition is misstated, and their LRW-only result is left out.
   - Text at fault: "Ren et al. 14.3% word error with LRS2 and LRS3 pre-training [[5]]" in a sentence saying these studies "differ in condition".
   - Evidence: Ren et al. Table 6 trains on LRW only ("here we only use LRW as training data, which is the same training setting as in [18]") with an MS-TCN backend and reports 11.8% WER, i.e. 88.2% accuracy, with distillation from the audio-visual master. That is the same data condition as the target, minus the word boundary.
   - Fix: write "Ren et al. 88.2% (11.8% WER, Table 6) with LRW-only training". Add it to the Appendix "Standing" line under "without boundaries". This also makes the "first word-based" rebuttal stronger.

3. **minor.** The reason given for "level with the best" misreports the authors' account.
   - Text at fault: "The authors attribute their 0.58-point shortfall on that baseline to batch size, learning rate, GPU count and an unspecified seed (Sec. 5.3), so by their own account two runs of one recipe differ by more than the claimed lead."
   - Evidence: Sec. 5.3 blames "changes in the hyper-parameters, namely the batch-size, learning-rate and number of GPUs" (they used 2 GPUs × batch 8) as well as the seed. So the 0.58 points separates two different recipes, not two runs of one recipe. The seed spread known on this benchmark is smaller than the 0.24-point lead: SyncVSR reports ±0.0 and ±0.1 over three seeds on LRW. That matters because rule (b) in SKILL.md asks for a win larger than the benchmark's run spread. "Level" is still defensible: the 88.64% is one run of a recipe that reproduced the best earlier model 0.58 points low. The text has to say that, though.
   - Fix: "The authors' re-run of Feng et al. under a smaller batch, different learning rate and GPU count fell 0.58 points short of the published figure (Sec. 5.3). A one-run lead of 0.24 points over that published figure is therefore within the variation the authors themselves report for this model. The matched gain over their own re-run is 0.82 points." Apply the same wording to verdict.json `standing.basis` and to linkedin.txt ("less than the 0.58 points by which the authors' own re-run ... fell short" is fine there, but should not suggest seed noise).

4. **minor.** The SyncVSR condition is stated too broadly.
   - Text at fault: Verdict, "6.4 points below SyncVSR's 95.0% under the same condition today", with the condition given as "(one model, word-boundary input, LRW data only)". Also verdict.json `standing.task` "LRW training video only" (this one is correct). The M02 State of the art line says "LRW video only" (also correct).
   - Evidence: SyncVSR Table 1 lists 157 video hours (LRW only). Its frame-level targets, however, are tokens from vq-wav2vec (Sec. 2 and ref. [49]), a quantizer pretrained on LibriSpeech audio. The target's teacher is trained on LRW audio only.
   - Fix: in the Verdict, write "LRW video only" instead of "LRW data only" for the shared condition, and add "with audio tokens from a quantizer pretrained on external speech". SyncVSR stays the right "today" reference: it is the highest single-model result with a word boundary on LRW video. The closest result with no external data is Ma et al. 2022 at 92.8% (finding 5).

5. **minor.** The concurrent Ma et al. figure is not their best single model, and LiRA's use of audio is misplaced.
   - Text at fault: "Ma et al. [concurrent] reached 92.1% with word boundaries and no audio [[10]]" (also in verdict.json `standing.basis` and the Appendix). Separately: "LiRA [[6]] and MABM [[7]] had used audio only in training on LRW" (Verdict), and in linkedin.txt "LiRA and MABM had used audio in training on LRW".
   - Evidence: Ma et al. 2022 Table 2 (Scratch, i.e. LRW only, with word boundary) gives Teacher 92.1 and Student 2 92.8. 92.8% is the best single model, and the self-distillation is video-to-video. LiRA's audio is used in self-supervised pretraining on LRS3, followed by fine-tuning on LRW. Audio was used in training a word-level LRW model, but not LRW audio.
   - Fix: use "92.8% (single self-distilled model; 92.1% without self-distillation)". Rewrite the LiRA clause as "LiRA had pretrained on LRS3 audio before fine-tuning on LRW, and MABM had used LRW audio in training".

6. **minor.** An earlier counterexample to "first word-based model using audio" is missing.
   - Text at fault: Appendix, "7 prior studies ..." (no audio-visual self-supervised precedent on LRW), and the "first word-based" rebuttal.
   - Evidence: Chung et al., "Perfect match: Improved cross-modal embeddings for audio-visual synchronisation" (arXiv 1809.08001, ICASSP 2019) trains a visual front-end with audio-visual synchronisation on paired audio. It then reports LRW 500-word accuracy of 71.6% with that front-end (Sec. 3.2, Table 2). The M02 audit has no entry for it.
   - Fix: record an include/exclude decision for it in the audit. If the inclusion rule ("use paired audio ... during training") is kept, include it as a prior with a contrastive/synchronisation design and cite it in the "Where the claims outrun the evidence" bullet. It predates even the August 2021 disclosure, so the rebuttal no longer depends on how the target is dated.

7. **minor.** The M06 usual approach rests on one study, and the noise threshold is used inconsistently.
   - Text at fault: the table row M06 "Learned audio-video alignment for frame-level distillation [[8]]" (tier "pattern match (unique studies)" with no count), and "so the frame-level term adds 0.39 points at one width and removes 0.11 at the other".
   - Evidence:
     - Learned alignment is one design from one study. Other earlier audio-to-video transfers align by a fixed frame-rate ratio: Afouras et al. 2020 use a transposed convolution with stride 0.5 to match rates, and LiRA predicts audio features at a fixed rate. The table cell is not a field default with a count.
     - The review treats 0.24 points as within noise. By that same yardstick, the 0.39-point gain from the frame-level term and the 0.11-point loss are both noise.
     - The verdict "standard" is right.
   - Fix:
     - Change the M06 usual cell to "Fixed frame-rate mapping or learned attention alignment (no count)". Set the tier so that it does not suggest a count.
     - Rewrite the sentence as "the frame-level term adds 0.39 points at one width and 0.11 points less than none at the other, both below the 0.58-point reproduction gap, so the Gaussian alignment has no demonstrated benefit".

8. **minor.** An internal inconsistency in the paper is not reported.
   - Text at fault: the "Where the claims outrun the evidence" section, which leaves it out.
   - Evidence: Sec. 5.3 states gains of "0.4% and 0.84%". Table 3 gives 88.25 − 87.82 = 0.43 and 88.64 − 87.82 = 0.82<!--calc-->. The group's preprint states 0.82%.
   - Fix: add one bullet saying the text and Table 3 disagree on the size of the full gain (0.84 against 0.82).

9. **minor.** There is a factual error in the audit note and an unverified count.
   - Text at fault: the audit `decisions_<slug>` entry for doi-10.1109-tmm.2021.3115626, "CroMM-VSR (IEEE TMM, same group), target ref. [7]". Also the Appendix "Prior studies reporting LRW word accuracy: 4 of 7", which excludes CroMM-VSR.
   - Evidence: the target's ref. [7] is Chung and Zisserman, "Lip reading in profile". The target does not cite CroMM-VSR. CroMM-VSR is an LRW / LRW-1000 word-level model, so it may belong in the LRW count. The review JSON's `verification_status.open` admits its dataset was not checked.
   - Fix: delete "target ref. [7]". Check CroMM-VSR's evaluation datasets and correct the LRW count, together with finding 1.

10. **minor.** There is a process-style note in the published JSON.
    - Text at fault: `verification_status.open[0]` "CroMM-VSR is counted as a prior audio-memory study without its dataset being used in the text".
    - Evidence: the writer lessons forbid process notes in JSON fields.
    - Fix: resolve the issue as in finding 9 and remove the entry.

Count: 10 findings (1 major, 9 minor).
