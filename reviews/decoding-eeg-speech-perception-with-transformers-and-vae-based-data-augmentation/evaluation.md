Evaluator: a language model separate from the writer

# Evaluation: Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation (arXiv 2501.04359)

Sources checked: target v2 text (wiki `arxiv-2501.04359/source/text.txt`; the PDF in `arxiv-2501-04359-augvae` has the same SHA-256 as v2 although its manifest says v1), the v1 PDF text the writer downloaded to work-aux (`src/v1n.txt`, "arXiv:2501.04359v1 [eess.AS] 8 Jan 2025"), Défossez et al. arXiv v2 (wiki `arxiv-2208.12266-natmi`), Zhang et al. 2026 (wiki `arxiv-2605.24524`), Rannaleet et al. 2026 (wiki `arxiv-2607.18345-dpmaad`), Gaddy and Klein 2020 and 2021 (wiki `arxiv-2010.02960`, `arxiv-2106.01933`), the three topic audits, notes.json, arXiv API and Crossref.

What holds up:
- The writer's own arithmetic. Chapter I of the Project Gutenberg text (work-aux `src/alice.txt`) has 2,166 tokens and 611 types when apostrophe words stay joined, and 2,193 tokens and 606 types when they are split (the paper gives 2,129 words and 601 classes). The ten most frequent words cover 26.64% of tokens (26.90% with the split), and "the" covers 4.25% (4.20%). So "about 26.6%" and "about 4.2%" are right. The ten words the classifier actually predicted in v1 (she, the, was, it, and, to, i, that, had, a) cover 25.5 to 25.8%.
- The version note. arXiv lists v1 on 8 Jan 2025 and v2 on 29 Dec 2025. Top-1 4.1%, top-10 26.82% and the WERs in Table 3 (20.97/92.48, 37.73/92.32, 2.91/93.23) are the same in both versions. The quotes the review gives as v1-only are verbatim in the v1 text: the 8:1:1 random split, "all sentences appeared in both the training and validation sets, though with data from different subjects", 10 subjects with stratified sampling, and "plateaued at 26.82% after just two epochs". v2 does call the step a fix for "data leakage" (Sec. 7.2).
- The M06 and M12 counts match the audits. M06 has 11 closed-set classifiers, 9 sequence decoders, 2 match/mismatch and 2 contrastive retrieval designs among 24 prior studies, with 0 unclassified. M12 has 5 brain-free or null controls, 18 with none and 1 unclassified. I checked the five controls at their passages: Jo et al. 2024 uses noise input, NeuSpeech and MAD use Gaussian noise, 2312.10987 uses shuffled input, and 2309.07701 generates null sequences from a language model only. The prior, concurrent and later labels are right. Jo et al. v1 dates from 10 May 2024, MAD from 3 Jun 2024, BrainECHO from 19 Oct 2024 and Auster et al. from 28 Oct 2025.
- The citation finding on reference [17] is correct: the target lists Willett et al. as authors of the Nieto et al. dataset DOI 10.1038/s41597-022-01147-2.
- The quotes match the text: Sec. 1, 7.2, 7.3, 10, the Krishna abstract, the Jo abstract, and NeuSpeech Sec. 3.3 / MAD Sec. 4.3. check_review.py gives 0 FAIL and 1 WARN, the read-budget WARN that is acceptable. The body is 6,926 characters by the checker's count.

## Findings

