# Recovering Intention from Distorted Speech in Patients Using EEG
Ha-Na Jo, Jung-Sun Lee, Eunyeong Ko and Seong-Whan Lee · arXiv, 2026 · [arXiv](https://arxiv.org/abs/2612.21568)

## Verdict

At publication and today, the 52.00% accuracy on three speech targets has no matched ranking against imagined word pairs or speech states [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3). Can EEG still distinguish the target when speech fails? In two patients, aligning features raised accuracy from 49.13% to 52.00% and narrowed the macro-F1 gap from 7.19 to 1.99 percentage points against attention alone [[1]](#ref-1). The advance is in how the authors test robustness within sessions. Predicting an assigned target leaves open how to identify a freely chosen message.

## Against the field, component by component

### M06 What changes when the decoder learns about failed attempts?

**Usual approach:** Alharbi and Alotaibi trained and tested on each person’s own EEG while participants imagined five words [[2]](#ref-2). That design asks which word someone rehearsed. Jo and colleagues can also ask how closely the sound matched the target. Three raters judged the responses to familiar Korean sequences. They grouped silence with other failures [[1]](#ref-1).
**State of the art:** The 2024 imagined speech study reported 77.8% on Hello versus Stop [[2]](#ref-2). That binary decision leaves open whether a classifier can tolerate a failed attempt to speak.

Here, standard indicates a shared design choice such as scalp EEG or fixed targets. The comparisons establish no field ranking for alignment. Jo’s model uses EEG power spectra and predicts one of three targets and also learns to distinguish correct from misarticulated trials [[1]](#ref-1). Dual attention alone raised accuracy over simple multitask learning, from 45.83% to 49.13%. The absolute gap grew from 7.05 to 7.19 points and switched direction. Macro-F1 on failures fell from 44.40% to 39.04% while correct attempts rose from 37.35% to 46.23% [[1]](#ref-1). The added loss uses maximum mean discrepancy to pull the feature distributions of the two conditions closer together.

Table I shows why the order of these comparisons matters. With alignment, correct attempts reached 47.54% and failures reached 45.54% [[1]](#ref-1). The displayed scores differ by 2.00 points after rounding <!--calc-->. I use the authors’ reported gap. A smaller gap by itself could also have come from worse decoding of clear speech.

### M12 What crosses the test boundary?

**Usual approach:** Like the imagined word study, this test allows the same person on both sides of the split [[2]](#ref-2), [[1]](#ref-1). Jo and colleagues collected 900 trials across six days and used three folds within each session [[1]](#ref-1).
**State of the art:** In 2023 DAIS held out speakers and achieved 70.6% mean accuracy on three states, rest, covert speech and articulated speech [[3]](#ref-3). A system could solve that task without identifying a single syllable. Jo’s three labels specify targets, but training still includes examples from the test day [[1]](#ref-1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Korean sequence task | Imagined words in Alharbi and Alotaibi | – | standard |
| M02 Training-only supervision | Target and articulation labels | Word labels in Alharbi and Alotaibi | – | standard |
| M03 Training and adaptation | Trials within each session | Within-person split in Alharbi and Alotaibi | – | standard |
| M04 Use-time action | Attempt a familiar sequence | Imagine a word in Alharbi and Alotaibi | – | standard |
| M05 Sensors | Scalp EEG power spectra | Scalp EEG in Alharbi and Alotaibi | – | standard |
| M06 Processing and decoding | Dual attention and distribution alignment | Spatial and temporal features | Imagined word classification | standard |
| M07 Lexicon and LM | Three target classes | Fixed word pairs in Alharbi and Alotaibi | – | standard |
| M08 Output | Class prediction | Word class in Alharbi and Alotaibi | – | standard |
| M09 Confirmation | No live confirmation | – | – | not applicable |
| M10 Correction | No correction task | – | – | not applicable |
| M11 Reference construction | Sequence target | Assigned word in Alharbi and Alotaibi | – | standard |
| M12 Evaluation | Within-session folds | Subject-dependent trials | Held-out speakers for speech state | standard |
| M13 Device and cost | Deployment cost unspecified | – | – | not reported |

## Where the claims outrun the evidence

Table III gives a striking example. On a silent trial the target was /ma/ and the EEG classifier returned /ma/ [[1]](#ref-1). How often would that work for someone who produced no sound? The pooled score leaves that question open. The authors flag dependence between sessions for each patient. The gap compares means across sessions, so it also leaves open whether each patient benefited [[1]](#ref-1). The authors call for further study of residual muscle activity [[1]](#ref-1). One possibility is that the classifier uses muscle signals during audible attempts.

## What the field needs next

1. **M06** Compare attention with and without alignment on identical trials. Report silence separately and give per-patient scores for each target.
2. **M12** Reserve a whole day, then repeat with unseen patients. Record facial muscle activity and include trials where patients see the instruction but make no attempt.
3. **M11** Let patients choose a target privately and confirm it by a separate response before revealing the prediction.

## Questions for the authors

- How many silent trials contributed to each patient’s score for each class?
- Would the same alignment weight win if selected on earlier days alone?

## Appendix: literature search

### M06 articulation-alignment

Inclusion rule: look for EEG speech classification with evidence on how the model handles variation in articulation. Retain imagined words as a comparison for class identity.

The search scanned 8,995 folders covering 7,388 unique studies. Of these, 7,345 had model fields and a broad pattern match returned 10 unique candidates. Three matches shared a generic model category. It gives no count of confirmed alignment methods. The comparison uses the imagined word study [[2]](#ref-2) and the patient experiment [[1]](#ref-1).

### M12 within-session-evaluation

Inclusion rule: inspect EEG speech tasks that specify whether the same person or session appears in training and testing. Keep state labels distinct from word labels.

Across the same 8,995 folders and 7,388 unique studies, 6,960 had evaluation fields and a broad pattern match returned 27 unique candidates. Eight matches carried an executed evaluation label. These counts identify candidates. The comparison draws on the patient study [[1]](#ref-1), imagined words [[2]](#ref-2) and DAIS [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jo, H., Lee, J., Ko, E., Lee, S. “Recovering Intention from Distorted Speech in Patients Using EEG.” *arXiv*, 2026. arXiv:[2612.21568](https://arxiv.org/abs/2612.21568).
2. <a id="ref-2"></a>Alharbi, Y. F., Alotaibi, Y. A. “Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features.” *Life*, 2024, 14(11), 1501. doi:[10.3390/life14111501](https://doi.org/10.3390/life14111501). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach)
3. <a id="ref-3"></a>Dekker, B., Schouten, A. C., Scharenborg, O. “DAIS: The Delft Database of EEG Recordings of Dutch Articulated and Imagined Speech.” *ICASSP 2023*, 2023. doi:[10.1109/ICASSP49357.2023.10096145](https://doi.org/10.1109/ICASSP49357.2023.10096145).
