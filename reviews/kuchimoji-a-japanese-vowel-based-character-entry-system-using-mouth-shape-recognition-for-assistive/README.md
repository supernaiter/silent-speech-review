# KUCHIMOJI: A Japanese Vowel-Based Character Entry System Using Mouth Shape Recognition for Assistive Communication

Daisuke Takeuchi, Haibo Zhang, Kazuyuki Itoh, Takeshi Saitoh. Electronics 15(12), 2677, 2026. [doi:10.3390/electronics15122677](https://doi.org/10.3390/electronics15122677)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 500 vowel sequences per participant, five sessions | Per-user recordings |  | ● Standard (Ten healthy participants in their 20s; same 500 sequences fo) |
| M02 Teacher signal | Frame labels, six classes | Class labels |  | ● Standard (No audio or text supervision.) |
| M03 Train / calibrate | Pretrained MobileNetV2 fine-tuned per participant | Per-user training |  | ● Standard (Participant-dependent only; one fixed seed.) |
| M04 Use-time act | Vowels formed between closed-lip pauses | Articulation stated |  | ✕ Not reported (Whether vowels were voiced or mouthed silently is not stated) |
| M05 Sensing | Laptop RGB camera | Single camera |  | ● Standard (No special hardware.) |
| M06 Decoding | Lip crop, six-class frame classifier | Per-user small-class classifier |  | ● Standard (Six-class scheme used by the group in 2016; five-vowel mean recall 83.9%.) |
| M07 Runtime aids | None (closed set) | None in a closed set |  | – Not applicable (Kana–kanji conversion not implemented.) |
| M08 Output | 84 kana and symbols, read aloud | Characters or messages |  | ● Standard (Microsoft Speech API voices the text.) |
| M09 Confirmation | Vowel by dwell threshold, then row scan or key | Whole unit decoded, 4 of 8 prior | 4 of 8 | ● Standard (Vowel-plus-selection split used by 3 of 8 earlier systems, all Japanese.) |
| M10 Correction | Delete entry; user reshapes mouth | Delete or re-entry |  | ● Standard (Number of vowel re-tries during entry not reported.) |
| M11 Eval reference | Prompted vowels and five sentences | Prompted text |  | ● Standard (Frame labels set by visual inspection.) |
| M12 Evaluation | Frame accuracy; speed and miss-entry rate, ten users | Per-user accuracy and rate |  | ● Standard (No spread or test for mode differences; Sec. 5.2 text and Ta) |
| M13 Hardware & limits | General-purpose laptop; healthy users only | Laboratory prototype |  | ● Standard (Patients, caregivers and long-term use not tested (authors' ) |

</details>

## Verdict

The keypad mode, which takes the vowel from the mouth shape and the consonant row from a key (Sec. 4.3, Fig. 6), enters 11.35 kana per minute [[1]](#ref-1), below the roughly 36 to 57 kana per minute that MouthType plotted for the same mouth-vowel-plus-key scheme in 2004, read from its Fig. 5 for one author-subject [[2]](#ref-2); the fully hands-free mode (3.86 kana per minute, 2.96% miss-entry rate, ten participants) has no earlier matched result, and none has appeared since. The changed component, the entry design (M09), is standard: a mouth-shaped vowel completed by a separate selection is the scheme of MouthType [[2]](#ref-2) and of the same group's 2016 vowel-sequence entry [[3]](#ref-3), which the paper does not cite. The decoder (M06) is a standard per-user classifier, and the six-class vowel-plus-closed-lip scheme was already the group's in 2016 [[3]](#ref-3); its 91.2% is frame accuracy with 61% of frames in the closed-lip class, and the unweighted mean recall over the five vowels is 83.9% (Table 3)<!--calc-->. The error-rate ranking of the modes rests on gaps of about one error per sentence set (Table 5)<!--calc-->.

## Against the field, component by component

### M09 Presentation and commit: vowel by mouth shape, character by scan or key

**Usual approach:** of 8 earlier articulation-driven entry systems (Appendix), 4 decode the whole unit (a phrase [[4]](#ref-4), a sentence [[5]](#ref-5), spelled letters [[6]](#ref-6) or one of eight letters [[7]](#ref-7)), 3 take a vowel or vowel string from the mouth and complete it by another channel, all Japanese [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), and 1 codes characters as mouth opening and closing in Morse [[8]](#ref-8). For Japanese the split was an established design (Appendix). KUCHIMOJI decodes only the vowel and completes the character by scanning that row with an eyelid, mouth, head or button signal, or by keypad (Sec. 4.1, 4.4).

**State of the art:** for mouth vowel plus key, MouthType (2004) plotted about 36 to 57 kana per minute over ten sessions, one author-subject (Fig. 5) [[2]](#ref-2); Mode C is 3 to 5 times slower<!--calc-->, with ten novices over three trials, so the gap is partly practice. Hands-free, SilentSpeller (2022) reaches 37 words per minute at 87% accuracy in English [[6]](#ref-6), about 24 times Mode A<!--calc-->, a distant reference only.

The same group's 2016 system used six mouth shapes, five vowels and closed lips, to enter vowel-sequence words and then select the intended word [[3]](#ref-3); a 2008 same-group system entered characters "using an oral shape and a simple head motion" (Sec. 1) [[4]](#ref-4), probably the same split<!--calc-->. The target cites MouthType only as needing "fine finger movements" (Sec. 2.2), yet its keypad mode is MouthType's scheme. Verdict: standard; the aim to "overcome the low input speed" of earlier work (Sec. 6) is untested, as the authors concede (Sec. 6).

### M06 Decoder: per-user six-class mouth-shape classifier

**Usual approach:** Japanese vowel lip-reading has been speaker-dependent and small-class since a two-subject study of five vowels from three lip measures [[9]](#ref-9). The paper fine-tunes a pretrained MobileNetV2 per participant on a lip crop, adding closed lips as a sixth class.

**State of the art:** no shared benchmark exists as of 2026; the 91.2% uses a sound cross-session split (Sec. 5.1) but is frame-level, unlike the token-level 76 to 91% of [[9]](#ref-9) (1990).

The authors label the result frame-level (Sec. 5.1.2) and note that closed-lip frames dominate (Sec. 5.1); those frames are 61% of Table 1, and "u" reaches 74.7% with 15.5% lost to closed lips (Table 3)<!--calc-->. Since users reshape the mouth while watching the probabilities (Sec. 5.1.2), repeated vowel selections in entry matter more, and are not reported; no baseline, not even the group's CNN plus Spatial-GCN (Sec. 3.1), is run. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 500 vowel sequences per participant, five sessions | Per-user recordings | – | standard |
| M02 Training-only supervision | Frame labels, six classes | Class labels | – | standard |
| M03 Training and adaptation | Pretrained MobileNetV2 fine-tuned per participant | Per-user training | – | standard |
| M04 Use-time action | Vowels formed between closed-lip pauses | Articulation stated | – | not reported |
| M05 Sensors | Laptop RGB camera | Single camera | – | standard |
| M06 Processing and decoding | Lip crop, six-class frame classifier | Per-user small-class classifier | – | standard |
| M07 Lexicon and LM | None (closed set) | None in a closed set | – | not applicable |
| M08 Output | 84 kana and symbols, read aloud | Characters or messages | – | standard |
| M09 Confirmation | Vowel by dwell threshold, then row scan or key | Whole unit decoded, 4 of 8 prior (4) | About 36-57 kana/min, mouth vowel plus key, one author-subject (Fig. 5) [[2]](#ref-2) (2004) | standard |
| M10 Correction | Delete entry; user reshapes mouth | Delete or re-entry | – | standard |
| M11 Reference construction | Prompted vowels and five sentences | Prompted text | – | standard |
| M12 Evaluation | Frame accuracy; speed and miss-entry rate, ten users | Per-user accuracy and rate | – | standard |
| M13 Device and cost | General-purpose laptop; healthy users only | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- Sec. 5.2 gives pooled miss-entry rates (7 of 37, 2 of 32 and 2 of 32 operations: 18.9%, 6.25%, 6.25%) and Table 4b per-participant means (17.8%, 5.57%, 5.57%) without saying so; with 5 to 7 operations per participant, one error moves a cell by 14 to 17 points<!--calc-->.
- Mode A's lower error is read as "more deliberate, careful operation" (Sec. 5.3), but its 1.96-point lead over Mode B is about one erroneous operation on the 47-character set<!--calc-->, Mode B alone spans 0 to 9.03% across participants (Table 5), no spread or test is given, and Mode A thresholds were tuned per participant; the authors themselves flag self-selection bias (Sec. 5.3).
- All modes share the vowel-selection state (Sec. 4.3) and the key-mode screen shows the class bar graph (Sec. 5.1.2, Fig. 6), so the abstract's "key-based direct input" is the 2004 scheme.
- Participants were told to "pronounce" each vowel, and whether aloud is not stated (Sec. 5.1); the authors call clinical benefits "hypothetical" (Sec. 6).

## What the field needs next

- M09: the same participants on MouthType-style key entry and on a plain kana-table scan without the vowel step, to measure what vowel recognition buys.
- M06 and M12: vowel-selection retries and time per selection, with spread.
- M04 and M13: silent mouthing by people with ALS.

## Questions for the authors

- In Mode C, how do the keypad keys map to the row once the vowel is fixed?
- Were vowels voiced during recording and entry?
- Is the Table 5 miss-entry rate pooled over operations or a per-participant mean?
- How many vowel selections had to be repeated, and with which thresholds?
- How do the 2008 and 2016 same-group systems compare in design and speed?

## Appendix: literature search

Target first public 2026-06 (Electronics, published 17 June 2026; no preprint); prior means first public before 2025-12, [concurrent] 2025-12 to 2026-12. One population, versions merged by title.

- M09, mouth-driven-character-entry. Inclusion rule: interactive entry systems whose output is text or a chosen message and whose input is articulation (mouth or lip shape or motion on video or radio, tongue contact, articulatory EMG or skin vibration), evaluated as an entry system or a letter-level recognizer built for entry. Neural and brain-computer-interface spellers, eye-movement input, cued speech and sign language, command-only interaction, acoustic or whispered input, synthesis, perception studies and reviews are excluded. Counts: slot-filled 82 unique studies; 79 unique studies by keyword matches in the structured records and 31 records by keyword matches in the main text only; 6 records added for cited works and the decoder comparison; 122 candidate records, all decided. Population: 8 prior systems, 4 in the collection and 4 known from reference lists and a same-group search: whole unit decoded 4 of 8; vowel or vowel string completed by another channel 3 of 8 ([[2]](#ref-2), [[3]](#ref-3), the 2008 system reported in [[4]](#ref-4)); mouth open-close Morse code 1 of 8 ([[8]](#ref-8), design as described in the target's Sec. 2.2); [concurrent] 1 [[10]](#ref-10). Usual design: whole unit decoded, 4 of 8 (confirmed). State of the art: mouth vowel plus key, [[2]](#ref-2), about 36 to 57 kana per minute (Fig. 5); hands-free, [[6]](#ref-6), 37 words per minute. Known-item recall 1.0 (3 known items). Read in full: [[4]](#ref-4), [[6]](#ref-6), [[2]](#ref-2).
- M06, decoder: compared with [[9]](#ref-9) (read) and the same-group six-class scheme of [[3]](#ref-3); no separate tally.
- Same-group priors: [[4]](#ref-4); the 2008 IEICE technical report it cites; [[3]](#ref-3); the earlier CNN plus Spatial-GCN named in Sec. 3.1 of the target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Takeuchi, D., Zhang, H., Itoh, K., Saitoh, T. “KUCHIMOJI: A Japanese Vowel-Based Character Entry System Using Mouth Shape Recognition for Assistive Communication.” *Electronics*, 2026, 15(12), 2677. doi:[10.3390/electronics15122677](https://doi.org/10.3390/electronics15122677). [wiki: doi-10.3390-electronics15122677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-electronics15122677/article.md)
2. <a id="ref-2"></a>Lyons, M. J., Chan, C., Tetsutani, N. “MouthType: Text Entry by Hand and Mouth.” *CHI '04 Extended Abstracts on Human Factors in Computing Systems*, 2004, 1383-1386. doi:[10.1145/985921.986070](https://doi.org/10.1145/985921.986070).
3. <a id="ref-3"></a>Kubokawa, M., Saitoh, T. “Japanese Text Input System Using Mouth Shape Patterns and Vowel-Sequence Words.” *Proc. 2016 Joint Conference of Electrical, Electronics and Information Engineers in Kyushu (in Japanese)*, 2016, 11-2P-06. doi:[10.11527/jceeek.2016.0_437](https://doi.org/10.11527/jceeek.2016.0_437). Title translated from Japanese
4. <a id="ref-4"></a>Saitoh, T. “Development of Communication Support System using Lip Reading.” *Proc. Auditory-Visual Speech Processing (AVSP 2011)*, 2011, 117-122. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
5. <a id="ref-5"></a>Pandey, L., Arif, A. S. “LipType: A Silent Speech Recognizer Augmented with an Independent Repair Model.” *Proc. CHI Conference on Human Factors in Computing Systems (CHI '21)*, 2021, 1-19. doi:[10.1145/3411764.3445565](https://doi.org/10.1145/3411764.3445565). [wiki: doi-10.1145-3411764.3445565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3411764.3445565/article.md)
6. <a id="ref-6"></a>Kimura, N., Gemicioglu, T., Womack, J., Li, R., Zhao, Y., Bedri, A., et al. “SilentSpeller: Towards Mobile, Hands-Free, Silent Speech Text Entry Using Electropalatography.” *Proc. CHI Conference on Human Factors in Computing Systems (CHI '22)*, 2022, 1-19. doi:[10.1145/3491102.3502015](https://doi.org/10.1145/3491102.3502015). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentspeller) [wiki: doi-10.1145-3491102.3502015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3491102.3502015/article.md)
7. <a id="ref-7"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors) [wiki: doi-10.3390-s25082624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082624/article.md) [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md)
8. <a id="ref-8"></a>Wu, C., Yen, C., Chen, Y., Chen, S., Tai, C. “Fuzzy-controlled Image Morse Code Input System.” *Sensors and Materials*, 2022, 34, 1133-1152. doi:[10.18494/SAM3487](https://doi.org/10.18494/SAM3487).
9. <a id="ref-9"></a>Watanabe, T., Kohda, M. “Lip-Reading of Japanese Vowels Using Neural Networks.” *Proc. First International Conference on Spoken Language Processing (ICSLP 90)*, 1990, 1373-1376. doi:[10.21437/ICSLP.1990-207](https://doi.org/10.21437/ICSLP.1990-207). [wiki: isca-watanabe90_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-watanabe90_icslp/article.md)
10. <a id="ref-10"></a>Tian, Y., Du, H., Gu, C., Zhang, J., Wang, S., Zhou, H., et al. “Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2601.18177](https://doi.org/10.48550/arXiv.2601.18177). arXiv:[2601.18177](https://arxiv.org/abs/2601.18177). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-siri-contactless-open-sentence-silent-speech-with-wi-fi-backscatter) [wiki: arxiv-2601-18177-lipsiri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601-18177-lipsiri/article.md) [wiki: arxiv-2601.18177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.18177/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M09/mouth-driven-character-entry.csv`](../../components/M09/mouth-driven-character-entry.csv): M09 topic "mouth-driven-character-entry", every candidate paper with its decision (82 slot-filled, 79 pattern match, usual design in 4, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