1. **major: the standing says "shares no measure", but Défossez et al. report word-level top-10 on the Brennan EEG.**
   Text at fault: Verdict, "shares no measure with the best earlier result on these data". The same claim is in `standing.at_publication` ("no shared measure"), `standing.basis` and `short`.
   Evidence: Défossez et al. define a "Word-level evaluation" (Sec. 2.6), in which segment probabilities are grouped by word and top-1/top-10 word accuracy is reported. Appendix A.7 gives Brennan (EEG) top-10 word-level accuracy of 35.9% for test words that were present in training and 9.7% for words absent from training. Their test vocabulary is 148 words (Table 1), on a split with "no identical sentences across splits". This is the closest measure to the target's 601-class top-10 word accuracy. It is not matched: the vocabulary, the split and the decoder all differ. But it exists, and the review's claim that nothing is shared is wrong. The same appendix also undercuts the target's Sec. 4.2 claim that 601 classes are "consistent with Meta's formulation on the same dataset": Meta's test vocabulary was 148 words.
   Fix: change the first Verdict sentence, `standing` and `short` to something like this. "On the Brennan listening EEG the paper's 26.82% top-10 over 601 word classes (validation split, sentences shared with training) has no matched earlier result. The nearest is Défossez et al.'s word-level top-10 of 35.9% for test words seen in training and 9.7% for unseen words (148-word test vocabulary, sentence-disjoint split, arXiv v2 App. A.7), beside 25.7 ± 2.9% top-10 among 190 segments [2]." Add one bullet under "claims outrun" on the "consistent with Meta's formulation" sentence of Sec. 4.2.

2. **minor: "still the reference today" leaves out a later controlled re-run on the same data.**
   Text at fault: Verdict, "still the reference today"; `standing.today`, "unchanged on that measure".
   Evidence: Zhang et al. 2026 ("What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval", arXiv 2605.24524, [later]) Table 24. With fixed-length windows and stimulus-identity splits on the Brennan EEG (388 candidates), they get R@10 of 3.47% with Défossez's exp-dilated CNN and 7.21% with Dense-TCNN, against 2.58% chance. The authors call this "a near-chance regime". No later result beats 25.7%, but the later controlled evaluation suggests that much of the EEG retrieval signal on these data does not survive stricter controls. That supports the review's M12 argument directly.
   Fix: add to `standing.today` and the M06/M12 state-of-the-art lines: "a [later] re-run with fixed windows and stimulus-identity splits finds near-chance retrieval on these data (R@10 7.2% against 2.6% chance among 388 candidates)", cited as a new reference.

3. **major: the EMG lineage is attributed to the wrong Gaddy and Klein paper.**
   Text at fault: M06, "The paper runs both heads on the convolutional transformer of the EMG work of Gaddy and Klein [[4]]". Reference 4 is "Digital Voicing of Silent Speech", EMNLP 2020, and `notes.json` t16 makes the same attribution.
   Evidence: the EMNLP 2020 model is "3 bidirectional LSTM layers with 1024 hidden units" with a WaveNet decoder (wiki `arxiv-2010.02960`, Sec. 3). The design the target describes in Sec. 4.1 (convolutional residual blocks, a transformer with relative position embedding, an auxiliary phoneme loss and HiFi-GAN) is Gaddy and Klein 2021, "An Improved Model for Voicing Silent Speech", ACL 2021 (arXiv 2106.01933, doi 10.18653/v1/2021.acl-short.23). Gaddy's 2022 thesis, the target's [10], repeats it. The target's code is forked from the 2020 repository, which the 2021 paper updated.
   Fix: cite Gaddy and Klein 2021 (arXiv 2106.01933) for the convolutional transformer and keep [4] only for the repository lineage if at all. Update refs.json, .bib and notes t16.

4. **minor: the M12 "behind" verdict needs to say why a practice used by 5 of 24 studies sets the bar.**
   Text at fault: M12, "Verdict: behind; 5 earlier studies meet the condition". The table says "No brain-free control, of 24 (18)", the same as "This paper".
   Evidence: the rule (at least 3 comparable earlier works, best one read) is formally met. But the table shows the paper doing what 18 of 24 earlier studies do, and the defect the text names first is the missing chance level, frequency baseline and test result. The brain-free control is the 5-of-24 design. Défossez et al., the one comparable study on these data, report a random model (5.3%) but no brain-free input. The link the review leaves implicit is that a noise or null input is exactly what exposes the frequency prior, and that two named conclusions (Sec. 7.2, Sec. 10) depend on it.
   Fix: add one sentence along these lines: "behind although most earlier decoders also omit it, because the 26.82% sits on the frequency prior and only a null-input or most-frequent-word baseline separates the two". Better still, count chance-level or baseline reporting among the 24 and give that denominator as well.

