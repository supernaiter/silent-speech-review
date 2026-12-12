Evaluator: a language model separate from the writer

# Evaluation: LiteVSR (arXiv:2312.09727, ICASSP 2024)

Sources checked: target text (papers/arxiv-2312.09727/source/text.txt, v1 15 Dec 2023); Afouras et al. 2019 (arxiv-1911.12747, Table 3 and Sec. 4); Lip2Vec (arxiv-2308.06112, Tables 1-2); u-HuBERT (arxiv-2207.07036, Tables 2, 3, 15); OpenSR (arxiv-2306.06410); Laux et al. 2023 (pmc-9844948-icuvsr); LiteVSR2 (arxiv-2409.07210, Table 1); Crossref for all 11 DOIs.

## Findings

1. **Major: standing on LRS3 misses a stronger prior label-free result.**
   Text: "a new best for label-free lip reading at publication against 54.2% and 61.7% for the ASR-teacher system of Afouras et al." (Verdict; also `standing.at_publication: "new best"`, `prior_best`).
   Evidence: u-HuBERT (Hsu and Shi, arXiv July 2022, NeurIPS 2022; already reference [12] of this review, but cited only for run spread) reports zero-shot visual-only LRS3 WER with no transcribed video. Fine-tuned on LibriSpeech audio only, which is out of domain and holds no transcripts of any audio-visual data, it reaches **39.4%** V-WER on LRS3 test (Table 3: "LRS3+VC2-En LibriSpeech A ... 39.4"). Fine-tuned on transcribed LRS3 audio only, it reaches 31.6% (Table 2, zero-shot row). Neither uses a language model ("without fusing external language models", Sec. 5). This is prior work (17 months before the target) under the review's own condition ("trained without transcripts of any audio-visual data"), and 39.4% beats LiteVSR's 54.7% by 15.3 points<!--calc-->. Its conditions differ in ways the review should name: 1,759 h of unlabelled LRS3+VoxCeleb2 against 639 h, and roughly 960 h of LibriSpeech transcripts against a 16,000 h ASR corpus. u-HuBERT reports no LRS2 number, so Afouras et al.'s 54.2% stays the best prior label-free LRS2 result.
   Fix: set `at_publication` to reflect a split result: new best on LRS2 (47.4% vs 54.2%, Afouras et al.); below the best on LRS3 (54.7% vs 39.4%, u-HuBERT with LibriSpeech-only audio labels, 1,759 h unlabelled AV). Rewrite the first Verdict sentence, `standing.prior_best`/`basis`, `short`, `expert_take_*` and the M02 evidence paragraph to match. The fair framing is that LiteVSR reached its result with about a third of the unlabelled video, one consumer GPU and a 13M-parameter teacher. Under the rules that is an efficiency point, not an accuracy lead.

2. **Major: u-HuBERT is misclassified in the M02 population, so the design counts and the `ahead` reasoning are wrong.**
   Text: "13 of 16 earlier lip readers ... still need transcribed video before they output text"; "none of the 16 earlier studies in the Appendix decodes through the teacher's own head, and the 7-point lead far exceeds the run spread on LRS3"; Appendix "text output requires transcribed video 13"; audit `usual_approach...pids` lists arxiv-2207.07036.
   Evidence: u-HuBERT's whole point is text output from video with no labelled video: a head fine-tuned on audio alone decodes visual input (Tables 2-3). It belongs with the label-free routes, which makes the counts 12 of 16 needing transcribed video and 4 label-free routes. It is the closest prior design to LiteVSR's idea of decoding video through a head trained only on audio. The two still differ: u-HuBERT uses one shared self-supervised encoder and its own audio-fine-tuned head, while LiteVSR regresses an intermediate layer of a frozen, externally trained ASR and reuses that ASR's upper layers unchanged. So a narrow `ahead` by design (rule a) can survive, but only if u-HuBERT is named as the deciding prior, read at its zero-shot passage, and distinguished in the text. The result route (rule b) fails on LRS3 (finding 1). The sentence "the 7-point lead far exceeds the run spread on LRS3" must go. Only the LRS2 lead over Afouras et al. (6.8 points) is a prior-matched result lead. The whole-collection recall search included "zero-shot lip reading" and still missed "zero-shot modality transfer". Bound the absence claim accordingly or add the synonym.
   Fix: reclassify u-HuBERT; restate the usual-design count as 12 of 16 and the label-free routes as 4 (teacher transcripts 1, cascades 2, audio-only fine-tuned head 1); rebase `ahead` on design (a), narrowed to "regression to an intermediate layer of a frozen external ASR, with its unchanged head as decoder", citing u-HuBERT as the closest prior; restrict the result argument to LRS2; update audit `design_counts`, `usual_approach`, `matched_prior`, recall `result`, and extra.json `teacher_head_reuse_prior`.

3. **Major: linkedin.txt and `short` repeat the overturned standing, and linkedin.txt contradicts itself.**
   Text (linkedin.txt): "the best label-free result at the time against 54.2% and 61.7% for Afouras et al. (2019)" and later "the concurrent Lip2Vec already reached 26.0% on LRS3 without transcribed video". `short`: "Best label-free lip reader at publication (LRS2 47.4%, LRS3 54.7% WER vs 54.2%/61.7%)".
   Evidence: finding 1 (u-HuBERT 39.4% on LRS3, prior). In linkedin.txt, "best at the time" and "already reached 26.0%" also cannot both stand for a reader who does not know the ±6-month rule.
   Fix: e.g. `short`: "Best label-free LRS2 result at publication (47.4% vs 54.2% WER); on LRS3 its 54.7% trails u-HuBERT's 39.4%, and the 'first' claim ignores 2019 and 2022 label-free systems." Change linkedin.txt in the same way ("the best label-free LRS2 result at the time; on LRS3 an earlier self-supervised model without transcribed video already reached 39.4%, and Lip2Vec, public four months earlier, 26.0%").

