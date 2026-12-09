# Evaluator: a language model separate from the writer

Review: speech-recognition-models-are-strong-lip-readers (Prajwal, Afouras, Zisserman, Interspeech 2024). Date: 2026-12-09.
Sources checked: the target text, the comparators' texts in the reference set (Lip2Vec, LiteVSR, RAVEn, USR 2.0, UASR-LLM, Ma et al., Lohrenz et al., u-HuBERT), and the further papers OpenSR (arXiv 2306.06410), VALLR (arXiv 2503.21408) and DLLM-VSR (arXiv 2605.28456). Also the ISCA archive page, the DOI records and an arXiv author search.

Findings: 2 high, 5 medium, 11 low.

## Confirmed (no action)

- DOI 10.21437/Interspeech.2024-2290 is correct: it is on the ISCA archive page and on the paper's first page, pp. 2425-2429. (The wiki manifest of isca-prajwal24_interspeech carries the wrong DOI, -33, which belongs to a singing-voice paper. The review does not use it.)
- First public 2024-09 holds. The arXiv author listing for Afouras has no version of this paper up to 2026-12, so there was no earlier preprint. The prior cutoff (before 2024-03) is therefore right.
- RAVEn (arXiv 2212.06246) numbers are confirmed. Table 1, Large, LRS3+Vox2-en (1,759 h unlabelled), 30 h labelled: 32.5 without self-training, 24.8 with self-training and no LM, 23.8 with self-training and an LM. Table 2, 433 h: 27.8, 24.4 without LM and 23.1 with LM.
- Lip2Vec 31.2% (30 h) and 26.0% (433 h) are confirmed. Its prior network uses video-audio pairs with no video-text fine-tuning.
- USR 2.0 Large (Table 2): 23.7% at 30 h and 21.5% at 433 h, with 1,759 h unlabelled.
- UASR-LLM-L: 25.3% at 30 h (Table I) and 21.4% at 433 h (Table II), with 1,759 h unlabelled.
- Ma et al. report 32.1 ± 0.3 over ten runs (Table 2; Sec. 1.3).
- Lohrenz et al. App. A.5 uses five random seeds.
- u-HuBERT Table 15 gives V-WER 29.57 ± 0.29 over five runs at 433 h.
- The arithmetic is right: 0.7, 0.1, 0.2, 2.9, 1.8 and 7% relative.
- The M06 prior designs are dated correctly: LipSound2 2112, Lip2Vec 2308, Kim et al. 2308, LiteVSR 2312, VSP-LLM 2402. All are before 2024-03.
- The DOIs of refs 2, 3, 5, 7, 10 and 11 match the Crossref records, including titles and pages.
- Body length is 6,975 characters by my count, against a 7,000 limit. The fixes below are written to be net-neutral or shorter.

## Findings

### 1. HIGH: "New is the route" is contradicted by a prior design, and the 4 prior designs do not all train against audio-derived targets
- **Location:** Verdict, sentence 2 ("New is the route, text cross-entropy through a frozen encoder-decoder ASR, whereas the 4 prior reuse designs in the Appendix train against audio-derived targets"). The same claim appears in the M06 paragraph ("The departures are the training signal (text loss, not audio latents)..."), in verdict.json `position`, in row/json `expert_take_long`, and in the Appendix M06 count of "4 designs".
- **Evidence:**
  - (a) OpenSR (Cheng et al., ACL 2023, arXiv 2306.06410, first public 2023-06, in the wiki and in the M06 candidate list, but not classified) trains a Transformer encoder-decoder recognizer on labelled audio. It then decodes video with it zero-shot. In the few-shot setting it freezes "the parameters of the encoder and the decoder" and tunes only cluster-prompt embeddings from labelled visual utterances (Sec. 3, Eq. 6; Fig. 2 caption: "parameters other than those in the transformer decoder are frozen"). That is a text loss through a frozen, audio-trained encoder-decoder recognizer that decodes video features, published 15 months before the target. The target does not cite it.
  - (b) LiteVSR fine-tunes "the visual base and audio head end to end" with CTC on text (notes c8 condition; LiteVSR Sec. 3, "For the fine-tuning phase using labeled data we additionally use the CTC loss"). Its training is therefore not audio-target-only.
  - (c) LipSound2 fine-tunes its pretrained Jasper recognizer on generated speech with transcripts (LipSound2 Sec. 4).
  - (d) LipSound2 and Kim et al. were not read (they are not in read_fulltext), yet the sentence characterises the training targets of all 4 designs.