5. **minor: the M03 state-of-the-art absence claim covers later work that the screen only dated, and it has a counterexample.**
   Text at fault: M03, "no neural speech decoder in the Appendix search, earlier or later, reports a gain from generated training samples (2025 search)".
   Evidence: in the M03 audit, every 2025+ candidate is marked "later; not prior" and none was classified. One of them, Rannaleet et al. 2026 (arXiv 2607.18345, [later]), generates synthetic speech-evoked EEG with diffusion models and reports that adding it "significantly improves AAD performance compared to models trained solely on measured EEG data (p < .05)". This is listening EEG, but the task is locus-of-attention decoding, not word decoding. Whether it is in scope depends on the inclusion rule, but the claim "earlier or later" is not supported as written. "(2025 search)" is also process wording and should not appear before the Appendix.
   Fix: either limit the claim to prior work ("no earlier neural speech decoder adds generated samples") and add "a [later] listening-EEG attention decoder reports a gain from diffusion-generated samples [n]", or classify the later candidates in the audit. Delete "(2025 search)" and "in the Appendix search".

6. **minor: the `<!--calc-->` marker is used on an inference.**
   Text at fault: M03, "A classifier at the frequency prior cannot gain from samples drawn around per-word means that leave the label distribution unchanged<!--calc-->."
   Evidence: this sentence involves no arithmetic. It is a reasoned inference stated as a certainty ("cannot").
   Fix: "A classifier sitting at the frequency prior is unlikely to gain from samples drawn around per-word means, which leave the label distribution unchanged." Remove the calc marker.

7. **minor: inferences in M12 are stated as facts.**
   Text at fault: M12, "2.91% training WER measures memorized transcripts and 93.23% validation WER shows no signal, so Sec. 10 does not follow."
   Evidence: neither the target nor the review reports a chance-level WER for an 84-sentence closed set, so "shows no signal" is an inference.
   Fix: "the 2.91% training WER is consistent with memorized transcripts, and a 93.23% validation WER on sentences already seen in training gives no evidence of a signal, so Sec. 10 does not follow."

8. **minor: "equals" overstates a baseline that depends on tokenization and on the split.**
   Text at fault: Verdict, "it also equals what always guessing the chapter's ten most frequent words would score, about 26.6%"; `short`, "equals a ten-commonest-words guess".
   Evidence: my recomputation gives 26.6 to 26.9% depending on tokenization. The validation token distribution is not reported, and `verification_status` itself notes that the figure comes from the chapter text.
   Fix: "matches, within a point, what always guessing the chapter's ten most frequent words would score (about 26.6%)". In `short`, use "matches".

9. **minor: there are process notes in the JSON.**
   Text at fault: `verification_status.open_items`, "Design counts are screens on title and record text with passage checks (pattern match tier). The collection manifest of arxiv-2501-04359-augvae labels its PDF v1, but its SHA-256 matches arXiv v2; ... quoted from the v1 PDF. The 26.6% frequency baseline is computed from the public-domain chapter text..."
   Evidence: the writer lessons ban process notes in JSON and words such as "pattern match" (outside the matched_tier label), manifest/PDF/SHA wording and "record text".
   Fix: shorten it to substance only, for example "Frequency baseline computed from the chapter text; the validation token distribution is not reported." Keep the manifest mislabel for the operator report, not the published JSON.

10. **minor: the M06 inference from Krishna et al. does not address the claim it is aimed at.**
    Text at fault: M06, "so the EMG origin claimed in the v2 abstract is lineage (Appendix)".
    Evidence: Krishna et al. [7] used acoustic end-to-end ASR models on listening EEG, not an EMG model. Their work shows that a CTC or attention recognizer on listening EEG was not new. It does not refute "one of the first systematic adaptations of EMG-to-speech modeling to EEG" (v2 abstract), which is about where the model came from. As written, the sentence reads as a non sequitur.
    Fix: "so a speech-recognition-style CTC decoder on listening EEG was not new; the EMG origin changes the lineage, not the design, and no ablation tests that encoder against an EEG-native one."

Findings: 10 (2 major, 8 minor).
