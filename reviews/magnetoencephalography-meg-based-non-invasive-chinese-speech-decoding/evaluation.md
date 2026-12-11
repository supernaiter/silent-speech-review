Evaluator: a language model separate from the writer

# Evaluation: magnetoencephalography-meg-based-non-invasive-chinese-speech-decoding

Sources checked: wiki papers/arxiv-2506.12817/source/text.txt (arXiv v1, 15 June 2025; the only arXiv version) and papers/doi-10.1088-1741-2552-ae1ea2 (same v1 PDF); the JNE landing page (abstract only; body paywalled); the public MASD repository files src/train.py and src/train_single.py (raw files); wiki texts of Dash 2020 (pmc-7154084-megphrases), Liu 2026 (pmc-13165879-mandarinverbs), Sato 2024 (arxiv-2407.07595), Inoue 2026 (doi-10.1088-1741-2552-ae54d0), EEGAlign (arxiv-2607.25626-eegalign), EEG2TEXT-CN (arxiv-2506.00854), SACM (arxiv-2505.19652), isca-li24ga-eeg2mel; the three topic audits; arXiv API, Crossref and OpenAlex for references.

Verified as correct: 10.69% / 35.80% (Table 6, BERT+wav2vec2, frequency noise), chance 2.08%, 3.29-point top-1 gain (Sec. 5.3), 25.86 → 31.19 (Mel) and 32.15 (fastText) in Fig. 6, the 0.19-0.35 top-5 increments over wav2vec2 alone, 18 configurations in Table 6, cross-subject 4.15 → 4.76 (Table 3), 70-170 Hz Hilbert envelope (Sec. 3.3), overt reading during the 1 s stimulus (Sec. 3.2), Défossez called non-invasive in Sec. 2.1 and invasive in Sec. 2.2, Baidu TTS (Sec. 4.2), no SD or test anywhere; code: baseline EEGNet F1=4, D=2, F2=8; wav2vec2 branch F2=102, BERT branch F2=76; `np.mean(sound_feature, axis=-1)`; no `np.std` in the code. Dash 2020: five phrases, eight subjects, "up to 93% for the imagined and 96% for the spoken phrases". Liu 2026: 69.93% ± 3.07%, six verbs, 30 participants, overt reading. M12 count 12+8+3+1+2 = 26 matches the audit. Body before the Appendix is 6,836 characters; no banned wording found in the body or JSON values; M12 section names the conclusion it undoes (Sec. 5.3). Standing "no shared measure" is right at publication: no other result exists on this private 48-word MEG set, and Dash 2020 (5 English phrases) is a correctly labelled prior, not a matched one.

## Findings

1. **major — the priority claim attacked belongs to arXiv v1, while the review cites the journal version.**
   Text: "so the claim to be the first modality-assisted non-invasive decoder fails" (Verdict; also M02 section "then claims priority (Abstract; Sec. 6)"; verdict.json `position`; linkedin.txt "its claim to be the first modality-assisted non-invasive decoder does not hold").
   Evidence: arXiv v1 Abstract and Sec. 6: "this is the first study on modality-assisted decoding for non-invasive speech BCIs". The JNE abstract (22(6), 066014, published 2025-11-25) says instead: "To our knowledge, this is the first study on multi-modality assisted decoding for non-invasive Chinese speech BCIs." The journal narrowed the claim to Chinese. The header, DOI and reference 1 present the journal article as the reviewed paper, so the reader is told that the journal's claim fails, and that is not shown. Against the narrowed claim, no prior non-invasive Chinese decoder with an alignment target is in the M02 population. The nearest is EEG2TEXT-CN (arXiv 2506.00854, about two weeks before the target, [concurrent]): Chinese EEG, text alignment by contrastive learning, silent reading. The same group's SACM (arXiv 2505.19652, sEEG-audio contrastive matching for Chinese, [concurrent]) is invasive.
   Fix: say "arXiv v1 claims ... (Abstract; Sec. 6); this fails against [4] [5]. The journal version narrows it to non-invasive Chinese speech BCIs, which holds against prior work; EEG2TEXT-CN [concurrent] aligns Chinese reading EEG to text." State that all numbers are from arXiv v1. Apply the same change to the Verdict, the M02 section, verdict.json and linkedin.txt.

