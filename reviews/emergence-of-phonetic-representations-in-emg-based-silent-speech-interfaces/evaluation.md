Evaluator: a language model separate from the writer

# Evaluation: Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces (isca-toussaint26_interspeech)

Checked against the target PDF (ISCA archive, sha256 6fe5e16b…, pp. 4837-4841, Tables 1-3 and Fig. 4 rendered), the M06 audit, notes and claims, Lee et al. 2026 (wiki), AV-HuBERT (arXiv 2201.02184, wiki), LiRA (arXiv 2106.09171, wiki), u-HuBERT (arXiv 2207.07036, wiki), TinyMyo (arXiv 2512.15729 v1, fetched), Crossref and the arXiv API.

Things that check out: every Table 1, Table 2 and Table 3 number quoted is correct. The Fig. 4 CKA cells are correct (0.949, 0.495, 0.246). The 0.41-point Table 1/Table 2 discrepancy (84.68 against 84.27) is the largest of the six last-layer pairs, and 80.08 − 77.73 = 2.35 is right. All six DOIs and five arXiv ids resolve to the stated titles, venues and years. The labels are right: Hwang (arXiv v1 2026-02-06) and emg2speech (2025-10-28) are prior to the 2026-09-27 first public date, and Lee 2026 (same Interspeech) is concurrent. check_review reports 0 FAIL, 0 WARN and 6,917 body characters. There is no Japanese, there are no slot codes in `short`, and there is no pipeline vocabulary before the Appendix. Inside the EMG population I found no counterexample. A wiki-wide search for probe terms ("linear prob*", "probing classifier", "layer-wise prob*") in EMG-mentioning texts hits only emg2speech and the concurrent affect paper (2603.11715, excluded). TinyMyo (Dec 2025, Gaddy corpus) fine-tunes its encoder with layer-wise LR decay and is not a frozen probe.

## Findings

1. **Major: "first of its kind" and M06 "ahead by design" rest on an EMG-only boundary that is not justified, and earlier silent-speech decoders in other modalities ran the same layer-wise analysis.**
   Text at fault (Verdict): "it is ahead by design: none of 93 earlier EMG decoder studies probes hidden layers for speech units outside the training objective". Also verdict.json `standing.at_publication: "first of its kind"` and `short` "First probe of what EMG speech decoders learn".
   Evidence: the rules say published reviews count precedents from any signal when deciding novelty, unless a narrower boundary is justified explicitly. The Appendix restricts the population to surface EMG without saying why. Earlier precedents:
   - AV-HuBERT (Shi et al., ICLR 2022, arXiv 2201.02184, in the collection) measures frame-level phone purity and NMI of hidden-layer features across all layers and iterations, for lip-video and audio-visual models trained without phone labels (App. E.1 and E.3, Fig. E.1: "the middle layers show higher quality than the other layers").
   - u-HuBERT (arXiv 2207.07036) reports per-modality phone NMI of hidden features (Table 1).
   - LiRA (Interspeech 2021, arXiv 2106.09171, in the collection) evaluates frozen features from each ResNet and conformer block of a self-supervised visual encoder on LRW word classification (Fig. 3, "features extracted from different layers").
   - The cross-objective finding itself, phones linearly decodable from a character-CTC model's hidden layers, is the core result of Belinkov and Glass 2017 for audio ASR (arXiv 1709.04482, "Analyzing Hidden Representations in End-to-End Automatic Speech Recognition Systems").

   Fix: either (a) widen the M06 population to silent-speech decoders of any signal, cite AV-HuBERT and LiRA as priors and move M06 to `standard` (the design transferred to EMG), or (b) keep `ahead` only with an explicit Appendix sentence that justifies the EMG boundary, naming AV-HuBERT and LiRA as cross-modal precedents. In case (b), change standing and `short` to "first for EMG decoders" and add Belinkov and Glass as the origin of the cross-objective phone-probe result.

2. **Major: the Verdict's "rests on one layer of one run" misstates Table 2.**
   Text at fault (Verdict): "that synthesis training beats a phone-trained baseline, which rests on one layer of one run". Also "rests on Table 2, layer 10 (80.08%) against the phone model's best layer (77.73%)".
   Evidence: in Table 2, EMG-to-speech probes above EMG-to-phones at four of five layers: layer 8 79.44 vs 75.22, layer 9 79.63 vs 76.43, layer 10 80.08 vs 77.15, layer 11 79.21 vs 77.73. It reverses only at layer 12 (74.54 vs 75.23). The authors' sentence is about "probing earlier layers" (§3), which matches the data. "One run" is fair. "One layer" is not.
   Fix: "rests on one run, and holds at layers 8-11 of Table 2 but reverses at the last layer (Table 1 and Table 2), against a baseline the paper does not validate". In the claims section, say that the gap is 1.5-4.2 points across layers 8-11<!--calc-->, not only best-vs-best.

