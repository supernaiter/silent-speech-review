# Automatic Speech Recognition Experiments with Articulatory Data

Esmeralda Uraga, Thomas Hain. Interspeech 2006 - ICSLP, Pittsburgh, 353-356, 2006. [doi:10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | MOCHA: one speaker, 460 read TIMIT sentences | Small single-speaker articulatory corpora |  | ● Standard (About 30 minutes of speech (Sec. 2).) |
| M02 Teacher signal | MOCHA automatic phone labels; boundaries only for initialisation | Phone labels |  | ● Standard (Breath merged with silence (Sec. 3).) |
| M03 Train / calibrate | Speaker-dependent, five-fold cross-validation | Speaker-dependent training |  | ● Standard (Speaker-independent use untested.) |
| M04 Use-time act | Overt read speech | Overt read speech |  | ● Standard (Articulation recorded during normal speaking.) |
| M05 Sensing | MOCHA EMA, EPG and laryngograph, plus microphone energy | EMA, EPG and laryngograph as in earlier MOCHA work |  | ● Standard (Every system beating MFCCs by more than 0.1 point includes the microphone's energy track (Sec. 4.2).) |
| M06 Decoding | Filtered EMA, EPG moments, band-passed laryngograph energy; no PCA | Positions with derivatives used directly, of 7 earlier | 3 of 7 | ▲ Ahead (Articulatory-only level with its MFCC baseline (29.9% vs 30.0%); the best earlier system trailed its own by about 10 to 12 points.) |
| M07 Runtime aids | MOCHA phone bigram; word loop, 1817 words | Phone bigram |  | ● Standard (Bigram training data relative to test folds not stated (Sec. 3).) |
| M08 Output | Phone and word sequences | Phone or word text |  | ● Standard (Word results for four front-ends only (Table 7).) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Automatic phone transcriptions | Dictionary-derived labels |  | ● Standard (MOCHA transcriptions used as given.) |
| M12 Evaluation | PER averaged over five folds, no spread or test | One score per system |  | ● Standard (No per-fold errors behind the significance claim.) |
| M13 Hardware & limits | None | None |  | – Not applicable (Offline laboratory recordings.) |

</details>

## Verdict

On MOCHA speaker fsew0, the paper's recognizer without spectral acoustic input (EMA, palate contact and laryngograph energy) reached 29.9% phone error [[1]](#ref-1), level with its own MFCC baseline (30.0%), whereas the best earlier articulatory-only system on the same speaker, at 55% accuracy, trailed its acoustic baseline by about 10 to 12 points [[2]](#ref-2)<!--calc-->; later work on the same speaker reports 35.20% from five EMA coils alone with a DNN-HMM [[3]](#ref-3) [later]. The gain sits in the articulatory front-end, ahead by result as an inference across two papers: same sensors, but streams filtered and summarised instead of compressed by PCA. The headline that articulation outperforms acoustics does not hold as stated: without the microphone's energy track the best articulatory system is level with MFCCs, 29.9% against 30.0% (Table 3), and every system that beats the baseline by more than 0.1 point carries that track (Sec. 4.2). With one speaker, five folds and no spread or test, a 1.6-point lead does not support "significantly better" (Abstract)<!--calc-->.

## Against the field, component by component

### M06 Processing: articulatory front-end

**Usual approach:** Of the 7 earlier recognizers scored on measured internal articulation against an acoustic baseline (Appendix), 3 feed coil positions with derivatives directly [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), 3 compress the streams by PCA [[7]](#ref-7), [[2]](#ref-2) (with the paper's reference 5) and 1 uses hand-designed palate-contact indices [[8]](#ref-8); the articulatory-only score is below the acoustic one in 4 of the 7 and reaches it in none. The paper low-pass filters positions at 45 Hz, reduces EPG to 4 contact moments and band-passes the laryngograph (Sec. 4.1-4.2).

**State of the art:** Wang et al. [[3]](#ref-3) [later] (2015), same speaker, five folds: 35.20% phone error from five EMA coils alone with a DNN-HMM; their all-coil EMA-only result is lower, in a figure only; with MFCCs (another condition), 19.7%. No later study on this speaker combines EMA, EPG and laryngograph (Appendix).

Wrench and Richmond's articulatory-only system reached 55% accuracy against an acoustic baseline whose error, from their 2% gain being a 6% error reduction, was near 33% [[2]](#ref-2)<!--calc-->; here the articulatory-only gap to acoustics is 0.1 point. The papers also differ in recipe (57 flat-start monophones against 46 symbols), test groups (interleaved against unstated) and bigram data, so crediting the front-end is an inference. The paper's report that PCA degraded its systems (Sec. 4.4, no figures) supports it. The laryngograph stream does most of the work, moving EMA-only error from 36.2% to 30.3% (Table 2), as zero-crossing and voicing cues lifted EMA-only phone classification from 49% to 59% in Frankel et al. [[6]](#ref-6). The verdict is ahead, with repetition limited to five folds of one speaker.

The "new articulatory representation" of the conclusions (Sec. 6) is that of the paper's reference 7 plus acoustic energy and lip rounding (Sec. 4.4), and at 28.9% it does not beat the 48-dimensional system (29.1%). A later speaker-independent study on another corpus (seven American speakers, four Wave EMA sensors) suggests that parity may not carry across speakers: its articulatory features, transformed with MFCC as a second training view, reach 33.9% against 22.8% for MFCCs, which its authors call "close" [[9]](#ref-9) [later].

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | MOCHA: one speaker, 460 read TIMIT sentences | Small single-speaker articulatory corpora | – | standard |
| M02 Training-only supervision | MOCHA automatic phone labels; boundaries only for initialisation | Phone labels | – | standard |
| M03 Training and adaptation | Speaker-dependent, five-fold cross-validation | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt read speech | Overt read speech | – | standard |
| M05 Sensors | MOCHA EMA, EPG and laryngograph, plus microphone energy | EMA, EPG and laryngograph as in earlier MOCHA work | – | standard |
| M06 Processing and decoding | Filtered EMA, EPG moments, band-passed laryngograph energy; no PCA | Positions with derivatives used directly, of 7 earlier (3) | 35.20% PER, fsew0, EMA only, five coils, DNN-HMM; all-coil value lower, figure only [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | MOCHA phone bigram; word loop, 1817 words | Phone bigram | – | standard |
| M08 Output | Phone and word sequences | Phone or word text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Automatic phone transcriptions | Dictionary-derived labels | – | standard |
| M12 Evaluation | PER averaged over five folds, no spread or test | One score per system | – | standard |
| M13 Device and cost | None | None | – | not applicable |

## Where the claims outrun the evidence

- "the recognition system based on articulatory information alone outperforms the results using acoustic features" (Sec. 4.3). The acoustic energy stream is the microphone's raw energy, "identical to that used in the acoustic system" (Sec. 4.2); Art48 (29.1%), Art60 (28.4%), Art27 (28.9%) and the word-level Art60 result (26.0% against 28.0% WER, Table 7) all include it. Without it, Art57 gives 29.9% against 30.0% phone error and 27.7% against 28.0% word error (Tables 3, 7): a lead of 0.1 and 0.3 points, parity rather than superiority.
- "significantly better performance" (Abstract) rests on 30.0% against 28.4% for one speaker, about 30 minutes, five folds, no per-fold errors or test (Sec. 2-3).
- "another 1.5% absolute PER reduction" from EPG (Sec. 4.3) is not in Table 2: adding EPG changes triphone error by 0.4 points (Art45a to Art57) and 0.7 points (Art48 to Art60), monophone error by 0.7 and 0.2 points<!--calc-->.
- "EMA, EPG, EGG and acoustic energy hold independent information" (Sec. 6) contradicts the authors' own reading that the EGG and energy gains "are not additive, implying redundancy" (Sec. 4.3).

## What the field needs next

- M06: the paper's front-end against PCA on identical folds for both MOCHA speakers; Sec. 4.4 gives no numbers.
- M05: word-level results without the microphone's energy, with per-fold errors and a matched-pairs test.
- M03: the same front-end trained speaker-independently on MOCHA.

## Questions for the authors

- Which system does "articulatory information alone" in Sec. 4.3 refer to, and does it include the acoustic energy stream?
- Which pair of systems gives the 1.5% absolute gain attributed to EPG?
- Was the MOCHA phone bigram trained on the training folds only?
- What were the per-fold phone error rates of MFCC39, Art57 and Art60?

## Appendix: literature search

Target first public 2006-09 (Interspeech 2006, Pittsburgh). Prior: first public before 2006-03; [concurrent]: 2006-03 to 2007-03; [later]: after 2007-03.

- M06, topic measured-articulation-recognizer-front-end. Inclusion rule: recognizers of phones or words that take directly measured internal-articulator signals at test (EMA, EPG, laryngograph or other flesh-point tracking; lip images excluded), alone or appended to acoustic features, and report a score against an acoustic-only baseline on the same recordings; versions merged by real title; every work the target cites decided. Classified by articulatory front-end (positions used directly, PCA-reduced, hand-designed summary coefficients) and by whether the articulatory-only score reaches the acoustic baseline. Excluded: estimated articulation (inversion, pseudo-articulatory features, hidden articulators, the target's references 1 and 7), training-only use, phonetic-feature frame prediction without a recognizer (Toth and Black 2005), synthesis, phonetics, corpora and surveys. The target's reference 5 (Wrench 2001), its stated comparator, is included as a prior PCA front-end recognizer on fsew0 from the target's account (Sec. 2, 4.4); it has no source text in the collection and the target gives no figure from it, so 55% accuracy [[2]](#ref-2) is the best prior figure on record.
- Counts: slot-filled 7,329 unique studies in the collection; keyword matches (MOCHA, articulograph, electropalatograph or laryngograph in the main text, then recognition-score wording; plus all 2001-2007 and undated records with an articulography, palatography, laryngography or MOCHA keyword, and the target reference list): 343 unique candidates after merging, every one decided. Included: 7 prior, 0 [concurrent], 5 [later], and the target; 330 excluded<!--calc-->.
- Usual design before the target (confirmed, unique studies): coil positions with derivatives used directly, 3 of 7; PCA-reduced, 3 of 7; hand-designed summary coefficients, 1 of 7. Articulatory-only score below the acoustic baseline in 4 of 7, no articulatory-only against acoustic pair in an available text for 3, at or above the baseline in 0 of 7. EPG or laryngograph input among [later] included studies: 0 of 5.
- State of the art: 35.20% phone error, MOCHA fsew0, EMA alone, five coils, DNN-HMM [[3]](#ref-3) (all-coil value in a figure only); with MFCC added, 19.7%.
- Read: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[9]](#ref-9); [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8) and [[7]](#ref-7) as recorded in the measured-articulation topic table (M05). Known-item recall: 1 of 1 recognizer on measured articulation that the target cites (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Interspeech 2006 - ICSLP*, 2006, 353-356. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Target. [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
2. <a id="ref-2"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Prior; same corpus and speaker, PCA-reduced EMA, EPG and laryngograph, articulatory-only 55% phone accuracy (Sec. 3.5). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
3. <a id="ref-3"></a>Wang, J., Hahm, S., Mau, T. “Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition.” *Proceedings of SLPAT 2015: 6th Workshop on Speech and Language Processing for Assistive Technologies*, 2015, 79-85. doi:[10.18653/v1/W15-5114](https://doi.org/10.18653/v1/W15-5114). Later; MOCHA fsew0 and msak0, EMA alone and with MFCC, GMM-HMM and DNN-HMM (Table 2, Sec. 3.2). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/determining-an-optimal-set-of-flesh-points-on-tongue-lips-and-jaw-for-continuous-silent-speech-r) [wiki: doi-10.18653-v1-w15-5114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w15-5114/article.md)
4. <a id="ref-4"></a>Zlokarnik, I. “Experiments with an articulatory speech recognizer.” *3rd European Conference on Speech Communication and Technology (Eurospeech 1993)*, 1993, 2215-2218. doi:[10.21437/Eurospeech.1993-497](https://doi.org/10.21437/Eurospeech.1993-497). Prior; EMA coil positions with derivatives added to acoustics, isolated nonsense words.
5. <a id="ref-5"></a>Zlokarnik, I. “Adding articulatory features to acoustic features for automatic speech recognition.” *Journal of the Acoustical Society of America (129th ASA Meeting abstract 1aSC38)*, 1995, 97(5 Suppl.), 3246. doi:[10.1121/1.411699](https://doi.org/10.1121/1.411699). Prior; articulatory-only 56.7% against 85.8% acoustic, as reported by Wrench and Richmond (Sec. 1).
6. <a id="ref-6"></a>Frankel, J., Richmond, K., King, S., Taylor, P. “An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 4, 254-257. doi:[10.21437/ICSLP.2000-799](https://doi.org/10.21437/ICSLP.2000-799). Prior; same corpus, phone classification with given segments from normalised EMA (Sec. 4). [wiki: isca-frankel00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-frankel00_icslp/article.md)
7. <a id="ref-7"></a>Wrench, A. A., Hardcastle, W. J. “A multichannel articulatory speech database and its application for automatic speech recognition.” *5th Seminar on Speech Production: Models and Data*, 2000, 305-308. <https://www.phonetik.uni-muenchen.de/institut/veranstaltungen/SPS5/abstracts/03_abs.html> Prior; PCA-reduced articulatory vector, poorer than the acoustic vector.
8. <a id="ref-8"></a>Soquet, A., Saerens, M., Lecuit, V. “Complementary cues for speech recognition.” *Proceedings of the 14th International Congress of Phonetic Sciences (ICPhS 1999)*, 1999, 1645-1648. <https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS1999/papers/p14_1645.pdf> Prior; EPG contact indices, lip and jaw tracks and oral pressure, isolated CVCV words.
9. <a id="ref-9"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Multiview Representation Learning via Deep CCA for Silent Speech Recognition.” *Interspeech 2017*, 2017, 2769-2773. doi:[10.21437/Interspeech.2017-952](https://doi.org/10.21437/Interspeech.2017-952). Later; speaker-independent EMA recognition on seven speakers against MFCC on the same recordings (Table 2). [later] [wiki: isca-kim17g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim17g_interspeech/article.md)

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
- [`components/M06/measured-articulation-recognizer-front-end.csv`](../../components/M06/measured-articulation-recognizer-front-end.csv): M06 topic "measured-articulation-recognizer-front-end", every candidate paper with its decision (7329 slot-filled, 343 pattern match, usual design in 3, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography](../sub-word-unit-based-non-audible-speech-recognition-using-surface-electromyography/) (2006). First recognizer of silently mouthed words absent from training: 62.4% on 16 unseen words, two speakers. Its ranking of phones over syllables rests on a 0.5-point gap.
- [Towards Continuous Speech Recognition Using Surface Electromyography](../towards-continuous-speech-recognition-using-surface-electromyography/) (2006). Continuous phone HMMs and a trigram LM are new to sEMG but standard; one speaker, one session (evaluation, behind); 86.8% to 32.0% WER mixes features with a test-tuned delay.
- [Session Independent Non-Audible Speech Recognition Using Surface Electromyography](../session-independent-non-audible-speech-recognition-using-surface-electromyography/) (2005). Held-out-session sEMG testing with session pooling and adaptation is ahead for its time; the audible vs non-audible test is new but confounded with recording block.
- [Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface](../phone-recognition-from-ultrasound-and-optical-video-sequences-for-a-silent-speech-interface/) (2008). Best ultrasound phone recognizer of 2008, at 60% with a frontal lip camera; its robustness claim rests on a comparison with a 2007 system on other data and a word list.
- [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../adaptation-for-soft-whisper-recognition-using-a-throat-microphone/) (2004). Paired-channel training data and stacked adaptation are standard; the evaluation is behind: quiet room only, about 420 test words, recipe chosen on test.
- [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../a-wireless-brain-machine-interface-for-real-time-speech-synthesis/) (2009). Closed-loop formant decoding and F1/F2 output are standard: gesture-driven formant synthesis came first; one user learns vowels; hit rate lacks a chance level; no speech measured.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