- **Fix:** Add OpenSR to the M06 prior designs (5 designs) and cite it. Also consider u-HuBERT zero-shot transfer (finding 13).
  - Replace Verdict sentence 2 with: "What remains new is narrower: a frozen, off-the-shelf web-scale ASR (Whisper) as decoder; OpenSR already tuned visual inputs against a frozen audio-trained encoder-decoder with text loss [n]." Keep it at about the same length.
  - In M06, replace "The departures are the training signal (text loss, not audio latents) and the decoder type (attention encoder-decoder, not CTC)" with "Against Lip2Vec the departures are the text loss and the encoder-decoder; OpenSR [n] already combined both with a frozen recognizer".
  - Update verdict.json `position` and `expert_take_long` to match.

### 2. HIGH: "fails like-for-like" overstates the RAVEn comparison
- **Location:** Verdict, sentence 3 ("The low-data headline fails like-for-like"). Also verdict.short ("at equal hours") and the M12 paragraph ("which pseudo-labels with its own model trained on the same 30 labelled hours").
- **Evidence:** RAVEn's self-training "first fine-tune[s] our pre-trained audio encoder on the labelled data, and then use[s] the model for pseudo-labelling the unlabelled data". The video model is then fine-tuned "using both the labels and pseudo-labels" (RAVEn Sec. 3.2). The 24.8% row therefore trains on pseudo-transcripts for all 1,759 unlabelled hours, from an audio ASR, in a second training round. The target instead imports Whisper, which was trained on "680k hours of weakly-labelled audio speech data" (Sec. 1). Both use extra supervision of different kinds, so neither row is like-for-like. The finding that survives is that the target's claim of a gain "over previous lip-reading methods" (Abstract) fails: an earlier method reports a lower WER at the same labelled and unlabelled hours and without an LM, even though only the target draws on 680k h of weak labels. M12 calls RAVEn's pseudo-labeller "its own model", which hides that it is an audio ASR.
- **Fix:** Verdict: "The low-data headline fails against earlier work at the same hours: RAVEn with self-training (audio-model pseudo-labels on the 1,759 unlabelled hours, no LM) reached 24.8% [4], below the paper's 25.5% despite Whisper's 680k weakly labelled hours; the 5.7-point gain is measured against Lip2Vec, which trains without transcripts." M12: "its own model" → "its own audio model". The added characters can be paid for with the cut in finding 14.

### 3. MEDIUM: The M06 state-of-the-art line does not declare its setting, and a lower LLM-decoded result is not addressed
- **Location:** M06 `**State of the art:**`; slots.json M06 `sota`; extra.json M06 state_of_the_art_this_review.
- **Evidence:** VALLR (Thomas et al., ICCV 2025, arXiv 2503.21408, in the wiki and in the M06/M03 candidate lists) reports 18.7% LRS3 WER with 30 labelled hours and no self-supervised pre-training. It uses a LoRA-tuned Llama 3.2-3B that reconstructs sentences from phonemes (Table 2; Sec. 5; Table 5). That is below UASR-LLM's 25.3% and USR 2.0's 23.7% at 30 h. By the Appendix window, VALLR (2025-03) is [concurrent]. UASR-LLM is the best only within a narrower setting: decoders that reuse a frozen pretrained speech model, with 1,759 h unlabelled. The review never states that setting, and the "best in the declared setting" rule needs it stated.
- **Fix:** M06 SOTA: "Among designs reusing a frozen speech model, UASR-LLM [8] [later] ... 25.3% ... 21.4% ...; an LLM sentence reconstructor without unlabelled pre-training reports 18.7% at 30 h (VALLR [n], [concurrent])." Alternatively, keep UASR-LLM and add the setting clause and VALLR to the Appendix M06 entry as excluded (no reuse of a pretrained speech recognizer).

### 4. MEDIUM: The 433-hour "now" value contradicts the review's own M06 line
- **Location:** M12 `**State of the art:**` ("at 433 hours, 24.4% and 21.5% [[6]]").
- **Evidence:** M06 gives UASR-LLM 21.4% at 433 labelled and 1,759 unlabelled hours, which is lower than USR 2.0's 21.5% under the same hours. The M12 line is scoped "without an external language model". If a 7B LLM decoder counts as a language model, that should be said. If not, the best value now is 21.4%. In addition, the 24.4% in that sentence is RAVEn's but is cited only to [6].
- **Fix:** "at 433 hours, 24.4% [4] and 21.5% [6] (21.4% with an LLM decoder [8])". Or add "LLM decoders excluded" once to the scope clause.