4. **Minor: Lip2Vec timing wording.**
   Text: "today the [concurrent] Lip2Vec reaches 26.0% on LRS3 under the same condition".
   Evidence: The [concurrent] label is correct: arXiv v1 is 11 August 2023, four months before the target, and it appeared at ICCV in October 2023. The number and conditions are also correct: Large AV-HuBERT encoder pre-trained on 1,759 h, prior network on 433 h of unlabelled LRS3 pairs, frozen wav2vec 2.0 ASR, no video-text labels (Lip2Vec Table 1, "1759h 433h ... 26.0", and Sec. 4 "the prior network weights are not fine-tuned using labeled data containing video-text pairs"). But "today ... reaches" reads as later work. The 49.5% Base figure (433 h, 30 h† of unlabelled pairs) is also correct.
   Fix: "the [concurrent] Lip2Vec, public four months earlier, already reached 26.0% on LRS3 without labelled video". The review could also give the label-free LRS2 value today: LiteVSR2 [later] 40.6% (arxiv-2409.07210 Table 1).

5. **Minor: the run spread is attributed to the wrong column.**
   Text: "against a five-run standard deviation of 0.14 to 0.29 points for LRS3 visual-only WER [[12]]"; audit `run_spread ... "LRS3 visual-only clean / noisy"`.
   Evidence: In u-HuBERT Table 15 the columns are AV clean, AV noisy, A clean, A noisy, V. "20.25 ± 0.14" is noisy-audio WER; visual-only is "29.57 ± 0.29" (and 27.30 ± 0.12 for the TD model).
   Fix: "a five-run standard deviation of 0.12 to 0.29 points for LRS3 visual-only WER"; correct the audit unit text and notes u1 condition.

6. **Minor: the time claim should credit the authors' own statement.**
   Text: "The label-free headline needs weeks of single-GPU pre-training, not the claimed few days." (Verdict)
   Evidence: "Within a few days" is in the abstract and Sec. 1.2 ("a baseline model that can be trained on a single consumer-grade GPU within a few days"). The authors themselves state in Sec. 4.1 that "When relying solely on unlabeled data, the training duration extends to 16 days to attain a sub-50% WER on LRS2". Since 47.4% is below 50%, the label-free headline needs at least 16 days. "Weeks" is supported, but it is an inference and should carry <!--calc-->. The body bullet in "claims outrun" already handles this correctly. The Verdict sentence presents the 16-day fact as the review's finding against the authors.
   Fix: "The authors' own Sec. 4.1 puts label-free training below 50% on LRS2 at 16 days, so the 'few days' of the abstract applies only to the fine-tuned model<!--calc-->."

7. **Minor: OpenSR has a self-contradictory chronology label.**
   Text (ref 11): "Prior (arXiv v1 10 June 2023); not cited by the target. [concurrent]"
   Evidence: 10 June 2023 is 6 months and 5 days before 15 December 2023. That makes it prior at day granularity and [concurrent] under the review's month rule. The line says both.
   Fix: keep [concurrent] (the declared month rule) and drop "Prior", or switch to day granularity and treat OpenSR (36.0% LRS2 with LRS2 audio transcripts) as prior under a different condition.

8. **Minor: the "first attempt" rebuttal can be stronger.**
   Text: "The 'first attempt' claim (Sec. 1.2) is contradicted by Afouras et al. ..."
   Evidence: u-HuBERT (2022) is a second, end-to-end prior counterexample: zero-shot lip reading from audio-only labels. The quote and location are otherwise right (Sec. 1.2: "the first attempt to train a model capable of performing end-to-end lip-reading without requiring any labeled data during training"), and so is the Laux et al. 2023 credit to Afouras et al. ("a way of training lip reading models without ground-truth annotated video data").
   Fix: add u-HuBERT to that bullet.

9. **Minor: the body is at the length cap.**
   Evidence: measured as check_review.py defines it (from the first "## " to the Appendix, [[n]](#ref-n) counted as [n]), the body is 7,007 characters including the calc comments (about 6,950 without them). The fixes above add text.
   Fix: trim while applying them, for example by shortening the M02 conditions paragraph.

## Checked and correct
- 47.4/54.7 (label-free) and 35.0/45.7 (59 h fine-tuned); 639 h = 195 + 444; 59 h = 29 + 30; 13M parameters; 17 Conformer layers split 8/9; 16,000 h ASRSet; 1,025 BPE units; 64 x 64 grayscale; RTX 3090; 10k iterations per hour; 250 ms per second on an i7-8550U: all match the target.
- Afouras et al. label-free 54.2/61.7 and fully supervised 51.3/59.8 (Table 3). The target's Sec. 4.3 compares against 51.3/59.8, so the review's "label-free baseline is hidden" point is correct. VoxCeleb2, the 6-gram LM and the word-level-pretrained front end are all confirmed in Sec. 4.1 of Afouras et al.
- Arithmetic: 6.8 (12.5%) and 7.0 (11.3%) points; 28.7 points; 10M/10k per hour ≈ 42 days.
- AV-HuBERT Large 433 h/30 h at 48.4 (CTC) and 44.8 (CE), as in Lip2Vec Table 2.
- All 11 DOIs resolve to the stated titles (Crossref), and the venue, year and pages are right. Lip2Vec and Kim et al. are [concurrent]; Simic and Bocklet is [concurrent].
- No banned or pipeline words before the Appendix; no Japanese; no M12 section; state-of-the-art cell only on M02.

Count: 9 findings (3 major, 6 minor).