3. **Major: the M03 confound misattributes a reading to the authors and ignores evidence against it.**
   Text at fault: "the data fit a pretraining run that changed little as well as one that learned an unrelated space; the authors list both readings (§4)". Also the Verdict: "which the numbers cannot separate from a pretraining run that barely moved the network".
   Evidence:
   - The authors' §4 alternatives are (i) contrastive classes "not semantically aligned with neither phonetic nor acoustic information", (ii) "this contrastive pretraining method may not be adequate", and (iii) "the dataset may not be large enough". None of these is a run that barely moved the network.
   - The numbers partly speak against "barely moved". Pretrained-vs-random CKA is only 0.246 (Fig. 4). Pretrained features are more similar to every trained model (0.100-0.197) than random features are (0.055-0.109), so pretraining moved the features toward the trained models. If the pretraining and the random baseline share an initialization, a barely moved network would give CKA near 1. The paper does not state whether they do.
   - The target notes that the same emg2vec recipe was "useful for the actual EMG-to-text task [26]" (§3).
   - The introduction hedges with "may have failed", so "presents the second as shown" overstates it.

   Fix: credit the authors' own three alternatives to them. Give "under-converged pretraining" as the review's untested alternative, worded as an inference. Note the CKA pattern and the emg2vec downstream gain as evidence against it, and keep the question about the pretraining loss and the shared initialization. In the Verdict, replace "cannot separate from" with "do not rule out".

4. **Minor: the standing pair mixes scorers.**
   Text at fault: "silent-EMG synthesis WER of 42.2% in 2021 [3] and 25.14% today [4]".
   Evidence: Lee et al. re-score Gaddy's 2021 model under their own protocol (mean of 10 seeds, 98 silent test utterances) at 26.75 ± 0.99% WER, against 25.14 ± 0.90% for their model (Table 1). Placed side by side, 42.2 and 25.14 suggest a 17-point improvement. Under the like-for-like protocol the improvement is 1.6 points.
   Fix: "26.75% for Gaddy and Klein's model and 25.14% for the best concurrent model under the same 10-seed protocol [4]". Alternatively, drop the 2021 figure.

5. **Minor: the pretrained-below-random claim is selective.**
   Text at fault: "The pretrained setup probes below random initialization (37.56% against 38.46%)".
   Evidence: in the non-silent column of Table 1 the order reverses (4.45 against 4.24). Both differences are within the 0.41-point spread the review itself takes as run-to-run noise.
   Fix: "probes at the level of random initialization (37.56 against 38.46 with silence, 4.45 against 4.24 without)".

6. **Minor: an inference is stated as fact.**
   Text at fault: "well above the 38.46% that silence frames alone give a random-initialization probe".
   Evidence: the paper never reports the silence share or the majority-class rate (the review itself asks for it under "What the field needs next").
   Fix: "the 38.46% of a random-initialization probe, close to what predicting silence would give".

7. **Minor: the repetition offered for `ahead` is not repetition of the measurement.**
   Text at fault: "The design is repeated across eight setups and five layers, the repetition this verdict rests on."
   Evidence: the setups and layers are different conditions, not repeats. The study has one speaker and one run, and its only exposed rerun spread is the Table 1/Table 2 discrepancy. The rule asks a single-participant study to name another form of repetition. Here the consistency of the cross-objective ordering across layers 8-11 is the defensible form.
   Fix: name that form explicitly, or let finding 1 decide the verdict.

8. **Minor: the absence audit is incomplete for the same-group prior.**
   Evidence: the audit has `recall_sample: 0` and `fulltext_pattern: null`. The Appendix's synonym search covers only the 86 "no analysis" studies, not the whole collection, and records no recall sample. emg2vec (same group, EMBC 2024) evaluated phone classification on pretrained EMG features (target §1: improvements "marginally so for speech synthesis and phone classification"). Whether it used frozen features is unknown, and it is not labelled in the 0-of-93 count.
   Fix: record a recall sample in the audit, and state emg2vec's design from its paper, or state that it is excluded from the count and why.

9. **Minor: the seed spread is transferred from another system without being worded as an inference.**
   Text at fault: "the synthesis-probe gap of 35.99% against 35.26% WER is below the roughly one-point seed spread measured on this corpus [4]".
   Evidence: Lee's ±0.9-1.0 is the seed SD of fully trained ETS systems under Whisper-style scoring of 98 silent utterances. The target's linear probes, scorer and test mode are unknown. The paper also draws no conclusion from this gap beyond "similarity".
   Fix: mark the sentence as an inference ("seed spreads of about one point on this corpus [4] suggest…"), or drop it.

10. **Minor: a next-step item is tied to the wrong component.**
    Text at fault: "M05: the same probes on a multi-speaker corpus".
    Evidence: speaker coverage is a data and evaluation matter (M01/M11), not sensors.
    Fix: retag the item as M01 or M11.

Count: 10 findings (3 major, 7 minor).
