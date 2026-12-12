Evaluator: a language model separate from the writer

# Evaluation: towards-lipreading-sentences-with-active-appearance-models (arxiv-1805.11688)

Sources checked: target text (papers/arxiv-1805.11688/source/text.txt, arXiv v1, matches AVSP 2017 paper pp. 70-75); Sterpu, Saam and Harte 2018 (arxiv-1805.11685, Table 1 and Sec. 3.1, 4); Thangthai, Bear and Harvey 2017 (arxiv-1805.02924, Sec. 4.1, 5.1, Table 3); Neti et al. 2000 (oa-W3099202502, Table 3.2); the M06 audit; Crossref for five DOIs. Counterexample hunt for patch, part-based, SIFT/HOG or constrained-local-model AAMs over the whole collection: only Takashima et al. 2016 (CLM used as a landmark tracker, no AAM features) and Hou et al. 2017 (GN-DPM landmarks, speech enhancement, not a lip reader) turn up; neither is a patch or feature-based AAM lip reader. The 0 of 20 design count stands.

## Findings

1. **Major. The "today" standing and the 61.52% argument ignore the implicit language model of the later system.**
   Text at fault: Verdict "today the same group's attention sequence-to-sequence model reaches 66.27% on that split"; "the same DCT features later reach 61.52% once the HMM is replaced [4]"; standing.basis "later sequence models on the same split more than double the AAM figure"; M06 table SOTA cell.
   Evidence: the target decodes with no language model (Sec. 3.4, "No language model was used"). In [4] the zero-input system D, with no visual information at all, reaches 45.87% (Table 1), and the authors state "a large part is owed to the implicitly learnt RNN-based language model" (Sec. 4). [4] also removes the SA sentences, which the target's protocol and the release baseline keep (Sec. 3.1 of [4]). So 66.27% and 61.52% differ from 31.59% in language modelling and test set, not only in recognizer; "same split" in standing.basis is wrong.
   Fix: in the standing, task and SOTA cell, state "SA sentences removed; attention decoder with an implicit language model (zero-input baseline 45.87%)". Replace "Same corpus, split, units and metric" in basis with "same corpus, units and metric; later result on a reduced test set and with an implicit language model". Give the matched no-LM figure within the window as context: 46.61% CD-DNN-HMM, Eigenlips [3] [concurrent].

2. **Major. The "fundamental rethink" critique is not supported, and the heading "the back end, not the feature, is the measured bottleneck" states something nothing measured.**
   Text at fault: Verdict "The abstract's conclusion that visual feature modelling needs a fundamental rethink does not follow: the authors' own bigram remark shrinks the gap to under 1 point (Sec. 5), and the same DCT features later reach 61.52% once the HMM is replaced"; bullet "The back end, not the feature, is the measured bottleneck ... but the abstract states the opposite conclusion"; `short` "the HMM is the limit".
   Evidence: (a) the abstract draws the rethink from low absolute accuracy ("The overall accuracy of the DCT is quite low (32-34%). We conclude that a fundamental rethink of the modelling of visual features may be needed"), not from the AAM-DCT gap; a bigram that lifts DCT by 3 points leaves DCT near 35% ([4], Sec. 4: "a bi-gram language model only increased the accuracy of the HMM system A up to 35%"), so the gap narrowing does not touch the argument. (b) A language model compensating for weaker features is not evidence that the HMM is the bottleneck. (c) The 61.52% is confounded by the implicit LM (finding 1); the visual contribution over zeros is about 15.7 points<!--calc-->. (d) [4] itself shows learned 2D CNN features add about 5 points over DCT under the same decoder (66.27% vs 61.52%), which supports rethinking feature modelling. (e) The authors already question HMM suitability and propose the LSTM test (Sec. 5); "the abstract states the opposite conclusion" misreads a hedged "may be needed" that sits beside that Sec. 5 caveat.
   Fix: rewrite as: "The abstract hedges that feature modelling may need a rethink; the later work of the same group bears out both halves: replacing the HMM with an attention decoder raises DCT from 31.59% to 61.52%, though a zero-input decoder already reaches 45.87%, and learned CNN features add another 5 points [4]. The paper's own data cannot separate feature from recognizer, a limit the authors state (Sec. 5)." Rename the bullet heading to "Feature and recognizer are not separated"; drop "the HMM is the limit" from `short` (e.g. "...but lose to DCT under an HMM with no language model").

3. **Minor. Bigram figures: ambiguity and corroboration.**
   Text at fault: "a bigram lifts AAM by up to 10 points and DCT by 3, leaving a gap under 1 point (Sec. 5)".
   Evidence: the paper writes "up to 10% for the AAM features, and 3% for DCT, narrowing the performance gap to less than 1%" with no table, and "up to" refers to the best AAM variant; whether the percentages are absolute is not stated. [4] Sec. 4 independently gives DCT+bigram "up to 35%", consistent with +3 absolute.
   Fix: write "by up to 10% for the best AAM and 3% for DCT, in the paper's words" and cite [4] for the 35% figure.

4. **Minor. The 34.54% baseline is second-hand but corroborated by the target; say so.**
   Text at fault: Verdict "34.54% the corpus release reported for the same protocol [1], [2], [3]".
   Evidence: 34.54% comes from [3] (Sec. 4.1: 4-state HMMs, 20 mixtures, 44 DCT coefficients). The target itself says its 31.59% "is 3% below the one obtained in [4]" (Sec. 4.2) and uses "an identical setup for the speaker-dependent scenario" (Sec. 3.1), so the protocol matches except the HMM topology (3 vs 4 states), which the review notes. The standing "below the best" is correct; no stronger prior result on this protocol (before 2017-02) exists in the collection; [3] and Thangthai and Harvey's DNN work are concurrent.
   Fix: cite the target's Sec. 4.2 sentence alongside [3] as the source of the gap, and keep "below the best".