2. **major — M04 "first non-invasive overt set" is contradicted by a prior EEG overt Mandarin decoder.**
   Text: "the first MEG and first non-invasive overt set among ten earlier Mandarin production decoders" (Verdict); "none is non-invasive and overt" (M04 Usual approach); "non-invasive overt 0" (Appendix); linkedin.txt "the first non-invasive overt set".
   Evidence: Li, M., Liao, S., Pun, S. H., Chen, F. "Effects of EEG analysis window location on classifying spoken Mandarin monosyllables." 11th IEEE/EMBS NER, 2023, pp. 1-4, doi:10.1109/NER52421.2023.10123748 (confirmed on Crossref and OpenAlex). It is cited in isca-li24ga-eeg2mel ref [6], and EEGAlign's related-work table lists it as "NER'23 CN Overt Riemannian feat. LDA EEG→tone/vowel". It is a scalp-EEG decoder of overtly spoken Mandarin monosyllables, first public April 2023, so it is a prior. It is not in the wiki, so the M04 population missed it. The M04 audit also lists no Mandarin prior as read (only Dash 2020 and Liu 2026).
   Fix: add it as an outside prior and name it. Population 11, non-invasive overt 1 (EEG), MEG 0. Reword to "the first MEG Mandarin production set; one earlier EEG study classified spoken Mandarin monosyllables [n]". Correct the Verdict, M04 section, Appendix, verdict.json and linkedin.txt. "First MEG" still stands, and so does `standard`.