### 5. MEDIUM: The M12 "behind" verdict does not show how the 3-paper rule is met, and sits beside a usual approach the target matches
- **Location:** M12 verdict sentence; slots.json M12; Verdict, last sentence; verdict.json `position`.
- **Evidence:** The usual approach is "no training-run spread" in 86 of 88 prior LRS3 studies, so the target matches typical practice. The state of the art cited for M12, USR 2.0, also gives headline values without spread (M12 audit `state_of_the_art.metric`). The ≥3-prior rule is met only by adding u-HuBERT, which the Appendix says "is not in this population". Two of the three (Lohrenz, u-HuBERT) report spread only in appendices. The text names three works but never states the rule or why u-HuBERT is comparable. This is the "behind beside typical of the field" pattern in the frequent-error list. The yardstick is legitimate only if stated. Run spread matters here because the paper claims a 0.1-point lead at 433 h.
- **Fix:** Replace the M12 verdict sentence with: "Verdict: behind against the best comparable work, not field practice (86 of 88 omit spread): three earlier LRS3 lip-reading works report training-run spread, Ma et al. (ten runs, 32.1 ± 0.3%, read) [5], Lohrenz et al. (five seeds) [9] and u-HuBERT (five runs, 29.57 ± 0.29%) [10]; Table 1 gives none beside a 0.1-point lead." Otherwise, downgrade to standard and keep the spread point under "Where the claims outrun the evidence".

### 6. MEDIUM: "86 of 88" has an undisclosed blind spot for appendices
- **Location:** M12 usual approach; Appendix M12 entry; slots.json M12 `matched` = 86.
- **Evidence:** The keyword text drops everything after the last "References" heading once that heading lies past 40% of the text (slot_candidates.fulltext). Appendices that follow the references are therefore never searched. Both of the extra spreads the review names, Lohrenz App. A.5 and u-HuBERT App. B.4, are in such appendices: Lohrenz is in the 88 but not among the 8 run-spread matches. The Appendix says only "with the reference list removed". So 86 is a main-text count with a known miss, and no recall sample of the 80 non-matching studies is recorded.
- **Fix:** Appendix: "keyword matches in the main text (reference list and later appendices removed)". Usual approach: "86 of 88 ... (main text)".

### 7. MEDIUM: The M03 usual-approach line overstates how many priors keep the model frozen
- **Location:** M03 `**Usual approach:**` ("Lip2Vec, LiteVSR and VSP-LLM [[7]] train interfaces to frozen models").
- **Evidence:** Only Lip2Vec trains just an interface (c2). LiteVSR freezes the audio base only during pre-training, then fine-tunes end to end with CTC (c8). VSP-LLM tunes the LLM itself with QLoRA (c10), and its FT variant also unfreezes the visual encoder (c13). The audit itself says "LiteVSR (pre-training stage)".
- **Fix:** "Lip2Vec trains only an interface to frozen models; LiteVSR does so in pre-training only, and VSP-LLM [7] QLoRA-tunes its LLM."

### 8. LOW: Same-group priors are incomplete
- **Location:** Appendix M06 ("Same-group prior: ASR-teacher distillation (2020)").
- **Evidence:** The target cites two more of the group's earlier sentence-level lip-reading designs: Deep AVSR ([9], TPAMI 2019, arXiv 2018-09; TM-seq2seq and TM-CTC decoders) and VTP ([36], CVPR 2022, arXiv 2021-10; attention encoder-decoder trained with the recognizer). The rules require counting distinct earlier designs of the same group.
- **Fix:** "Same-group priors: Deep AVSR (2018, target ref. 9), ASR-teacher distillation (2020, ref. 24) [11], VTP (2021, ref. 36); all train the decoder with the recognizer."

### 9. LOW: Prior designs are named in the Appendix without references
- **Location:** Appendix M06 ("4 designs (LipSound2, Lip2Vec, Kim et al., LiteVSR)").
- **Evidence:** LipSound2 (arXiv 2112.04748) and Kim et al. (arXiv 2308.09311) have no [n] and no locator, even though they carry the "4 designs" count and the Verdict's claim about training targets (finding 1).
- **Fix:** Cite both with their arXiv ids, or name them only by arXiv id in the Appendix.