5. **Minor. M06 `ahead` by design: valid under the rule, but the "repairs fitting" support is overstated.**
   Text at fault: "it is ahead by design because it repairs fitting, with both patch models converging on more than 95% of frames where the holistic pixel AAM converged on less than 60%".
   Evidence: the design count (0 of 20 earlier AAM lip readers patch- or feature-based; deciding priors Lan 2009, Lan 2010, Neti 2000 read) supports `ahead` by design, and no counterexample was found. But the >95% is convergence at normalised error 0.02 against OpenFace estimates (Sec. 4.1, Fig. 3), the same automatic landmarks used for training, whose lip points the authors call least accurate (Sec. 3.2); the <60% is from Sec. 4.2. The fitting advantage of patch models was established earlier in face alignment (target ref. [9]). The verdict therefore rests on novelty for lip reading, not on a recognition or validated fitting gain.
   Fix: "ahead by design: no earlier AAM lip reader used patch or SIFT appearance (Appendix); it converges more often against automatic reference landmarks (Sec. 4.1) but brings no recognition gain."

6. **Minor. The authors' own overclaim on recognition is not flagged.**
   Text at fault: (missing) in "Where the claims outrun the evidence".
   Evidence: Sec. 5: "the Patch models, especially when combined with SIFT image descriptors, are able to achieve a much higher fitting and implicitly recognition accuracy than the traditional Holistic ones". Sec. 4.2 and Fig. 8 show Holistic SIFT performing like both patch models (about 25%); only Holistic no-op is lower. The review states the fact in the Verdict but does not tie it to this sentence.
   Fix: add a bullet quoting the Sec. 5 sentence against Sec. 4.2 / Fig. 8.

7. **Minor. Person-specific bullet compares with the wrong baseline.**
   Text at fault: "For speaker 34M the person-specific face AAM beats DCT, 43.24% against 39.68%; for 03F it loses, 42.62% against 46.80% (Table 2)."
   Evidence: the authors' claim (Sec. 4.3) is specific versus global AAM, not versus DCT. Table 2: face, 03F specific 42.62 vs global 44.66; 34M specific 43.24 vs global 41.76. Opposite outcomes also hold for chin and lips, so the conclusion survives.
   Fix: give the specific-versus-global numbers; mention DCT only as context.

8. **Minor. M06 table SOTA cell states a different condition without saying so.**
   Text at fault: "66.27% viseme accuracy, same split, SA sentences removed, 2D CNN + BiLSTM [4]".
   Evidence: "same split" with SA removed is a reduced test set, and the decoder has an implicit LM while the target has none. Rule: SOTA cells only for the same task and condition, with deciding conditions stated.
   Fix: "66.27% viseme accuracy, TCD-TIMIT speaker-dependent split minus SA sentences, attention decoder with implicit LM [4]".

9. **Minor. M13 wording.**
   Text at fault: "AAM fitting about one day per speaker on a cluster".
   Evidence: Sec. 3.3: "almost one day to process the files of a single speaker using the four face models alone", then run on a 160-core cluster for a theoretical 160x speedup.
   Fix: "about one day per speaker serially for four face models; run on a 160-core cluster".

10. **Minor. Appendix population totals do not reconcile.**
    Text at fault: "193 studies of the topic table's 866-study population ... This review's population, dated against 2017-08: 152 prior, 37 [concurrent], 661 [later], 20 date unresolved."
    Evidence: 152 + 37 + 661 + 20 = 870<!--calc-->, not 866.
    Fix: state the review's population total (870) and say how it differs from the topic table's 866, or correct one of the figures.

11. **Minor. `short` and JSON fields.**
    Text at fault: `short` "The first patch and SIFT AAMs for lip reading ..."; `en.speaker` "Not stated"; `en.task`, `en.key_result` empty.
    Evidence: "first" is an absence claim without the Appendix reference (acceptable only where the count is cited); the paper is explicitly speaker-dependent (Sec. 3.1, 4.2) and has a clear task and key result.
    Fix: "No earlier lip reader used patch or SIFT AAMs; they fit faces more reliably but lose to DCT by 6 points under an HMM with no language model." Fill `en.speaker` "Speaker-dependent, 56 speakers", `en.task` "Visual-only 12-viseme sentence recognition, TCD-TIMIT", `en.key_result` "DCT 31.59%, AAM about 25% viseme accuracy, no LM".

Checked and correct: 31.59%, 25.28% (from [4] Table 1; target gives about 25%), 66.27%, 61.52%, 46.61%, 34.54%; Neti 58.14% vs 64.00% WER (Table 3.2; note the noise features at 61.37% also beat AAM there); Table 2 values; Lan 2010 corpus description; labels prior/[concurrent]/[later] (AVSP 25 Aug 2017; [3] Sept 2017 concurrent; [4] arXiv May 2018 later). DOIs 10.21437/AVSP.2017-14, 10.1109/ICIP.2018.8451388, 10.1109/TMM.2015.2407694, 10.1109/TASL.2008.2011515, 10.21437/ICSLP.1996-15 match titles, venues and years. Body about 6,800 characters including the table; English only; no banned wording before the Appendix; no M12 section.

Count: 11 findings (2 major, 9 minor).
