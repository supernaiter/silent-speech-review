# NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis

Yoshitaka Nakajima. Doctoral dissertation NAIST-IS-DD0361026, Nara Institute of Science and Technology, 2005. [doi:10.34413/dr.00461](https://doi.org/10.34413/dr.00461)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read sentences in murmur and normal speech, one male speaker | Read sentences, one speaker |  | ● Standard (One speaker for every new recognition result.) |
| M02 Teacher signal | Sentence transcripts for supervised adaptation | Transcript labels |  | ● Standard (–) |
| M03 Train / calibrate | Ten passes of 128-class MLLR from a normal-speech model; murmur-retrained monophones in Ch. 2 | Adaptation or retraining of normal-speech models |  | ● Standard (The group's 2003 recipes.) |
| M04 Use-time act | Murmur and body-transmitted normal speech, separate and joint models | One speaking mode per recognizer |  | ● Standard (Joint model from the group's 2004 work.) |
| M05 Sensing | Three soft-silicone builds against the stethoscopic microphone | Stethoscopic NAM microphone, of 6 prior body-conducted recognizers | 3 of 7,329 | ● Standard (Soft-silicone build and gain already reported by the author in July 2004; the thesis documents a 3 to 5.5-point lead.) |
| M06 Decoding | Tied-mixture and monophone HMMs, Julius 3.4 | HMM decoder |  | ● Standard (–) |
| M07 Runtime aids | 20k-word dictionary and newspaper language model | Toolkit language model |  | ● Standard (–) |
| M08 Output | Word sequence | Text |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read prompts; listener transcripts in the hearing test | Read prompts |  | ● Standard (–) |
| M12 Evaluation | Word accuracy on 24 sentences, no repeated runs; 12-listener hearing test | One test set, no repeated runs |  | ● Standard (Headline run not repeated in the later versions.) |
| M13 Hardware & limits | Hand-made sensor behind the ear; one build overloads on normal speech | Skin-attached sensor |  | ● Standard (–) |

</details>

## Verdict

At submission in February 2005 the thesis's best murmur dictation figure, 94.8% word accuracy with a soft-silicone microphone (one male speaker, speaker-dependent 20k-word Japanese dictation, 24 test sentences, Fig. 3.21) [[1]](#ref-1), was level with the best prior result, 93.33% from the author's stethoscopic microphone on 24 quiet-room sentences [[2]](#ref-2); 94.8% is still the highest value reported on this task, but it rests on one unrepeated run, and the same build with 400 sentences peaks at about 93% (Fig. 3.24), level with the 93.9% of a [later] same-laboratory study [[3]](#ref-3). The one changed component, the sensor, is standard: the author's July 2004 report of the same title [[4]](#ref-4) already presented the soft-silicone microphone with a higher recognition rate, so the thesis documents the gain rather than first showing it. Within one speaker, test set and recipe, all three soft-silicone builds lead the stethoscopic one by about 3 to 5.5 points at the tenth pass (Fig. 3.24) <!--calc-->. The strongest overreach is the headline level, which the conference and journal versions of the comparison drop [[5]](#ref-5), [[6]](#ref-6). For the noise robustness claimed in the abstract, the thesis has no recognition test of its own in noise and relies on a cited same-laboratory test (Sec. 3.6.3).

## Against the field, component by component

### M05 Sensors: body-conducted microphone build

**Usual approach:** before August 2004, 3 of 6 recognizers with a body-conducted sensor used the group's stethoscopic NAM microphone behind the ear [[2]](#ref-2), [[7]](#ref-7); one, the author's July 2004 report, already used soft silicone [[4]](#ref-4); the others paired a throat microphone or an earplug with a standard microphone (Appendix). The thesis fills the stethoscope's air cavity with soft silicone, in three builds (Ch. 3).

**State of the art:** the highest reported value is the thesis's own 94.8% (2005), one unrepeated run; the best value from another study is 93.9% with a silicon NAM microphone, one male speaker, 350 adaptation and 48 test utterances (2005) [[3]](#ref-3) [later], stethoscope 88.9%.

Fig. 3.21 fixes speaker, test sentences, initial model and the 350-sentence, 128-class, ten-pass MLLR (Sec. 3.7). The soft-silicone build ends at 94.8%; the stethoscopic one peaks at 89.7% in the ninth pass and ends near 88%; the stated "about 5%" (Sec. 3.7) is against that peak, and at the tenth pass word errors fall by about 57% <!--calc-->. The prior stethoscopic value under this recipe is 88.62% with 350 utterances on a pooled noisy test [[7]](#ref-7); the [concurrent] 90.3% and 93.5% used 710 [[8]](#ref-8).

With 400 sentences and Julius 3.4.2 instead of 3.4, the stethoscopic build ends at about 87% and the three soft-silicone builds at about 90% to 92.5% (Fig. 3.24); the two builds that did not overload the amplifier also lead on body-transmitted normal speech (Fig. 3.25; overload reported in Sec. 3.7). This comparison and the [later] conference version [[5]](#ref-5) are one experiment; the thesis is its first full account.

Standard, because neither the build nor its gain is first shown here: the July 2004 report, prior by date, describes the soft-silicone medium and reports a large rise in recognition rate [[4]](#ref-4); Takenae's [concurrent] thesis followed with 90.5% on 100 adaptation sentences [[9]](#ref-9). Nor does a result beat the best prior value by more than the spread: 94.8% against 93.33% is 1.5 points on 24 sentences, less than the 3.3 points between published stethoscopic results with different data amounts (90.3% against about 87%) <!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences in murmur and normal speech, one male speaker | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Sentence transcripts for supervised adaptation | Transcript labels | – | standard |
| M03 Training and adaptation | Ten passes of 128-class MLLR from a normal-speech model; murmur-retrained monophones in Ch. 2 | Adaptation or retraining of normal-speech models | – | standard |
| M04 Use-time action | Murmur and body-transmitted normal speech, separate and joint models | One speaking mode per recognizer | – | standard |
| M05 Sensors | Three soft-silicone builds against the stethoscopic microphone | Stethoscopic NAM microphone, of 6 prior body-conducted recognizers (3) | 93.9%, speaker-dependent 20k murmur dictation [[3]](#ref-3); the thesis's unrepeated 94.8% is higher | standard |
| M06 Processing and decoding | Tied-mixture and monophone HMMs, Julius 3.4 | HMM decoder | – | standard |
| M07 Lexicon and LM | 20k-word dictionary and newspaper language model | Toolkit language model | – | standard |
| M08 Output | Word sequence | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Read prompts; listener transcripts in the hearing test | Read prompts | – | standard |
| M12 Evaluation | Word accuracy on 24 sentences, no repeated runs; 12-listener hearing test | One test set, no repeated runs | – | standard |
| M13 Device and cost | Hand-made sensor behind the ear; one build overloads on normal speech | Skin-attached sensor | – | standard |

## Where the claims outrun the evidence

- Headline level. The 94.8% (Fig. 3.21, OCWSS build, 350 sentences, Julius 3.4) exceeds every run of the same build with 400 sentences and Julius 3.4.2, which peaks at about 93% and ends near 92.5% (Fig. 3.24). More data giving lower accuracy points to run or recording differences; no run is repeated and no test supports the "significantly improved" accuracy of the abstract (Sec. 3.7). The gain survives; the level does not.
- Noise robustness. The abstract calls the interface "robust to noisy" environments (Abstract). For the new sensor it cites a same-laboratory recognition test (Sec. 3.6.3); its own noise results are the 2003 stethoscopic rows of Table 2.1 (90.0%, 89.2% and 88.4% against 93.3% in quiet), at unstated noise levels.
- Reprinted table. Table 2.1 repeats the 2003 values built from 2,100 files [[2]](#ref-2), as the [concurrent] journal version does [[10]](#ref-10), while Sec. 2.7.1 describes 4,560 training utterances.

## What the field needs next

- M05: record both microphone types simultaneously on several speakers, with repeated runs; the author notes flesh-conducted accuracy stays below air-conducted controls (Sec. 3.7).
- M12: test the new sensor with noise physically present, beside a close-talking microphone, at stated levels.
- M03: repeat the comparison from murmur-trained initial models, the open question the author names (Sec. 3.7).

## Questions for the authors

- Were the two recordings of Fig. 3.21 made in one session, with the same adaptation sentences, and was the 350-sentence run repeated?
- Are the 24 test sentences of Sec. 3.7 the same recordings as the 2003 test?
- Which builds and which recognition rates did the July 2004 report (the thesis's reference 40) show?

## Appendix: literature search

- M05 murmur-dictation-body-conducted-sensor-type (topic table). Inclusion rule: speech recognizers with text output whose test input is a skin-, bone- or tissue-conducted acoustic sensor, or an acoustic recording of whisper or murmur, plus every recognizer the target cites; non-acoustic recognizers, enhancement, conversion, speaker recognition and mode classification excluded; classified by the body-conducted sensor at test. Slot-filled 7,329 unique studies; keyword matches 39 candidates, every one decided, plus 12 works from the target's reference list with no record in the collection, decided on the target's description or the work's published abstract (4 included: two stethoscopic recognizers, the July 2004 soft-silicone report and the September 2004 soft-silicone noise report), and a 2007 journal restatement of the 93.9% experiment merged with it; 52 candidates in total. Dated against first public 2005-02 (the thesis date, 2 February 2005): prior before 2004-08, [concurrent] 2004-08 to 2005-08. Prior included 8 (two air-microphone whisper recognizers); prior body-conducted 6: stethoscopic NAM 3, soft-silicone NAM 1, throat with standard microphone 1, earplug with standard microphone 1. [Concurrent] body-conducted 9: stethoscopic NAM 4, soft-silicone NAM 2, throat 2, throat with standard microphone 1. Later included 16; none reports a speaker-dependent 20k-word murmur dictation value above 93.9%. Known-item recall over the cited recognizers with a record in the collection: 6 of 6 (1.0). Read: [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6); [[9]](#ref-9) and [[10]](#ref-10) at the matching passage; [[4]](#ref-4) from its published abstract.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Nakajima, Y. “NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis.” *Doctoral dissertation NAIST-IS-DD0361026, Nara Institute of Science and Technology*, 2005. doi:[10.34413/dr.00461](https://doi.org/10.34413/dr.00461). Target. In Japanese with an English abstract; dated 2 February 2005. [wiki: naist-phd2005-nakajima-nam-interface](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-phd2005-nakajima-nam-interface/article.md)
2. <a id="ref-2"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin.” *Proc. IEEE ICASSP 2003*, 2003, V, 708-711. doi:[10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069). Same author; stethoscopic NAM microphone, 93.33% in a quiet room from murmur-retrained monophones. Target ref. [37]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin) [wiki: doi-10.1109-icassp.2003.1200069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2003.1200069/article.md) [wiki: isca-nakajima03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima03_eurospeech/article.md)
3. <a id="ref-3"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Applications of NAM Microphones in Speech Recognition for Privacy in Human-Machine Communication.” *Proc. INTERSPEECH 2005*, 2005, 3041-3044. doi:[10.21437/Interspeech.2005-149](https://doi.org/10.21437/Interspeech.2005-149). Same laboratory; silicon 93.9% against stethoscope 88.9%, 350 adaptation and 48 test utterances. [later] [wiki: isca-heracleous05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous05_interspeech/article.md)
4. <a id="ref-4"></a>Nakajima, Y., Takenae, K., Kashioka, H., Shikano, K., Campbell, N. “NAM Interface Communication.” *IPSJ SIG Technical Report*, 2004, 2004(74), 33-40. <https://cir.nii.ac.jp/crid/1571980077121226752> Same author, same title; soft-silicone NAM microphone with improved recognition rate reported in the abstract. Target ref. [40].
5. <a id="ref-5"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Remodeling of the Sensor for Non-Audible Murmur (NAM).” *Proc. INTERSPEECH 2005*, 2005, 389-392. doi:[10.21437/Interspeech.2005-215](https://doi.org/10.21437/Interspeech.2005-215). Conference version of the thesis's 400-sentence soft-silicone comparison. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/remodeling-of-the-sensor-for-non-audible-murmur-nam) [wiki: doi-10.21437-interspeech.2005-215](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2005-215/article.md) [wiki: isca-nakajima05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima05_interspeech/article.md)
6. <a id="ref-6"></a>Nakajima, Y., Shikano, K. “Development of Soft Silicone Conduction Type NAM Microphones for Communication Using Non-audible Murmur as an Interface.” *IEICE Transactions on Information and Systems D (Japanese Edition)*, 2006, J89-D(8), 1802-1810. <https://naist.repo.nii.ac.jp/record/3825/files/A365.pdf> Journal version of the thesis's soft-silicone chapter, 400 adaptation sentences only; August 2006. [later] [wiki: ieice2006-nakajima-soft-silicone-nam-mic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice2006-nakajima-soft-silicone-nam-mic/article.md)
7. <a id="ref-7"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE ASRU 2003*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Same group; iterative MLLR for stethoscopic NAM, 88.62% with 350 utterances. Target ref. [8]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a) [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
8. <a id="ref-8"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1469-1472. doi:[10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559). Same group; stethoscopic NAM dictation, 90.3% (iterative MLLR) and 93.5% (iterative MAP). Target ref. [10]. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-nam-speech-recognition-using-a-stethoscopic-nam-microphone) [wiki: isca-heracleous04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04_interspeech/article.md) [wiki: isca-heracleous04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04-interspeech/article.md)
9. <a id="ref-9"></a>Takenae, K. “Non-Audible Murmur (NAM) Recognition in Noisy Environments.” *Master's thesis NAIST-IS-MT0351077, Nara Institute of Science and Technology*, 2005. <https://naist.repo.nii.ac.jp/record/5876/files/2005_1006.pdf> Same laboratory, submitted one day after the target; soft-silicone NAM microphone, 90.5% in a quiet room with 100 adaptation sentences. [concurrent] [wiki: naist-msc2005-takenae-nam-noise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-msc2005-takenae-nam-noise/article.md)
10. <a id="ref-10"></a>Nakajima, Y., Kashioka, H., Campbell, N., Shikano, K. “Non-Audible Murmur (NAM) Recognition.” *IEICE Transactions on Information and Systems*, 2006, E89-D(1), 1-8. doi:[10.1093/ietisy/e89-d.1.1](https://doi.org/10.1093/ietisy/e89-d.1.1). Same author; English version of IEICE Trans. D-II J87-D-II(9), Sept. 2004, whose Table 1 the thesis reprints as Table 2.1. Target ref. [36]. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-nam-recognition) [wiki: doi-10.1093-ietisy-e89-d.1.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1093-ietisy-e89-d.1.1/article.md) [wiki: ieice-e89d-nakajima-nam-2006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice-e89d-nakajima-nam-2006/article.md) [wiki: ieice2004-nakajima-nam-recognition](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice2004-nakajima-nam-recognition/article.md)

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
- [`components/M05/murmur-dictation-body-conducted-sensor-type.csv`](../../components/M05/murmur-dictation-body-conducted-sensor-type.csv): M05 topic "murmur-dictation-body-conducted-sensor-type", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Acoustic, whisper & wearable motion sensors

- [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/) (2005). Level with the best murmur dictation result of its time (93.9%, one talker); its murmur keyword spotter is new but shown once and reported a month earlier; no air microphone is tested in noise.
- [Remodeling of the Sensor for Non-Audible Murmur (NAM)](../remodeling-of-the-sensor-for-non-audible-murmur-nam/) (2005). Level with the best earlier murmur dictation result (about 92.5% against 93.5% in 2004, one speaker); the soft-silicone sensor was in a 2005 thesis; noise robustness is untested.
- [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/) (2006). Best on its own matched test when published (75.85% vs 71.77% word correct) by outputting whisper instead of voiced speech; one speaker, lead untested.
- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech](../speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s/) (2006). First machine recognition and conversion of speech made with a very weak artificial voice source (64.7% dictation accuracy, one simulated speaker); naturalness claimed without listeners.
- [Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone](../audible-normal-speech-and-inaudible-murmur-recognition-using-nam-microphone/) (2004). First system to recognize both audible speech and murmur from one skin microphone (92.1%, 2004), never re-tested by another group; its noise advantage over a close-talking microphone is confounded.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
