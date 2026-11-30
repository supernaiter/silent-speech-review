# A comparison of oscillatory characteristics in covert speech and speech perception

Jae Moon, Silvia Orlandi, Tom Chau  
arXiv 2020 · [arXiv](https://arxiv.org/abs/2009.02816)

**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical) · **Format:** itemized summary (earlier format; see the [component reviews](../../README.md#component-reviews))

A structured review of *A comparison of oscillatory characteristics in covert speech and speech perception* (Jae Moon et al., arXiv 2020) for the silent speech interface field: sensor, task, evaluation conditions, results and limitations.

EEG analysis comparing oscillatory activity in covert speech and speech perception in eight participants; finds stronger low-gamma for covert speech, stronger delta/theta for perception, and theta-gamma coupling.

## Evaluation conditions

| | |
| --- | --- |
| Sensor | EEG cap |
| Task | Covert speech EEG analysis |
| Vocabulary | Small fixed lexicon of 1-2 syllable words |
| Speaker | Not stated |
| Session | Not stated |
| Online / offline | Offline |
| Key result | Not reported |

**Limitations.** Eight-participant study with a small lexicon; no SSI decoder, user study or deployment, and visible participant variability.

## Full review

### In short

Strong covert-speech EEG analysis, not an SSI system.

### Review

The full text supports a narrow but meaningful claim: this paper maps how covert speech and speech perception differ in EEG oscillatory structure, with covert speech favoring higher-frequency activity and perception showing stronger delta/theta involvement. The most useful result for SSI-adjacent BCI work is the reported relationship between perception theta and covert-speech gamma, which motivates passive-training ideas for future covert-speech decoders. But the study remains a small-participant analysis paper with no interface, no decoding benchmark, and a lexicon limited to short words.

### Why it matters

Useful foundational EEG evidence for covert-speech BCI modeling, but not itself an SSI system or decoder.

### Prior state of the art

Covert-speech BCI studies often borrowed intuition from speech perception without directly characterizing how their oscillatory roles differ.

### What changed

Adds a direct EEG comparison showing covert speech favors higher-frequency activity while speech perception shows stronger delta/theta structure and cross-task theta-gamma coupling.

### Position in the field

Foundational covert-speech neuroscience paper adjacent to SSI rather than a deployable interface study.

### Practical value

Helps future covert-speech BCI work decide which oscillatory bands may transfer from speech perception signals.

### Advanced

evaluation; problem_reframing

### Unresolved

Larger lexicon; stronger decoding link; real BCI transfer

### Evaluation details

| Item | Details |
| --- | --- |
| Task | covert speech analysis |
| Input | eeg |
| Sensor | EEG cap |
| Body site | brain |
| Output | labels |
| Vocabulary type | 1-2 syllable spoken words |
| Vocabulary size | small fixed lexicon |
| Metrics and results | Per-participant 10-fold SVM precision/recall/F1; Wilcoxon tests show stronger delta/theta involvement for perception (p<0.01 and p<0.0001) and stronger low-gamma involvement for covert speech (p<0.05); significant theta-gamma PAC reported in the 200-500 ms window |
| Evaluation protocol | 10-fold cross-validated classification with Wilcoxon frequency-band statistics and PAC analysis |

### Limits

- **Technical:** Eight-participant EEG study with a small lexicon; no real SSI decoder, no user study, and no deployment experiment.
- **Evaluation:** Participant variability is visible in the classification table, and the limited lexicon may make some cross-task rhythmic similarities partly task-driven.
- **Deployment:** Would need a full covert-speech BCI stack and richer lexical coverage before any interface use.
- **Scope of this review:** Oscillatory analysis of covert speech versus speech perception only.

### Evidence

- The study directly compares covert speech and speech perception with EEG and argues that covert speech favors higher-frequency activity while perception shows stronger lower-frequency structure. (6     Conclusion)
- The classification table reports per-participant 10-fold SVM precision, recall, and F1 scores, and the text states that speech perception engages significantly more delta and theta while covert speech shows more low-gamma involvement. (Table 1: Classification scores for each classification type and for each participant.)
- The paper notes that the lexicon varied only between one and two syllables spoken at the same rate, and calls for richer lexicons and sentential forms in future work. (5.4   General discussion and Limitations)

## More reviews in Brain signals (EEG, MEG, intracortical)

- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading (M04) and CTC decoding (M06); 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.
- [Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals](../decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals/) (2020). Scalogram CNNs (M06) and ImageNet weights (M03) were new for imagined speech but standard: effects not isolated; 93% imagination sits on a 43.77% pre-stimulus floor (Table 1).
- [Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus](../decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus/) (2020). 39-phoneme decoding from dorsal Utah arrays (M06) and overt-speech confound controls (M12) are standard: both have read priors, T5 alone carries them, and folds share words.
- [Discriminative Multi-modality Speech Recognition](../discriminative-multi-modality-speech-recognition/) (2020). Enhance-then-AV-recognise (M06) is standard: video used twice predates it (2002, 2013); LRS3 0 dB WER 41.1% to 25.5%, but one run, a clean-trained AV baseline and copied baselines.
- [Machine translation of cortical activity to text with an encoder-decoder framework](../machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework/) (2020). Word-level ECoG encoder-decoder; all changed components standard. 3% WER is on repeats of 50 sentences; unseen sentences and participants were never tested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
