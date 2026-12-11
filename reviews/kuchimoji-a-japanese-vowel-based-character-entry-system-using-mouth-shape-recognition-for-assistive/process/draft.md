# KUCHIMOJI: A Japanese Vowel-Based Character Entry System Using Mouth Shape Recognition for Assistive Communication

Daisuke Takeuchi, Haibo Zhang, Kazuyuki Itoh, Takeshi Saitoh. Electronics 15(12), 2677, 2026. [doi:10.3390/electronics15122677](https://doi.org/10.3390/electronics15122677)

## Verdict

No earlier result shares this paper's measure: its hands-free mode enters 3.86 kana per minute at a 2.96% miss-entry rate over ten participants [[1]](#ref-1), where the closest earlier Japanese mouth-vowel system plotted speed for one subject at 8.7% errors with a keypad [[2]](#ref-2) and English silent spelling had reached 37 words per minute at 87% accuracy [[3]](#ref-3); it is still the only such figure. The changed component, the entry design (M09), is standard: a mouth-shaped vowel plus a separately chosen consonant row is the scheme of MouthType in 2004 [[2]](#ref-2) and of the corresponding author's own 2008 entry by oral shape and head motion [[4]](#ref-4), which the paper does not cite. The decoder (M06) is a standard per-user classifier whose 91.2% is frame accuracy with 61% of frames in the closed-lip class; the five vowels average 83.9%<!--calc-->. The mode ranking rests on gaps of about one error per sentence set (Table 5)<!--calc-->.

## Against the field, component by component

### M09 Presentation and commit: vowel by mouth shape, character by scan or key

**Usual approach:** all 4 earlier articulation-driven entry systems in the Appendix population decode the whole unit: a phrase [[4]](#ref-4), a sentence [[5]](#ref-5), spelled letters matched to a dictionary [[3]](#ref-3) or one of eight letters [[6]](#ref-6). KUCHIMOJI decodes only the vowel and completes the character by scanning that row with an eyelid, mouth, head or button signal, or by keypad (Sec. 4.1, 4.4).

**State of the art:** the fastest hands-free articulation-driven entry is SilentSpeller (2022), 37 words per minute at 87% accuracy for seven participants [[3]](#ref-3). Counting a kana as two letters and a word as five, Mode A is about 24 times slower<!--calc-->; language, unit, dictionary and sensor differ, so this is distance, not a matched comparison.

The split design predates the paper. MouthType maps mouth area and aspect ratio to the five hiragana vowels while the consonant row is pressed on a numeric keypad [[2]](#ref-2). A 2011 paper by the corresponding author reports a 2008 system in which "a user can input the characters using an oral shape and a simple head motion", and confirms a recognized phrase with a held mouth shape, naming blinking, face direction and a button as alternatives (Sec. 1, 3.5) [[4]](#ref-4): the signal set of Modes A and B. The target cites MouthType only as needing "fine finger movements" (Sec. 2.2), yet its keypad mode is its fastest. Verdict: standard; the contribution is integration and a ten-participant timing, and the aim to "overcome the low input speed" of earlier work (Sec. 6) is untested, as the authors concede (Sec. 6).

### M06 Decoder: per-user six-class mouth-shape classifier

**Usual approach:** Japanese vowel lip-reading has been speaker-dependent and small-class since a two-subject study of five vowels from three lip measures [[7]](#ref-7). The paper fine-tunes a pretrained MobileNetV2 per participant on a lip crop, adding closed lips as a sixth class.

**State of the art:** no shared benchmark exists as of 2026; the 91.2% uses a sound cross-session split (Sec. 5.1) but is frame-level, unlike the token-level 76 to 91% of [[7]](#ref-7) (1990).

The headline flatters the vowels: closed-lip frames are 61% of Table 1, the per-class mean is 85.9%, and "u" reaches 74.7% with 15.5% lost to closed lips (Table 3)<!--calc-->. Since users reshape the mouth while watching class probabilities (Sec. 5.1.2), the relevant measure is repeated vowel selections in entry, which is not reported; no baseline, not even the group's earlier CNN plus Spatial-GCN (Sec. 3.1), is run. Verdict: standard.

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
| M09 Confirmation | Vowel by dwell threshold, then row scan or key | Whole unit decoded; of 4 prior (4) | 37 wpm, silent spelling, palate sensor [[3]](#ref-3) (2022) | standard |
| M10 Correction | Delete entry; user reshapes mouth | Delete or re-entry | – | standard |
| M11 Reference construction | Prompted vowels and five sentences | Prompted text | – | standard |
| M12 Evaluation | Frame accuracy; speed and miss-entry rate, ten users | Per-user accuracy and rate | – | standard |
| M13 Device and cost | General-purpose laptop; healthy users only | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- Sec. 5.2 states miss-entry rates of 18.9%, 6.25% and 6.25% for eyelid, mouth and head; Table 4b gives 17.8%, 5.57% and 5.57%, which match its cells. Cells of 16.7% and 28.6% are one error in six operations and two in seven<!--calc-->.
- Mode A's lower error is read as "more deliberate, careful operation" (Sec. 5.3), but its 1.96-point lead over Mode B is about one erroneous operation on the 47-character set<!--calc-->, Mode B alone spans 0 to 9.03% across participants (Table 5), no spread or test is given, and Mode A thresholds were tuned per participant; the authors themselves flag self-selection bias (Sec. 5.3).
- Sec. 4.1 says mouth recognition runs in every mode; Sec. 4.3 says key-mode characters are "selected directly from a numeric keypad". If so, 11.35 characters per minute measures a keypad.
- Participants were told to "pronounce" each vowel, and whether aloud is not stated (Sec. 5.1); the authors call clinical benefits "hypothetical" (Sec. 6).

## What the field needs next

- M09: the same participants on MouthType-style key entry and on a plain kana-table scan without the vowel step, to measure what vowel recognition buys.
- M06 and M12: vowel-selection errors, retries and time per selection during entry, with per-participant spread.
- M04 and M13: silent mouthing by people with ALS, where "u" against closed lips will fail first.

## Questions for the authors

- In Mode C, does the mouth give the vowel and the key the consonant row, or does the key select the character alone?
- Were vowels voiced during recording and entry?
- Which miss-entry values, Sec. 5.2 or Table 4b, are correct?
- How many vowel selections had to be repeated, and with which thresholds?
- How does the system differ from the 2008 oral-shape and head-motion system, and how do their speeds compare?

## Appendix: literature search

Target first public 2026-06 (Electronics, published 17 June 2026; no preprint); prior means first public before 2025-12, [concurrent] 2025-12 to 2026-12. One population, versions merged by title.

- M09, mouth-driven-character-entry. Inclusion rule: interactive entry systems whose output is text or a chosen message and whose input is articulation (mouth or lip shape or motion on video or radio, tongue contact, articulatory EMG or skin vibration), evaluated as an entry system or a letter-level recognizer built for entry. Neural and brain-computer-interface spellers, eye-movement input, cued speech and sign language, command-only interaction, acoustic or whispered input, synthesis, perception studies and reviews are excluded. Counts: slot-filled 82 unique studies; 79 unique studies by keyword matches in the structured records and 31 records by keyword matches in the main text only; 6 records added for cited works and the decoder comparison; 122 candidate records, all decided. Population: 4 prior unique studies; whole unit decoded from articulation 4 of 4, vowel completed by another channel 0 of 4; [concurrent] 1 [[8]](#ref-8). Outside the collection, the reference lists add two earlier split-design systems: [[2]](#ref-2) and the 2008 same-group system reported in [[4]](#ref-4). Usual design: whole unit decoded, 4 of 4 (confirmed). State of the art: [[3]](#ref-3), 37 words per minute. Known-item recall 1.0 (3 known items). Read in full: [[4]](#ref-4), [[3]](#ref-3), [[2]](#ref-2).
- M06, decoder: compared with [[7]](#ref-7) (read) and the same-group line; no separate tally.
- Same-group priors: [[4]](#ref-4); the 2008 IEICE technical report it cites; the earlier CNN plus Spatial-GCN named in Sec. 3.1 of the target.

## References

Numbered by first citation. BibTeX in the same order and keys: [kuchimoji-a-japanese-vowel-based-character-entry-system-using-mouth-shape-recognition-for-assistive.bib](kuchimoji-a-japanese-vowel-based-character-entry-system-using-mouth-shape-recognition-for-assistive.bib).

1. <a id="ref-1"></a>Takeuchi, D., Zhang, H., Itoh, K., Saitoh, T. “KUCHIMOJI: A Japanese Vowel-Based Character Entry System Using Mouth Shape Recognition for Assistive Communication.” *Electronics*, 2026, 15(12), 2677. doi:[10.3390/electronics15122677](https://doi.org/10.3390/electronics15122677). [wiki: doi-10.3390-electronics15122677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-electronics15122677/article.md)
2. <a id="ref-2"></a>Lyons, M. J., Chan, C., Tetsutani, N. “MouthType: Text Entry by Hand and Mouth.” *CHI '04 Extended Abstracts on Human Factors in Computing Systems*, 2004, 1383-1386. doi:[10.1145/985921.986070](https://doi.org/10.1145/985921.986070).
3. <a id="ref-3"></a>Kimura, N., Gemicioglu, T., Womack, J., Zhao, Y., Li, R., Bedri, A., et al. “SilentSpeller: Towards Mobile, Hands-Free, Silent Speech Text Entry Using Electropalatography.” *Proc. CHI Conference on Human Factors in Computing Systems (CHI '22)*, 2022, 1-19. doi:[10.1145/3491102.3502015](https://doi.org/10.1145/3491102.3502015). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentspeller) [wiki: doi-10.1145-3491102.3502015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3491102.3502015/article.md)
4. <a id="ref-4"></a>Saitoh, T. “Development of Communication Support System using Lip Reading.” *Proc. Auditory-Visual Speech Processing (AVSP 2011)*, 2011, 117-122. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
5. <a id="ref-5"></a>Pandey, L., Arif, A. S. “LipType: A Silent Speech Recognizer Augmented with an Independent Repair Model.” *Proc. CHI Conference on Human Factors in Computing Systems (CHI '21)*, 2021, 1-19. doi:[10.1145/3411764.3445565](https://doi.org/10.1145/3411764.3445565). [wiki: doi-10.1145-3411764.3445565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3411764.3445565/article.md)
6. <a id="ref-6"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors) [wiki: doi-10.3390-s25082624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082624/article.md) [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md)
7. <a id="ref-7"></a>Watanabe, T., Kohda, M. “Lip-Reading of Japanese Vowels Using Neural Networks.” *Proc. First International Conference on Spoken Language Processing (ICSLP 90)*, 1990, 1373-1376. doi:[10.21437/ICSLP.1990-207](https://doi.org/10.21437/ICSLP.1990-207). [wiki: isca-watanabe90_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-watanabe90_icslp/article.md)
8. <a id="ref-8"></a>Tian, Y., Du, H., Gu, C., Zhang, J., Wang, S., Zhou, H., et al. “Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2601.18177](https://doi.org/10.48550/arXiv.2601.18177). arXiv:[2601.18177](https://arxiv.org/abs/2601.18177). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-siri-contactless-open-sentence-silent-speech-with-wi-fi-backscatter) [wiki: arxiv-2601-18177-lipsiri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601-18177-lipsiri/article.md) [wiki: arxiv-2601.18177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.18177/article.md)
