# GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition

Lee, J., Lee, J., Lee, K. · Interspeech 2026 · 2026 · [doi:10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938)

## Verdict

At publication GETS [[1]](#ref-1) set the best synthesis result on the Gaddy and Klein silent-EMG test set, 11.89% WER (Whisper-medium) against 25.74% for Gaddy and Klein 2021 [[2]](#ref-2) in its Table 1, and it remains the best today; the [concurrent] TAP-ETS [[3]](#ref-3) reaches 19.77% with the same recognizer's text. The gain comes from one changed component, decoding: a diffusion generator steered at inference toward text from a separate silent-speech recognizer, ahead as a first for EMG (Appendix) and a transfer of LipVoicer [[4]](#ref-4) from video. EMG-to-acoustics mapping did not improve: without the text guide the generator scores 32.78% (Table 4), worse than the 2021 model. The speech is less intelligible than the guide text, which the paper puts at 8.93% WER (§3.3), so the intelligibility comes from the recognizer, MONA-LISA [[5]](#ref-5). With no text-to-speech baseline, the claimed fusion distinct from text-to-speech is unsupported on intelligibility, and its prosody evidence comes from voiced EMG (§5.2).

## Against the field, component by component

### M06 Decoding: recognizer text steering an EMG-conditioned diffusion generator

**Usual approach:** 24 of 25 earlier surface-EMG synthesis systems use no text at inference (Appendix); they map EMG to spectral features, units or articulatory features, as in [[2]](#ref-2) and Diff-ETS [[6]](#ref-6). The exception cascaded EMG phoneme recognition into a synthesiser [[7]](#ref-7), [[8]](#ref-8). GETS adds, at inference only, a gradient from a frozen recognizer that pulls its EMG-conditioned DiffWave output toward the predicted text (§3.2).

**State of the art:** GETS itself (2026), 11.89%. The [concurrent] TAP-ETS feeds the same text as time-aligned phonemes, 19.77% [[3]](#ref-3); diffusion with no text input reached 32.1% in 2024 [[6]](#ref-6).

The design is LipVoicer's, video-conditioned diffusion guided by lip-reader text through an ASR classifier [[4]](#ref-4), which the authors credit (§3.2). Their claim to be first for EMG (§1) holds against the 25 earlier systems (Appendix). The 13.85-point lead over the 2021 model<!--calc--> is over ten times the seed spread of about 1% the first author reports on this test set in a [concurrent] paper [[9]](#ref-9). Verdict: ahead, by design and by result. With the guide off the generator scores 32.78% (Table 4), beside Diff-ETS: the gain is text brought into the waveform, not better EMG decoding.

### M07 Language model: LLM-refined recognizer output as the guide

**Usual approach:** the 24 earlier systems without use-time text have no language model at inference (Appendix); GETS adopts MONA-LISA, the 2024 recognizer with LLM rescoring [[5]](#ref-5), as is (§3.3).

**State of the art:** text from silent EMG on this test set: 12.2% WER for MONA-LISA's validation-selected system (2024), 22.2% without the LLM step [[5]](#ref-5).

The paper's 8.93% (§3.3) matches no silent-EMG figure in MONA-LISA, whose other variants score 9.2%, 8.0% and 9.1% (App. A.3); 8.9% is its intracortical Brain-to-Text result. MONA-LISA warns that the tuned LLM step does "not generalize well from ensemble-to-ensemble" (App. A.3), and TAP-ETS measured 12.70% for the same recognizer [[3]](#ref-3). Verdict: standard, but it sets the ceiling: GETS's speech lands 2.96 points above its guide text<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Vocalized and silent recordings of book sentences (one speaker) | Recorded articulation | – | standard |
| M02 Training-only supervision | Voiced audio transferred to silent EMG by feature-space DTW | Voiced-audio targets transferred by DTW | – | standard |
| M03 Training and adaptation | One speaker; encoder initialized from Gaddy and Klein 2021 | Per-speaker training | – | standard |
| M04 Use-time action | Silent articulation | Silent articulation | – | standard |
| M05 Sensors | 8-channel monopolar facial EMG, 800 Hz | Facial sEMG montage | – | standard |
| M06 Processing and decoding | EMG-conditioned DiffWave generator steered by recognizer text through ASR classifier guidance | No use-time text: EMG to spectral, unit or articulatory features (24) | 11.89% WER, silent EMG, Whisper-medium [[1]](#ref-1); [concurrent] 19.77% [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | MONA-LISA recognizer with LLM refinement as the guide | No language model at inference | 12.2% text WER, silent EMG, validation-selected [[5]](#ref-5) | standard |
| M08 Output | One voice, pretrained HiFi-GAN | One output voice | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Gaddy benchmark transcripts and test split | Benchmark transcripts | – | standard |
| M12 Evaluation | ASR WER (Whisper-medium, DeepSpeech), one model, baselines partly quoted; prosody on voiced EMG | Benchmark WER, one run | – | standard |
| M13 Device and cost | Laboratory recordings, offline inference | Offline lab study | – | standard |

## Where the claims outrun the evidence

- GETS is set apart from "conventional text-to-speech mapping" (§1) without a text-to-speech run on the guide text (Tables 1-4); any such system losing under 2.96 points of WER would beat GETS<!--calc-->.
- With ω1 = 0, Eq. 5 returns the plain EMG-conditioned prediction, so the (0, 1.5) rows of Tables 2 and 4 remove amplification, not the EMG; "the necessity of raw EMG signal conditioning" (§5.3) is not tested, as no null-condition run is reported.
- Prosody is measured on voiced EMG, as the authors state (§5.2). There GETS trails Gaddy and Klein on word onsets (37.54 against 30.14 ms, Table 2) and energy (0.437 against 0.285, Table 3), the latter conceded (§5.2.2).
- "High-fidelity, naturalistic" (Abstract) rests on no listening test (§5).
- The source of the 25.74% baseline is not stated; the group's [concurrent] papers score the same model at 25.12% [[3]](#ref-3) and 26.75% [[9]](#ref-9).

## What the field needs next

- M06: a text-to-speech run on the guide text and a null-condition guided run, scored on silent EMG for WER and timing.
- M07: guide ablation as LipVoicer did [[4]](#ref-4): ground-truth text, the recognizer without the LLM step, and the 12.2% system.
- M12: timing measures on silent EMG and a listening test.

## Questions for the authors

- Which MONA-LISA ensemble and LLM tuning produced the guide, and on which utterances was 8.93% measured?
- Were the Table 1 Whisper baselines re-run or copied, and how many test utterances were scored?
- Does ω1 = 0 denote the conditional prediction of Eq. 5 or the null condition?
- How many training runs per system, with which seeds?

## Appendix: literature search

- M06 recognizer-text-guidance-emg-to-speech (new topic table). Inclusion rule: surface-EMG speech synthesis systems first public before 2026-03 (target first public 2026-09; concurrent 2026-03 to 2027-03), classified by whether text predicted from the EMG is used at inference: none, recognition-then-synthesis cascade, or recognizer text guiding an EMG-conditioned generator; recognition-only, speech-to-EMG, auxiliary-EMG, non-EMG and review studies excluded; versions once; EMG systems the target cites added. Slot-filled 7,345 unique studies; keyword matches 54 unique studies, every one given an include or exclude decision. Population: 25 earlier systems (20 in the collection<!--calc-->, two known by DOI only, Bu et al. 2005 [[7]](#ref-7), and two cited by the target as its references 6 and 10 with no source text); the target's reference 9 is excluded as date unresolved. Design counts (confirmed): no use-time text 24, recognition-then-synthesis cascade 1, recognizer text guiding an EMG-conditioned generator 0. Keyword matches for classifier or ASR guidance in the main text: 2 of 54 candidates, the target and the 2026 dissertation (a reference to Guided-TTS only). Cross-signal priors: LipVoicer [[4]](#ref-4) (video, 2023) and Cao et al. [[10]](#ref-10) (EMA, recognition-and-synthesis, 2021). Concurrent EMG speech studies: TAP-ETS [[3]](#ref-3) (same recognizer text), [[9]](#ref-9) and five others without use-time text. Known-item recall 1.0 (5 of 5 EMG synthesis systems the target cites that are in the collection). Read in full: [[4]](#ref-4), [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5), [[10]](#ref-10), [[8]](#ref-8), [[3]](#ref-3), [[9]](#ref-9), target.
- M07: no topic table; the language-model count is the same 25-system population.

## References

Numbered by first citation. BibTeX in the same order and keys: [gets-guiding-emg-to-speech-synthesis-via-silent-speech-recognition.bib](gets-guiding-emg-to-speech-synthesis-via-silent-speech-recognition.bib).

1. <a id="ref-1"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Proc. Interspeech 2026*, 2026, 5414–5418. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). Target. [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
2. <a id="ref-2"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. ACL-IJCNLP 2021 (Short Papers)*, 2021, 175–181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
3. <a id="ref-3"></a>Han, D., Hwang, I., Lee, J., Lee, J., Lee, K. “TAP-ETS: Time Aligned Phoneme Guiding for EMG-to-Speech Synthesis.” *Proc. Interspeech 2026*, 2026, 3610–3614. doi:[10.21437/Interspeech.2026-3485](https://doi.org/10.21437/Interspeech.2026-3485). [concurrent] [wiki: isca-han26f-tapets](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-han26f-tapets/article.md)
4. <a id="ref-4"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR 2024)*, 2024. doi:[10.48550/arXiv.2306.03258](https://doi.org/10.48550/arXiv.2306.03258). arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
5. <a id="ref-5"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
6. <a id="ref-6"></a>Ren, Z., Scheck, K., Hou, Q., van Gogh, S., Wand, M., Schultz, T. “Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion.” *Proc. IEEE EMBC 2024*, 2024, 1–4. doi:[10.1109/EMBC53108.2024.10781553](https://doi.org/10.1109/EMBC53108.2024.10781553). arXiv:[2405.08021](https://arxiv.org/abs/2405.08021). [wiki: arxiv-2405.08021](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.08021/article.md)
7. <a id="ref-7"></a>Bu, N., Tsuji, T., Arita, J., Ohga, M. “Phoneme Classification for Speech Synthesiser using Differential EMG Signals between Muscles.” *Proc. IEEE EMBS 27th Annual Conference*, 2005, 5962–5966. doi:[10.1109/IEMBS.2005.1615849](https://doi.org/10.1109/IEMBS.2005.1615849).
8. <a id="ref-8"></a>Scheck, K. “Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control.” *University of Bremen (dissertation)*, 2026. doi:[10.26092/elib/5498](https://doi.org/10.26092/elib/5498). [wiki: doi-10.26092-elib.5498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.26092-elib.5498/article.md)
9. <a id="ref-9"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. Interspeech 2026*, 2026, 5419–5423. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). [concurrent] [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)
10. <a id="ref-10"></a>Cao, B., Sebkhi, N., Bhavsar, A., Inan, O. T., Samlan, R., Mau, T., et al. “Investigating Speech Reconstruction for Laryngectomees for Silent Speech Interfaces.” *Proc. Interspeech 2021*, 2021, 651–655. doi:[10.21437/Interspeech.2021-1842](https://doi.org/10.21437/Interspeech.2021-1842). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/investigating-speech-reconstruction-for-laryngectomees-for-silent-speech-interfaces) [wiki: isca-cao21-laryngectomy](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao21-laryngectomy/article.md)