### 10. LOW: The deferred ablations and code are softer than the facts
- **Location:** M06 ("the ablations are deferred to 'the arXiv version' (Sec. 5.3), which the paper does not identify"); Questions, last item.
- **Evidence:** As of 2026-12, no arXiv version of this paper exists (the author listing shows none, and the review's own Appendix says "no earlier preprint"). Sec. 1 promises a "code release" on the project page, and that page lists "[Code] (TBD)".
- **Fix:** M06: "... deferred to 'the arXiv version' (Sec. 5.3), which has not appeared (Appendix)". Questions: "Where are the ablations of Sec. 5.3 and the code promised in Sec. 1 published?"

### 11. LOW: Another system's spread is used as a noise yardstick without an inference label
- **Location:** Verdict ("below the 0.3-point ten-run standard deviation of Ma et al. [[5]]").
- **Evidence:** 0.3 is the spread of a different system, trained on 1,459 h (Ma et al. Table 2). Using it as the noise level of the target's 0.1-point lead is the reviewer's inference, but the "(inference)" label covers only the 0.1-point difference.
- **Fix:** "... RAVEn's 24.4%, within the 0.3-point ten-run spread of another LRS3 lip reader [5] (inference), with no spread reported."

### 12. LOW: VSP-LLM omission complaint has weak force and costs characters
- **Location:** M12 ("VSP-LLM (prior; 29.8% at 30 hours) is also absent [[7]].").
- **Evidence:** VSP-LLM first appeared on 2024-02-23, days before the cutoff. Both of its results are worse than the target's: 29.8% at 30 h against 25.5%, and 25.4% at 433 h against 24.3% (c11, c12). Its absence does not flatter Table 1, unlike RAVEn's.
- **Fix:** Delete the sentence (about 55 characters saved, which pays for findings 2 and 5). VSP-LLM stays cited in M06 and M03.

### 13. LOW: u-HuBERT's zero-shot transfer is a related prior design that is left unclassified
- **Location:** Appendix M06 classification.
- **Evidence:** u-HuBERT (read, [10]; cited by the target as [21]) fine-tunes on audio-text only and then decodes video zero-shot ("zero-shot modality transfer", Sec. 1 and Table 2 of u-HuBERT). An audio-trained recognizer decodes video features, but its encoder was pre-trained jointly on video.
- **Fix:** Add it to the M06 Appendix as included or excluded, with a reason (for example, "excluded: shared audio-visual pre-training, not a standalone ASR").

### 14. LOW: Quote and wording precision
- **Location:** "Where the claims outrun the evidence", bullets 2 and 4.
- **Evidence:** The source reads "achieving state-of-the-art results on the standard lip-reading benchmarks" (Sec. 1, lower case), but the review quotes it capitalised. The source describes Whisper's data as "680k hours of weakly-labelled audio speech data" (Sec. 1), while the review says "web audio", which is not the paper's wording.
- **Fix:** Use lower case inside the quote: 'The claim of "state-of-the-art results on the standard lip-reading benchmarks" (Sec. 1) ...'. Replace "web audio" with "weakly labelled audio".

### 15. LOW: The language-ID concession misstates the authors' argument
- **Location:** "Where the claims outrun the evidence", bullet 3.
- **Evidence:** The authors present the shorter test clips as making their task harder: "which makes it harder due to shorter segments" (Sec. 6). The unmatched split is their own stated caveat ("the authors did not release the train-test splits to directly compare", Sec. 6). The reviewer's added points are that "significant improvement" (Sec. 1) is untested and that the class sets and split sizes are not matched.
- **Fix:** "Sec. 6 states the earlier splits were not released and argues its shorter clips make the test harder; 78.7% against 67.2% therefore compares different splits, and the 'significant improvement' (Sec. 1) is untested."

### 16. LOW: Banned wording in the Appendix and the claim table
- **Location:** Appendix: "(published table, appended)" ×3 and "seed set of the published table" ×3; claims.md lines 38, 42 and 48.
- **Evidence:** "published table" is on the banned list in rules.txt.
- **Fix:** Use "(topic table, appended)" and "seed set of the topic table".

### 17. LOW: Process notes in verification_status
- **Location:** extra.json and <slug>.json `verification_status`.
- **Evidence:** `"claim_table": "46 claims mapped to notes entries or audit tallies; none unsupported"` is a process count. `quotes` says "the project-page quote checked against the page", but no project-page quote appears in the review.
- **Fix:** Drop the claim_table line, or reword it to "claims traced to sources". Delete the project-page clause. Add the open items from findings 1 and 3 to `open` until they are resolved.

### 18. LOW: M01 and M04 treat the same voiced corpora differently
- **Location:** 13-components table, M01 ("Voiced corpora", not applicable) and M04 ("Voiced speech", standard).
- **Evidence:** Both rows describe the same LRS3 and VoxCeleb2 voiced recordings, but one is not applicable and the other standard. The note "No participant action at training time" is also inaccurate, since speakers talk aloud in the recordings.
- **Fix:** Set M01 to standard with the note "Voiced TED/YouTube speech, as in the field". Otherwise, give one reason that applies to both rows.

## Character budget for the fixes
- Net additions: finding 1 about +40, finding 2 about +60, finding 3 about +80, finding 4 about +30, finding 5 about +60, finding 7 about +25.
- Cuts: finding 12 −55. Also shorten the M06 Lip2Vec and LiteVSR sentence by dropping "the authors credit both:" and keeping the quote with "(Sec. 2.1)" (about −25). Drop "Known-item recall 1.0 (seed set of the published table)" from the body-adjacent Appendix lines; this does not count toward the body limit, but it removes finding 16.
- If the 7,000 limit still binds, findings 3 and 4 can each go into one clause of the existing SOTA lines, rather than new sentences.
