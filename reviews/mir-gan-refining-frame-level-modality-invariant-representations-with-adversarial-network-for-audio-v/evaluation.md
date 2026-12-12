Evaluator: a language model separate from the writer

Evaluation of the MIR-GAN review (wiki pid arxiv-2306.10567). Target text checked: wiki source text of arXiv:2306.10567 (title, authors, Tables 1-6 and App. A.5 match the ACL 2023 paper). First public: arXiv v1, 18 Jun 2023, so the ±6-month window is 18 Dec 2022 to 18 Dec 2023.

Checked and correct: 5.6%/1.2% vs AV-HuBERT 5.8%/1.4% and u-HuBERT 1.2% (Table 1); AV-HuBERT Large no-pre-training row 3.5%/14.8% (Shi et al. Table 3, row d); 476M/469M; ablations 11.7 -> 13.3 (w/o discriminator), 12.8 (w/o generator, replaced by concatenation, Sec. 4.3), 12.0 (w/o MIM), and 1.4/5.8 w/o discriminator with pre-training (Table 3); "quite stable" (App. A.5); 34.2% vs 33.6% (Table 5); 2.1% vs 2.3% with 590 h + LM (Table 1); MoHAVE 4.2% and its re-measured AV-HuBERT at 5.7% (MoHAVE Table 3); VATLM 1.2% LRS3 and 2.3%/2.5% LRS2, present already in VATLM arXiv v1 (21 Nov 2022, so prior); the 21% cut <!--calc--> (14.8 -> 11.7 is 20.9%); all 11 DOIs resolve to the stated titles, venues and pages.

## Findings

1. **Major. M02 "ahead by design" rests on an absence that is false.**
   Text at fault: "since none of 127 earlier audio-visual recognizers trains one (Appendix)" (Verdict); "None of 127 earlier audio-visual recognizers trains an adversarial or contrastive term between the streams during recognition training" (M02 Usual approach); "In the whole collection no earlier speech decoder of any signal type trains a modality discriminator (Appendix)"; "Whole collection, all signal types: ... 0 prior speech decoders with the design" (Appendix); `short`: "its adversarial modality discriminator is new".
   Evidence: Zhou et al., "Talking Face Generation by Adversarially Disentangled Audio-Visual Representation", AAAI 2019, arXiv:1807.07860 (v1 July 2018, in the collection as arxiv-1807.07860). Sec. 3.1, "Domain Adversarial Training": "An extra two-class domain classifier is appended for distinguishing the source of the feature. The audio and face encoders are then trained to prevent the classifier from success." The same section adds a contrastive loss between the audio and face word embeddings. Table 3 evaluates word-level audio-visual speech recognition on LRW (visual, audio and combined accuracy), and adding the adversarial term raises combined accuracy from 90.8% (contrastive only) to 93.7%, and from 94.9% to 95.2% with the shared classifier. The M06 audit excludes this paper as "not an AVSR decoder of the filtered population", but its own collection entry records "AVSR ablation over LC/SC/LD_adv". The search for discriminator wording missed it because the paper says "domain classifier" and "domain adversarial". A second, citation-level counterexample from outside the collection: Sheng, Pietikäinen, Tian, Liu, "Cross-modal Self-Supervised Learning for Lip Reading: When Contrastive Learning Meets Adversarial Training" (ADC-SSL), ACM MM 2021, doi:10.1145/3474085.3475415. It trains lip-reading visual features adversarially to be indiscriminate with respect to identity and modality.
   Fix: add Zhou et al. 2019 as a prior and recount (it belongs in the shared population as a word-level AV recognizer; M02 would then be 126 of 127 or 127 of 128 without the design, and M06 gains one more shared-space design). Narrow the claim to what is still new: a per-frame modality discriminator acting on a separate shared stream inside a sentence-level sequence-to-sequence AVSR model. The earlier designs are utterance or word-embedding-level, a different granularity, and the authors stress this distinction themselves ("Different from existing similar methods on other multimodal tasks", Abstract). Either keep "ahead by design" with that narrower wording and Zhou et al. named as the nearest prior, or change to "standard" if the granularity is not judged decisive. Also correct "contrastive term ... only in self-supervised pre-training", since Zhou et al. use it in recognition training. Rewrite `short` and the Appendix absence line. Widen the search terms to domain classifier, domain adversarial and gradient reversal.

