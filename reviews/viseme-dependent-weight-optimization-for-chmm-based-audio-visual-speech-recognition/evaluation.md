Evaluator: a language model separate from the writer

Target: Karpov, Ronzhin, Markov, Železný, "Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition", Interspeech 2010, pp. 2678-2681, doi:10.21437/Interspeech.2010-710. The source text in papers/isca-karpov10-viswopt/source/text.txt is the target itself. Its title page gives the right authors; the manifest's author list (Karpov, Kryze, Ronzhin) is wrong, and the review correctly uses the paper's own list.

Checked and correct: the relative-reduction arithmetic (WER = 100 - WRR from Table 2: 37.4 to 35.0 is 6.4%, 20.6 to 19.6 is 4.9%, 3.4 to 2.7 is 20.6%); the 0.7/1.0/2.4-point gains; the test size of about 600 utterances (1500 phrases, 60% of each speaker's utterances = 90 training sentences, so 60 test strings per speaker) and 1,800-3,600 digits; nine values per class (±0.4 in steps of 0.1); the quotes from Secs. 1, 3.3 and 4 and the Abstract; the characterization of Jourlin 1997 (weight per recognition unit, simplex on training data, 70/30 split, validation set suggested in Sec. 4); Miyajima 2000's protocol (GPD-trained model-dependent weights on training data at the test SNR, Sec. 3.2); the Potamianos & Neti 2000 quote ("on a separate held-out data set", Sec. 2); the Papandreou 2009 quotes; the DOIs of refs 1, 2, 4, 5, 6 and 7 (all match the source first pages or manifests); Jourlin pages 69-72. Gate run: check_review.py gives 0 FAIL, 0 WARN, body 6,831 characters. The "no shared measure" standing is justified: the corpus is private and nothing earlier reports on it.

## Findings

1. **Major. A closer prior, the target's own reference [2], is misclassified, so the novelty sentence and the choice of "best comparable work" in M03 are wrong.**
   Text at fault: "The paper's departure is the unit: ten viseme classes rather than words or models" (M03, Usual approach); "4 of 64 classified earlier audio-visual recognizers already used per-unit weights" (Verdict; same count in slots.json, the Appendix and the audit, where oa-W3099202502 is labelled "one weight pair per stream, or no stream weights"); "The reading of the weights (Fig. 5) ... is what the paper adds".
   Evidence: the JSALT 2000 workshop final report (Neti, Potamianos, Luettin et al., the target's ref. [2]; in the collection as oa-W3099202502) states: "Global, viseme-, and phone-dependent audio-visual weights were explored in this approach, all estimated by means of minimum error training on a held-out data set" (Ch. 1). Sec. 5.5.2-5.5.4 uses "13 different weights for visual models corresponding to each of the 13 visemic classes", fitted by downhill simplex "to minimize the word errors on a held out set", with the SI test set kept apart. Table 5.5 gives test WER 13.65 (audio) → 13.35 (static weights) → 13.22 (1 acoustic + 13 visemic weights) → 12.95 (43 phone + 13 viseme weights). Sec. 5.3 also tests speech-versus-silence stream exponents and finds that "silence is better modeled in the audio stream than by the video observations", which anticipates the target's V1 (silence) finding. So viseme-class weights were in print ten years earlier, tuned on a held-out set, in a paper the target cites only as "asynchronous Multi-Stream HMMs".
   Fix: relabel oa-W3099202502 as per-unit (5 of 64; recompute 59 whole-stream). Name JSALT 2000 as the closest and best comparable prior for M03, and cite it in the Verdict and in the M03 section with its viseme-class design, held-out tuning and Table 5.5 numbers (large vocabulary, clean audio, rescoring; not the same task). Replace "the departure is the unit" with: the departure is the decoder (state-asynchronous CHMM) and the language/corpus. Weaken the Fig. 5 sentence (the silence result was already reported). The M03 verdict `behind` stands, and it gets stronger with this read prior. Add the omission of this prior to "Where the claims outrun the evidence", next to the Sec. 1 "fill the gap" claim.

2. **Major. Miyajima et al.'s 47-81% is attributed to per-unit weights, but it is the combined gain of MCE-trained HMMs plus model-dependent weights.**
   Text at fault: "the closest earlier per-unit design reported a 47–81% error reduction on other data, speaker-independent French digits [[2]]" (Verdict, first sentence, the standing sentence) and the same figure in verdict.json `standing.basis`.
   Evidence: Miyajima 2000 Abstract and Fig. 5(c): the 47-81% is system (b-2) "GPD-trained HMMs and GPD-trained model-dependent stream weights" against (a-1) "ML-trained HMMs and GPD-trained globally-tied stream weights". The model-dependent weights' own share is only shown as the gap between curves (b-1) and (b-2) in Fig. 5(b). The task is speaker-independent *isolated*-word recognition of French digits (M2VTS, jack-knife over 35 speakers, Gaussian noise).
   Fix: "the closest earlier per-unit design reported that model-dependent weights cut errors further beyond MCE-trained HMMs with global weights, on speaker-independent isolated French digits [2] (the 47–81% figure combines both changes)". Or anchor the standing sentence on JSALT 2000 (finding 1) instead. Correct `standing.basis` to match.

3. **Minor. That the weights were chosen on the test set is an inference, but parts of the review state it as fact, and it then asks the authors the same question.**
   Text at fault: short "these were tuned on the test set"; M03 State of the art "the target's per-viseme weights, tuned on the test outcome, are of that oracle kind"; Verdict "those gains were selected on the data that measure them"; slots.json M03 note "here on the test outcome".
   Evidence: Secs. 3.1-3.3 name only a training split (sentences) and a test split (digits), and say that weights are tuned "to minimize the WER". No development set is named, so test-set selection is very likely, but the paper does not say it. The review's own Question 1 asks exactly this.
   Fix: word it as an inference everywhere, for example "with no development split named, the weights were evidently chosen on the test digits". Keep the factual form used in the Verdict's third sentence ("picked by minimizing WER, with only a training and a test split named"). Drop "of that oracle kind" or recast it as "which, like oracle weights, uses test-set outcomes".

4. **Minor. The state-of-the-art figure is placed on the wrong data.**
   Text at fault: "gives a 51% average relative WER reduction over hybrid audio-only on LRS2 and LRS3".
   Evidence: Yu et al. 2022, Sec. 3: "The hybrid model experiments used the LRS2 corpus"; LRS3 is used only in the E2E experiments, where the reduction is 43%.
   Fix: "on LRS2 (hybrid system; 43% for the end-to-end system on LRS2/LRS3)".

5. **Minor. The M06 lineage is credited to a work the target does not cite, and that reference looks gate-driven.**
   Text at fault: "The coupled-HMM decoder (M06) follows [[4]]" (Liu et al., ICSLP 2002).
   Evidence: the target takes its CHMM from Nefian et al., ICASSP 2002 (its ref. [1]) and the CHMM-to-HMM conversion from Chu & Huang 2002 (its ref. [8]) (Sec. 2.1). Its visual features come from Liang et al., ICME 2002 (its ref. [9]). Liu et al. ICSLP 2002 is not in its reference list.
   Fix: "follows the Intel coupled HMM (Nefian et al. 2002, the target's ref. [1]) in the product-HMM form of Chu and Huang (ref. [8]); [4] is the same group's continuous-speech version". Or drop [4] and say this in one clause without a number.

6. **Minor. The third prior used for `behind` is a weak comparable, used to reach the count of three.**
   Text at fault: "At least three earlier recognizers fit weights without the test outcome: the two per-unit designs ... and confidence-driven exponents 'on a separate held-out data set' [[7]]".
   Evidence: Potamianos & Neti 2000 is described accurately, but it is a "toy problem of audio-visual phonetic classification" with a GMM (Abstract), and its weights are binned by confidence, not by unit. JSALT 2000 (finding 1) is a direct comparable: viseme-class weights, held-out tuning, word recognition.
   Fix: use JSALT 2000 as the best comparable prior for the `behind` rule (Jourlin, Miyajima, JSALT; best = JSALT). Keep [7] only as supporting evidence for held-out practice, or drop it.

7. **Minor. Two per-unit labels rest on a vague sentence in the target, and one prior named alongside them is missing from the population.**
   Text at fault: Appendix "Glotin et al. 2001 and Patel and Ouazzane 2007, labelled from the target's Sec. 1".
   Evidence: the target's Sec. 1 says only that these works "found some dependence of weights on speakers, utterances and AV models based on MSHMMs". That sentence does not show per-unit weights. Papandreou 2009 (Sec. II-A) names Rogozan & Deléglise 1998 (Speech Communication 26), Glotin et al. 2001 and Heckmann et al. 2002 together for "unit- or even class-dependent stream weights". Rogozan & Deléglise 1998 is not among the 70 prior recognizers.
   Fix: give Rogozan & Deléglise 1998 a decision (unclassified if its rule cannot be established). For Glotin 2001 and Patel 2007, state in the Appendix that the evidence for their labels is weaker, or move them to "unclassified". Once JSALT 2000 is counted, the per-unit count no longer depends on them.

8. **Minor. "Oracle sweep" overstates the global baseline.**
   Text at fault: "global weights that are themselves an oracle sweep over 20 weight pairs per SNR (Sec. 3.3)".
   Evidence: Sec. 3.3 describes a WER-minimizing sweep of the audio weight from 0.0 to 2.0 in steps of 0.1. "Oracle" in the cited later work [6] means weights computed from ground-truth alignments frame by frame, which is a different thing.
   Fix: "a WER-minimizing sweep over 20 weight pairs per SNR, on data the paper does not separate from the test set".

Count: 8 findings (2 major, 6 minor).
