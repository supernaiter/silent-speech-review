Evaluator: a language model separate from the writer

# Evaluation: end-to-end-lip-reading-open-cloud-based-speech-architecture

Target: doi-10.3390-s22082938 (alias pmc-9029225-cloudlip), Sensors 22(8) 2938, online 12 April 2022. The source text is the version of record. This is not an arXiv paper, and neither wiki folder has a linkedin.txt. check_review.py gives 0 FAIL, 0 WARN and 6,892 body characters.

Checked and correct:
- All eight DOIs match their titles, venues and years, checked against Crossref. [4] was online 23 Dec 2021, [7] on 12 Oct 2022 and Isobe on 15 Jul 2021. The [concurrent] labels on [4] and [7] fall within ±6 months, and [2], [3], [5] and [6] are prior.
- Petridis gives +1.3 and +3.9 at 5 and 0 dB. Isobe gives 95.83 to 98.70 at 0 dB city-road noise (the authors call it "3%"), and their 10-class remark checks out. Wand reports a speaker-dependent GRID set of 51 words and a two-step classifier on concatenated logits from frozen networks.
- Table 1 gives 4,571,388 and 3,455,857 parameters, so the reduction is 1.12 M, not 11.2 M.
- Sec. 3 sums the word vectors and Sec. 4.2 concatenates them. Sec. 3.4 mentions an unnamed language model in the beam search.
- The 95.893% CAR, the "first study" sentence (Sec. 1) and the kiosk speakers kept out of data collection (Sec. 5.6) match the paper.
- The visual front end is the network of [4]: three 3D-CNN stages with dense and multilayer variants, which the target calls new in Sec. 1 and Sec. 3.

On the four points I was asked to check:
- (1) M06 `standard` agrees with "none of 131 use a cloud recogniser's output". By the lessons rule, a novel component shown once and never measured against an in-house alternative is standard. The review says this ("whose benefit is never measured"; "the integration is new, the fusion is not"). Only the "logit-level" wording is off (finding 2).
- (2) M12 `behind` meets the rule. Three earlier works each have an audio baseline on the same vocabulary, and all three were read at the relevant passage. Two problems remain: the 20-way framing and the missing denominator (findings 3 and 5).
- (3) Sibling review: see finding 6.
- (4) There is no linkedin.txt.

## Findings

1. **Major.** The Verdict says: "The abstract's "average" gain of 14.42% is the best single environment; the eight gains average 7.19 points<!--calc-->."
   - Evidence: 14.42 is the living-room gain. The largest gain is cafeteria at 15.23 (Sec. 5.6), and the review's own M12 section says "1.33 to 15.23". The average of 7.19 is not the review's arithmetic. Sec. 5.6 states it: "AV showed an average improvement in the recognition rate of 11.05% and 7.19%, respectively, compared to A."
   - Fix: "The abstract's gain of 14.42% is the living-room environment alone, the second largest of eight. The paper's own Sec. 5.6 gives the mean gain as 7.19% (alongside an unexplained 11.05%)." Remove the calc marker.

2. **Minor.** M06 is described as "it is the logit-level fusion of Wand and Schmidhuber [3] with the audio network swapped for a commercial service".
   - Evidence: the target concatenates a word2vec vector (sum or concatenation of five hypotheses) with BiGRU lip features, then applies a softmax and CTC (Sec. 1, Sec. 3, Sec. 4.2). That is not logit-level fusion. The review's own M06 text says "word embeddings instead of logits over the task classes". The verdict `standard` itself holds.
   - Fix: "it follows the two-step fusion of Wand and Schmidhuber [3], a trained classifier over the concatenated outputs of a frozen audio recogniser and a lip network, with the frozen recogniser replaced by a commercial service and its logits by word embeddings."

3. **Minor.** The review calls the fused system "a 20-way classifier" and says it "can only answer one of 20 words". The M08 cell says "One of 20 words".
   - Evidence: Sec. 1 says "After introducing a SoftMax layer at each time step ... trained using the connectionist temporal classification (CTC) loss". Sec. 3.4 adds CTC beam search mixed with a language model. Only the abstract says "classified after concatenation". A CTC character decoder trained on 20 words is biased toward them but not hard-limited to them. The confound stands, but the "only one of 20" mechanism is an inference.
   - Fix: "a network trained only on the 20 commands (CTC with beam search, Sec. 3.4), so its output is effectively restricted to them". Also word the open-vocabulary claim about the audio row as an inference: "Sec. 4.2 describes no phrase list or custom vocabulary for the service".

4. **Minor.** The review says: "Visual-only accuracy, 74.54%, is at or below the audio-only row in every environment<!--calc-->".
   - Evidence: in the cafeteria, audio-only is 74.53% and visual-only is 74.54% (Sec. 5.6), so visual-only is 0.01 point above. Also, the park audio figure is "the highest word accuracy rate ... obtained at an SNR of 35 dB", so the per-environment rows may be best-SNR values.
   - Fix: "is at most 0.01 point above the audio-only row in any environment (cafeteria) and below it in the other seven". Optionally ask which SNR the per-environment A and AV figures refer to.

5. **Minor.** The M12 section has "**Usual approach:** earlier word- and phrase-level audio-visual studies train the audio-only baseline on the same vocabulary" and "the closest [3] (yardstick: best comparable work)".
   - Evidence: the usual-approach sentence has no denominator. The rule is met (three works, best named), but the sentence generalises from three examples. "(yardstick: best comparable work)" reads as an internal tag.
   - Fix: state it as "in the three earlier word- or phrase-level audio-visual studies read, each with an audio-only row (Appendix)". Delete the "yardstick" parenthesis, or replace it with "the closest in vocabulary size and fusion design, [3]".

6. **Minor (cross-review consistency with the review of doi-10.3390-s22207738).** There are three conflicts:
   - Verdict: the sibling gives the identical evaluation confound (open-vocabulary cloud row against a keyword-trained AV network) M12 `not_reported` and raises it only under claims. This review gives `behind`.
   - Slot and population: the sibling places the frozen cloud recogniser in M03 ("none of 110 earlier"). This review places it in M06 ("0 of 131"). The sibling's target is six months later, yet its prior population is smaller.
   - Vocabulary: this review says [7] has "53 classes", which matches "trained on 53 classes" in [7]'s text. The sibling says 54 keywords.
   - Both reviews give `standard` for the cloud-recogniser design, which is consistent.
   - Fix: this review's M12 `behind` is the better-supported verdict, so the sibling should be aligned to it. Agree on one slot for the cloud-recogniser design (M06 here is defensible, because it is how the audio stream enters decoding) and on one prior population. Keep "53 classes".

7. **Minor.** The claims section misses two internal inconsistencies in the paper.
   - Sec. 6 says audio-only ranges "74.53% and 95.01% ... with a difference of 19.15%". But 95.01% is the AV car figure: audio-only car is 93.68%, which gives the 19.15. Sec. 5.6 separately lists a 20.48% spread.
   - The AV spread is printed as "5.251.93%".
   - Both bear on the spread claim that the review says M12 undoes.
   - Fix: add one bullet under "Where the claims outrun the evidence".

Count: 7 findings (1 major, 6 minor).