3. **major — a later, nearer result with the same design is missing from the standing and from the M02 state of the art.**
   Text: "the nearest [later] non-invasive Mandarin figure is 69.93% for six overt verbs from EEG" (Verdict, standing.today). M02 **State of the art:** "41% identification of 3 s MEG segments ... during listening, 2023 [4]; no result exists on this paper's task."
   Evidence: EEGAlign (Zheng et al., arXiv 2607.25626, 28 July 2026, [later]; it is in the writer's own M04 later list). Scalp EEG during Mandarin reading aloud (ChineseEEG-2). It aligns jointly to text (BGE-M3) and audio (wav2vec 2.0) through contrastive learning, which is this paper's combination of text and speech features as targets. It reports "up to 82.37% Top-1 accuracy on Reading Aloud EEG ... out of 101 candidates", and its ablations report that the two alignment axes are complementary. That is a closer [later] anchor for overt non-invasive Mandarin with many classes than six verbs. It is also the M02 state of the art for this design today: a later, larger replication of the text-plus-speech idea in overt Mandarin. A listening-segment result from 2023 is not that.
   Fix: in the standing, name EEGAlign as the nearest [later] non-invasive overt Mandarin result. Give its conditions: EEG, sentences, 101-way closed set, chance about 0.99% <!--calc-->, a different dataset, not matched. Keep Liu 2026 as the word-level figure. In M02, write State of the art: "[later] 2026: joint text and wav2vec 2.0 alignment for overt Mandarin EEG, 82.37% top-1 among 101 sentences, with ablations reporting complementary gains". Add it to the references with the [later] label.

4. **major — the encoder-width confound is stated for all configurations but holds only for the headline one, and "Fig. 6 fits that reading" ignores counter-evidence in the paper.**
   Text: "in the released code the baseline is one EEGNet with 8 output maps and the alignment model two with 102 and 76" (Verdict). "the encoder has about 22 times the baseline's output maps<!--calc-->. Fig. 6 fits that reading" (M02).
   Evidence: in src/train.py the branch widths depend on the feature pair: Mel F2=12, wav2vec2 102, HuBERT 76, fastText 30, BERT 76. The two-branch total therefore ranges from 42 (fastText+Mel, about 5 times the baseline) to 178 (BERT+wav2vec2, about 22 times)<!--calc-->. Table 2 shows top-5 of 32.83% at width 42 and 33.81% at width 178. A fourfold difference in width moves top-5 by about one point<!--calc-->, so width is not shown to drive the gain either. The single-assistance runs in Fig. 6 have no released code path (train.py always builds both branches and has no switch for one modality), so their widths are unknown. The Mel branch alone is 12 maps against 8.
   Fix: keep the confound, which is real: the baseline is not width-matched, and the targets are fixed per word. Give the per-configuration widths (headline BERT+wav2vec2 178 vs 8; fastText+Mel 42 vs 8). Add that the near-equal results at widths 42 and 178 argue against width alone. Replace "Fig. 6 fits that reading" with the question already asked in "Questions for the authors". Recommend a width-matched baseline and fixed random per-word vectors (already in "What the field needs next").

5. **minor — M12: Dash 2020 is counted as "none stated" and also described as having "conceded" jaw artefact.**
   Text: "Dash et al. already conceded jaw-motion artifact [2]"; Appendix "none stated 12".
   Evidence: Dash 2020 recorded jaw motion with an air-bladder pressure sensor and recorded audio (Methods). In the Discussion it writes: "One may argue that the articulatory (jaw) motion artifact ... also contributed ... However, our previous study has suggested that MEG signals have more information than just jaw motion". That raises the objection and rebuts it; it is not a concession. Recording a jaw reference is more than "none stated". Six of the 12 "none stated" entries come from this one MEG group (isca-dash19, isca-dash20, megtrials, megphrases, neurovad, megsel).
   Fix: write "Dash et al. raised jaw-motion artefact and answered it with an earlier jaw-motion comparison [2]". Either reclassify Dash 2020 (jaw reference recorded, no test in this paper) or state in the Appendix why it stays under "none stated". Say how many of the 12 come from one group.

6. **minor — M12 state-of-the-art wording.**
   Text: "EMG alone reached 26.9% and around-ear EEG orthogonalized against EMG 24.5%, 2026 [9] ([later]): muscle alone matches the brain channel."
   Evidence: Inoue 2026: EMG-only 26.9%, cEEGrid-only 28.1%, EMG+cEEGrid 36.5%. The EMG-orthogonalized cEEGrid at 24.5% was "significantly lower" than cEEGrid-only. The like-for-like pair is EMG-only 26.9% against cEEGrid-only 28.1%. Around-ear EEG is not a "brain channel" free of muscle.
   Fix: "EMG alone (26.9%) nearly matched around-ear EEG alone (28.1%) on 64 mouthed words, and orthogonalizing the EEG against EMG lowered it to 24.5%".

7. **minor — participants are not all adults.**
   Text: M13 "Offline; 9 healthy adults" (table, slots.json M13, plan.json).
   Evidence: Sec. 3.1: "All nine subjects (7m/2f, 12-60 years old)".
   Fix: "Offline; nine healthy participants aged 12-60".

8. **minor — the M02 population is bounded by a contrastive-loss pattern, and a known prior combining speech and text features is outside it.**
   Text: "None of the five earlier studies uses text and speech features together as targets of a closed-set classifier (Appendix)".
   Evidence: the full-text pattern requires contrastive/InfoNCE/CLIP/triplet near a model name. The inclusion rule also admits "distribution-matching or similar" losses, which this pattern cannot match. Wang, B. et al., "Self-supervised speech representation and contextual text embedding for match-mismatch classification with EEG recording", ICASSP 2024 Workshops, pp. 111-112, uses speech SSL features and text embeddings together for EEG (closed-set match-mismatch). EEGAlign cites it as the prior showing the two are complementary. It is not in the population.
   Fix: name it as an outside prior. It is not a training-only target, since the stimulus features are inputs at test time, but it shows the speech-plus-text combination was not new. Keep the bounded sentence and add the limits of the pattern to the Appendix.

9. **minor — the same group's concurrent alignment design is not named.**
   Evidence: SACM (Wang, Jia, Shen, ..., Hu, Wu; arXiv 2505.19652, May 2025) shares the target's first two authors and its senior authors. It does sEEG-audio contrastive matching for Chinese speech decoding. The M04 audit lists it as [concurrent], but the review does not mention it. The rules require same-group designs to be counted.
   Fix: one sentence in M02 or M04: "The same group's SACM [concurrent] aligns sEEG with audio for Chinese speech; it is invasive and outside the M02 population."

10. **minor — the authors' planned next step is misreported.**
    Text: "a silent or imagined condition on the same 48 words, which the authors plan (Sec. 6)".
    Evidence: Sec. 6 says "Our future work will explore more challenging silent reading paradigms and more complex sentence decoding tasks." It mentions neither imagery nor the same words.
    Fix: "a silent-reading condition, which the authors plan (Sec. 6); recording it on the same 48 words would remove the articulation confound".

11. **minor — state-of-the-art lines lack chance levels.**
    Text: M04 State of the art "69.93% for six overt verbs ... 96% for five spoken phrases".
    Evidence: the rules require chance and the deciding conditions. Chance is 16.7% for six classes and 20% for five<!--calc-->. Dash's 96% is "up to" (SST-CNN, 96.65 ± 2.88%).
    Fix: add the chance levels and "up to".

12. **minor — reference 1 is incomplete.**
    Evidence: OpenAlex gives JNE 22(6), article 066014, published 2025-11-25.
    Fix: add "066014" to the reference and the .bib.

13. **minor — wrong-DOI link in reference 2.**
    Evidence: the second wiki link for Dash 2020, doi-10.3389-fnhum.2020.00290, registers DOI 10.3389/fnhum.2020.00290. The article is 10.3389/fnins.2020.00290, which the reference states correctly.
    Fix: drop that link and keep pmc-7154084-megphrases.

14. **minor — process note in JSON.**
    Text: extra.json verification_status.open_items "Figure-only content (Figs. 4, 5, 7) was not used for numbers; Fig. 6 values are the printed value labels."
    Fix: remove it, or reduce it to the code-commit provenance sentence.

15. **minor — M04 `standard` needs its one-line reason under rule 7.**
    Text: "overt closed-set reading under MEG follows [2]. Verdict: standard."
    Evidence: rule 7 allows `ahead` for a first demonstration. With finding 2 applied, "first MEG Mandarin production set" is a first in language and sensor combined, not a new design. `standard` is defensible.
    Fix: say so explicitly: "first in language only; the design (overt cued reading, closed set, MEG) is Dash 2020's, so standard".

Count: 15 findings (4 major, 11 minor).