2. **Major. The standing omits a concurrent result on the identical protocol that beats the headline.**
   Text at fault: Verdict sentence 1 and `standing` in verdict.json.
   Evidence: UniVPM (Hu, Li, Chen, Qin, Zhu, Chng, "Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition", ACL 2023, arXiv:2306.10563) is in the collection. It is by the same group, posted the same day (18 Jun 2023, 8 minutes earlier) and built on the same noise-augmented AV-HuBERT Large encoder. MoHAVE Table 3, the source the review already uses for 4.2%, lists it at 5.2% N-WER beside MIR-GAN's 5.6%. The later CMA (Kim et al. 2024, arXiv:2407.03563, in the collection) reaches 4.6% on the same protocol.
   Fix: add to sentence 1 "and the same group's concurrent UniVPM reached 5.2% on the same encoder [concurrent]". Add UniVPM to the references and to `standing.basis`. Optionally name CMA 4.6% as the step between 5.6% and 4.2%.

3. **Minor. Wrong arithmetic in the M02 state-of-the-art line.**
   Text at fault: "MIR-GAN's 5.6% is 25% higher<!--calc-->".
   Evidence: 5.6/4.2 = 1.33. 5.6% is 33% higher, or 4.2% is 25% lower.
   Fix: "MoHAVE's 4.2% is 25% lower<!--calc-->" or "MIR-GAN's 5.6% is 33% higher<!--calc-->".

4. **Minor. The state-of-the-art comparison does not state the conditions that decide it.**
   Text at fault: "4.2% N-WER (2025) on the same encoder and protocol" (M02, M06 and table cells).
   Evidence: MoHAVE-Large has 553M activated and 1.0B total parameters, against 469M for MIR-GAN (MoHAVE Table 2). The 4.2% also adds CMA's extra self-supervised training stage (MoHAVE Sec. 5.3). Its clean WER is 1.5% (MoHAVE-Large, Table 2), which is worse than MIR-GAN's 1.2%.
   Fix: "4.2% N-WER (2025), same AV-HuBERT Large initialisation and noise protocol, mixture of experts with 553M activated parameters plus CMA training; clean 1.5% against MIR-GAN's 1.2%".

5. **Minor. MSRL is mislabelled as concurrent.**
   Text at fault: "The same group's MSRL [[14]] [concurrent]"; reference 14 "Concurrent"; Appendix "Same-group work: [[14]], [[13]] [concurrent]".
   Evidence: arXiv:2212.05301 v1 is dated 10 Dec 2022, 6 months and 8 days before 18 Jun 2023. That is outside ±6 months, so it is prior. The Appendix window, given to the month ("prior before 2022-12"), hides this.
   Fix: label MSRL prior and state the window to the day. This strengthens the M06 "standard": the same group had combined invariant and specific representations earlier.

6. **Minor. The LRS2 comparison is attributed loosely.**
   Text at fault: "AV-HuBERT Large at 2.5% [[4]]" (Verdict and claims section); "the authors' own fine-tuned AV-HuBERT base reaches 2.3% (Table 2)"; Question 1, "Were the pre-trained base rows of Tables 1 and 2 retrained or taken from Shi et al.?".
   Evidence: AV-HuBERT never reported LRS2. The 2.5% is the VATLM authors' own fine-tuning (VATLM Sec. V-C: "Since the results of AV-HuBERT were not reported on the LRS2 dataset, we fine-tuned ..."). The authors' 2.3% row is their "Base model" loaded from AV-HuBERT Large (1,759 h unlabelled, Tables 2 and 6), not AV-HuBERT Base, which VATLM reports at 3.6%. Shi et al. have no LRS2 row, so the Table 2 half of Question 1 has a known answer.
   Fix: "AV-HuBERT Large fine-tuned by the VATLM authors at 2.5%"; "the authors' own base model (AV-HuBERT Large, fine-tuned) reaches 2.3%"; limit Question 1 to Table 1.

7. **Minor. The `ahead` rule's repetition requirement is not stated, although it is met.**
   Text at fault: M02 section ("Ahead by design.").
   Evidence: in Table 3, removing the discriminator raises WER in all six configurations: noisy 11.7 -> 13.3, 8.5 -> 9.7 and 5.6 -> 5.8 on LRS3; 16.7 -> 19.4, 11.9 -> 14.5 and 7.0 -> 7.2 on LRS2. That is two datasets and two backbones, with one run each.
   Fix: one clause, "the gain repeats across both datasets and both backbones (Table 3), one run each". Keep the point that with pre-training the gain is at most 0.2.

8. **Minor. The table count lacks its denominator.**
   Text at fault: M02 row, "(127)"; slots.json M02 `"matched": 127, "n": null`.
   Evidence: the Appendix gives "127 of 127". After finding 1 the count changes.
   Fix: set `n` to the population size and render it as "126 of 127" (or the recounted values).

No format violations found: body 6,956 characters before the Appendix; no banned or pipeline words before the Appendix; `short` has no slot codes; no M12 section; state-of-the-art cells are "–" except the two noisy-LRS3 cells.

Count: 8 findings (2 major, 6 minor).
