# Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study
Naresh K. Kaushal, Daniel C. Comstock, Peter C. Belafsky, Adolfo Ramirez-Aristizabal and Lee M. Miller · Laryngoscope Investigative Otolaryngology, 2026 · [DOI](https://doi.org/10.1002/lio2.70559)

## Verdict

The pilot’s 20.16% listener word error rate for one patient and the earlier 10.3% error for machine recognition measure different outcomes, leaving the pilot’s rank open at publication and today [[1]](#ref-1), [[2]](#ref-2). The useful advance is that a patient who can no longer phonate can train a system that produces speech without supplying a paired recording of their own postoperative voice. The score stops before the step that gives the voice a personal identity [[1]](#ref-1).

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** Among 83 surface electromyography (EMG) speech records, 18 mention hand-crafted time-domain features. The consequential design choice here lies at the other end of the decoder. What should the muscle signals predict when the intended speaker cannot record an audible target?
**State of the art:** Meltzner and colleagues demonstrated text recognition from silent articulation in eight people after laryngectomy with a vocabulary of 2,500 words [[2]](#ref-2). Gowda and colleagues demonstrated synthesis from learned speech representations with a participant with ALS [[3]](#ref-3). These results establish separate precedents for clinical recognition and for synthesis from learned representations. They leave open whether such a synthesis target can work for a person without a larynx.

Kaushal and colleagues predict speaker-independent speech units [[1]](#ref-1). The distinction between a speech unit and a speaker matters. The core decoder requires no patient audio [[1]](#ref-1). The muscle recordings still come from the person who will use the system. A successful recording session therefore supports a new way to train an individual system. It says little about whether a decoder trained on one patient can serve another.

The practical alternative is to decode words and have a speech synthesizer read them aloud. That route also avoids asking the patient to phonate. A fair comparison would give both systems the same muscle recordings and ask listeners to transcribe both outputs. Without that control, the pilot establishes feasibility while the benefit of predicting units remains open.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent articulation | – | – | standard |
| M02 Training-only supervision | Speech units | – | – | standard |
| M03 Training and adaptation | Individual training | – | – | standard |
| M04 Use-time action | Silent mouthing | – | – | standard |
| M05 Sensors | Surface EMG | – | – | standard |
| M06 Processing and decoding | Speech units to audio | Time-domain feature mentions (18) | Different endpoints | standard |
| M07 Lexicon and LM | Dates and times | – | – | standard |
| M08 Output | Generic speech | – | – | standard |
| M09 Confirmation | – | – | – | not reported |
| M10 Correction | – | – | – | not reported |
| M11 Reference construction | Prompt words | – | – | standard |
| M12 Evaluation | Listener word error | – | – | standard |
| M13 Device and cost | Single visit | – | – | standard |

## Where the claims outrun the evidence

The study held out 19 of 499 date and time prompts and used five human transcribers [[1]](#ref-1). Their mean word error rate was 20.16% for the patient and 14.88% for the healthy reference [[1]](#ref-1). One person per condition leaves anatomy, articulation strategy and recording quality entangled. More listeners could sharpen the estimate for those recordings without adding evidence about variation among patients.

The recording session also defines the scope of the result [[1]](#ref-1). A user who removes the electrodes at night needs the system to work after putting them back on. Holding out phrases within a session leaves that problem untouched.

The personalized output passes through text and uses archived audio [[1]](#ref-1). A voice can sound familiar while saying the wrong date. The listener score for the generic output gives no estimate of how often the extra stage changes a word.

## What the field needs next

- M06. Compare text and unit targets on identical training splits. Ask blinded listeners to transcribe the generic and personalized versions of each test utterance. Count dates and times recovered exactly alongside word errors.
- M06. Reapply the electrodes on another day and test before recalibration. Include conversational requests outside the date and time vocabulary, then measure how much calibration restores performance.

## Questions for the authors

Which errors change the intended appointment time? When the personalized voice gets a word wrong, was the error present in the generic audio or introduced during conversion to text?

## Appendix: literature search

### emg-speech-encoder-input-and-sequence-model

Inclusion rule: surface EMG studies of speech synthesis or recognition grouped by input features and sequence model. Of 7,345 slot-filled studies, 83 were pattern matches. The 18 time-domain mentions include potential references to earlier methods. Full texts: [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [noninvasive-speech-restoration-after-total-laryngectomy-using-surface-electromyography-pilot-study.bib](noninvasive-speech-restoration-after-total-laryngectomy-using-surface-electromyography-pilot-study.bib).

1. <a id="ref-1"></a>Kaushal, N. K., Comstock, D. C., Belafsky, P. C., Ramirez-Aristizabal, A., Miller, L. M. “Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study.” *Laryngoscope Investigative Otolaryngology*, 2026, 11(5). doi:[10.1002/lio2.70559](https://doi.org/10.1002/lio2.70559).
2. <a id="ref-2"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy)
3. <a id="ref-3"></a>Gowda, H. T., Comstock, D. C., Miller, L. M. “emg2speech: Synthesizing speech from electromyography using self-supervised speech models.” *arXiv*, 2025. arXiv:[2510.23969](https://arxiv.org/abs/2510.23969). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models)
