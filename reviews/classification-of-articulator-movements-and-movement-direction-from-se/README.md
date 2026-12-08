# Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity

Salari, Freudenburg, Branco, Aarnoutse, Vansteensel, Ramsey. Scientific Reports 9:14165, 2019. [doi:10.1038/s41598-019-50834-5](https://doi.org/10.1038/s41598-019-50834-5)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | S a m e   c u e d   r u n s   o f   a c t u a l   m o v e m e n t s   g i v e   t e m p l a t e s   a n d   t e s t   t r i a l s | No separate training-time action |  | ● Standard (Templates come from the same run's training folds.) |
| M02 Teacher signal | N o n e ;   i n s t r u c t e d   c u e   l a b e l s | Class labels only |  | ● Standard (No auxiliary training signal.) |
| M03 Train / calibrate | P e r - p a r t i c i p a n t ,   p e r - r u n   t e m p l a t e s ;   e l e c t r o d e   s e l e c t i o n   i n s i d e   t r a i n i n g   f o l d s | Per-subject training |  | ● Standard (No calibration across runs or participants.) |
| M04 Use-time act | F o u r   o v e r t   n o n - s p e e c h   a r t i c u l a t o r   m o v e m e n t s ;   f o u r   t o n g u e   d i r e c t i o n s | Orofacial movement sets or speech kinematics, tie | 2 of 2 | ● Standard (Group's fMRI set moved to HD-ECoG; discrete tongue directions new, repeated in three participants and two variants.) |
| M05 Sensing | H D - E C o G ,   3 - 4   m m ,   6 4   o r   1 2 8   e l e c t r o d e s ;   s i g n i f i c a n c e   f i l t e r ;   p a t c h - s i z e   s w e e p | Data-driven filter before decoding | 4 of 4 | ● Standard (Contiguous patch sweep has no prior; its size claim depends on the M12 estimate; density credit untested.) |
| M06 Decoding | C l a s s - m e a n   H F B   t e m p l a t e   c o r r e l a t i o n ,   s p a t i a l   o r   s p a t i o - t e m p o r a l | Group's template classifier lineage |  | ● Standard (Same classifier family as the group's phoneme and hand-gesture decoders.) |
| M07 Runtime aids | N o n e ;   c l o s e d   f o u r - c l a s s   s e t s | No lexicon |  | ● Standard (Movement classes, no language model.) |
| M08 Output | O n e   m o v e m e n t   c l a s s   p e r   t r i a l ,   o f f l i n e | Class label |  | ● Standard (Discrete labels.) |
| M09 Confirmation | N o n e   ( o f f l i n e ) | Offline study |  | – Not applicable (No online use.) |
| M10 Correction | N o n e   ( o f f l i n e ) | Offline study |  | – Not applicable (No online use.) |
| M11 Eval reference | I n s t r u c t e d   c u e s ;   c l o s e d - m o u t h   p e r f o r m a n c e   u n o b s e r v e d | Cue labels |  | ● Standard (No trials excluded for performance.) |
| M12 Evaluation | 1 0 - f o l d   C V   w i t h   f o l d - i n t e r n a l   s e l e c t i o n ;   a r e a   m a x i m a   o v e r   p o s i t i o n s   o n   s c o r e d   t r i a l s | Selection kept off scored data or not stated, tie | 3 of 3 | ▼ Behind (Best comparable work keeps selection off scored data; the area estimate picks and scores positions on the same trials.) |
| M13 Hardware & limits | E p i l e p s y   m o n i t o r i n g   a n d   o n e   i n t r a o p e r a t i v e   s e s s i o n ;   a c t u a l   m o v e m e n t s | Offline clinical recording |  | ● Standard (No paralysed participant or online test.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the task (M04), sensors (M05) and validation (M12). The task is standard: it moves the group's 7 T fMRI movement set [[2]](#ref-2) to HD-ECoG, and Kern et al. had decoded natural orofacial behaviours from ECoG [[3]](#ref-3) six weeks before submission, uncited. Discrete tongue-direction classes appear in none of the 4 prior decoders (Appendix), though Conant et al. regressed tongue kinematics [[4]](#ref-4). The patch-size sweep has no precedent among 11 prior subset decoders (Appendix), but its size claim rests on M12. The validation is behind for the abstract's "ca. 1 cm²": main accuracies keep selection inside training folds, but the area figure is the best position per size, chosen and scored on the same trials, where the group's hand-gesture study had claimed accuracy "regardless of the grid position" [[5]](#ref-5).

## Against the field, component by component

### M04 Use-time action: articulator and tongue-direction movements

**Usual approach:** of 4 prior neural decoders of articulator or orofacial movements, 2 decode orofacial movement sets, cued [[2]](#ref-2) or natural behaviours including speech [[3]](#ref-3), and 2 decode gestures or kinematics during speech (term search, Appendix). None of the 4 classifies discrete directions of one articulator (Appendix); Conant et al. regress tongue position and velocity during vowels [[4]](#ref-4).

**State of the art:** Willett et al. (2023) [later] classify 33 attempted orofacial movements at 92% offline (chance about 3%, inference) from two area-6v arrays in one participant with ALS [[6]](#ref-6); the target reports 92.19% for four actual movements, chance 25% (Fig. 1).

The task was built to "replicate earlier fMRI findings by Bleichner et al." (Methods), at ca. 90% by the target's account (Introduction). The tongue result repeats across three participants (84.58%, Fig. 1), an outside-mouth variant (80.00%, n = 2) and one second run (76.25%), but closed-mouth performance "could not be accurately assessed" (Results). Verdict: standard.

### M05 Sensors: HD grids and patch size

**Usual approach:** a data-driven filter before decoding in 4 of 11 prior channel-subset decoders (term search, Appendix), as in the group's phoneme decoder [[7]](#ref-7). None of the 11 sweeps contiguous patches (Appendix); the group's hand-gesture study used random electrode combinations [[5]](#ref-5).

**State of the art:** Offenberg et al. (2026) [later], same group, find 32-electrode subgrids of 325 to 561 mm² match full HD grids for 12 spoken words (76% against 75%, chance 16.7%, 8 participants, offline) [[8]](#ref-8).

The authors credit HD spacing because 1-cm grids "most likely hampers" discrimination (Discussion), untested here and in [[7]](#ref-7). Verdict: standard.

### M12 Evaluation: selection kept off scored trials

**Usual approach:** of 8 prior data-driven selectors, 3 keep selection off scored data, 3 do not state it and 2 select on scored data (term search, Appendix). The main decoder selects significant electrodes "only based on the training set" (Methods).

**State of the art:** Alba Diaz et al. (2026) [later] select MEG sensors on the training set and test on a chronological hold-out: 7.4 sensors give 85.8% against 62.1% with all 203 (binary, chance 50%, 7 participants) [[9]](#ref-9).

For area, the paper takes the "maximum accuracy score per grid size (best of all sampled locations)" with leave-one-trial-out scoring (Methods), so 0.62 cm² (>70%) and 1.18 cm² (>80%) are maxima over many positions (Fig. 3), biased upward because the same trials choose and score the position. Martin selected in an inner loop [[10]](#ref-10), and Kern et al. skipped preselection to avoid "exaggerated results" [[3]](#ref-3). The group kept the design in 2020 [[11]](#ref-11) [later]. Verdict: behind against best comparable work (3 priors keep selection off scored data, best read [[10]](#ref-10)), not typical practice, which is a tie.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Same cued runs of actual movements give templates and test trials | No separate training-time action | – | standard |
| M02 Training-only supervision | None; instructed cue labels | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant, per-run templates; electrode selection inside training folds | Per-subject training | – | standard |
| M04 Use-time action | Four overt non-speech articulator movements; four tongue directions | Orofacial movement sets or speech kinematics, tie (pattern match 2) | [[6]](#ref-6) (2023): 33 attempted orofacial movements, 92%, offline, intracortical | standard |
| M05 Sensors | HD-ECoG, 3-4 mm, 64 or 128 electrodes; significance filter; patch-size sweep | Data-driven filter before decoding (pattern match 4) | [[8]](#ref-8) (2026): 12 words, 32-electrode subgrid of 325 to 561 mm², 76% | standard |
| M06 Processing and decoding | Class-mean HFB template correlation, spatial or spatio-temporal | Group's template classifier lineage | – | standard |
| M07 Lexicon and LM | None; closed four-class sets | No lexicon | – | standard |
| M08 Output | One movement class per trial, offline | Class label | – | standard |
| M09 Confirmation | None (offline) | Offline study | – | not applicable |
| M10 Correction | None (offline) | Offline study | – | not applicable |
| M11 Reference construction | Instructed cues; closed-mouth performance unobserved | Cue labels | – | standard |
| M12 Evaluation | 10-fold CV with fold-internal selection; area maxima over positions on scored trials | Selection kept off scored data or not stated, tie (pattern match 3) | [[9]](#ref-9) (2026): training-set-only MEG selection, 85.8% binary | behind |
| M13 Device and cost | Epilepsy monitoring and one intraoperative session; actual movements | Offline clinical recording | – | standard |

## Where the claims outrun the evidence

- Area (M05, M12). Methods state best-of-positions; the Abstract's "ca. 1 cm²" drops it (Fig. 3). The 80% tongue area (1.05 cm²) averages the two subjects who reached 80%.
- BCI extension (M04, M13). The Discussion's extension of a home BCI with these classes rests on offline actual movements (Table 1); the authors call for attempted movements and real-time tests [[1]](#ref-1).
- Larynx class (M04). "mmm" is the only voiced movement; its fundamental can fall in the 60–130 Hz band for low voices (inference), against the authors' aim to exclude own-speech audition, and no audio control is reported [[1]](#ref-1).

## What the field needs next

- M12: select the patch on run 1 and test it on run 2 for the two subjects with second runs (Table 1).
- M05: subsample the HD grids to 1-cm spacing and repeat the classification.
- M04: tongue directions as an extra control dimension in an online test with attempted movements.

## Questions for the authors

- How was p < 0.001 for classification computed?
- Was electrode significance re-estimated inside each leave-one-trial-out fold of the patch analysis?
- Was audio recorded during "mmm" trials?

## Appendix: literature search

**Setting.** M04 counts human neural decoders of articulator or orofacial movements. M05 and M12 reuse the published channel-subset population (speech and articulator-movement decoders from EEG, MEG, ECoG or intracortical recordings that decode from a channel subset), because the articulator-movement population holds fewer than three prior decoders with any subset design. Target first public 2019-10 (Scientific Reports, 2019-10-02; no preprint): prior before 2019-04, [concurrent] 2019-04 to 2020-04, [later] after.

**M04 neural-articulator-movement-classification** (new topic). Inclusion rule: human studies that classify or regress lip, jaw, tongue, larynx or facial movements (non-speech movements, facial expressions, or articulatory gestures and kinematics during speech) from fMRI, EEG, MEG, ECoG, sEEG or intracortical recordings; phoneme, word or sentence decoders without an articulator-movement target, encoding or mapping without a decoder, perception of seen articulation, non-neural sensors, non-human recordings, reviews and limb motor-imagery paradigms with a single tongue class excluded; versions merged by title. Counts: slot-filled 5,595 unique studies; term search (neural term with articulator, orofacial, facial-expression, gesture or kinematics terms in slot records; classify or decode within one sentence of such movement terms in source texts, reference lists removed) 79 unique studies in slot records and 159 further source-text matches, each with a decision. Included: 14 studies with source text, the target among them, plus Bleichner et al. 2015 from the target's reference list (ref. 18), counted from the target's own account. Prior 4 (Bleichner et al. 2015, fMRI; Conant et al. 2018 and Mugler et al. 2018, ECoG during speech; Kern et al. 2019, ECoG), [concurrent] 2 (Anumanchipalli et al. 2019; Correia et al. 2020), [later] 8. Prior designs: orofacial movement sets 2 (cued non-speech; natural behaviours including speech), gestures or kinematics during speech 2 (Mugler et al. classify gesture types [[12]](#ref-12); Conant et al. regress continuous tongue position and velocity [[4]](#ref-4)), discrete direction classes of one articulator 0; [later]: imagined tongue directions from EEG 1 (2026). Same-group earlier designs: fMRI articulator movements (2015), HD-ECoG hand gestures (2017), phonemes (2018), vowels (Salari et al. 2018); [later] facial expressions (2020). Recall sample: 30 source-text matches, 2 included (the target and one [later] study), no prior. Known-item recall 1.0 (6 seeds). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[12]](#ref-12), [[6]](#ref-6).

**M05 neural-speech-channel-subset-selection** (published table, reused). Inclusion rule: published rule, unchanged; counted at the target time. Counts: slot-filled 7,329 unique studies; term search 37 unique studies in slot records, 410 further source-text matches (published decisions). At the target time 11 prior unique studies, 6 [concurrent]. Prior subset designs: data-driven filter before decoding 4, single-channel ranking or decoding 3, anatomical subset a priori 2, embedded sparse selection 1, wrapper forward selection 1; sweep over contiguous patches of increasing size 0 (term search over the 11 source texts for searchlight, sub-grid, grid size, cm2, square cm). Same-group earlier designs: significance filters (Ramsey et al. 2018; Salari et al. 2018); outside speech, random electrode combinations for hand gestures, with 80% from 2 cm² reported regardless of grid position [[5]](#ref-5). [later] same group: exhaustive contiguous 4 x 8 subgrids for 12 words [[8]](#ref-8), appended to the table as later work. Known-item recall 0.71 (published). Read in full: [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8).

**M12 neural-speech-channel-selection-validation** (published table, reused). Inclusion rule: published rule, unchanged; counted at the target time, with the target classified twice (main decoder; minimal-area estimate). Counts: slot-filled 6,960 unique studies; term search 37 unique studies in slot records. Of 11 prior studies, 8 select channels from data: kept off scored data 3 (Leuthardt et al. 2011, separate screening run; Yoshimura et al. 2016, EEG covert vowels, inside training folds; Martin 2017, inner loop), on scored data and stated 2 (Suppes et al. 1997 with an extreme order-statistic null; Kellis et al. 2010), not stated 3; a priori subsets 2; no preselection for the multivariate decoder 1 (Kern et al. 2019). A best-of-n null tests significance only and does not remove selection bias, so Suppes et al. are not counted as keeping selection off. Target: main decoder kept off scored data; minimal-area estimate on scored data. Known-item recall 0.8 (published). Read in full: [[10]](#ref-10), [[13]](#ref-13), [[3]](#ref-3), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Salari, E., Freudenburg, Z. V., Branco, M. P., Aarnoutse, E. J., Vansteensel, M. J., Ramsey, N. F. “Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity.” *Scientific Reports*, 2019, 9, 14165. doi:[10.1038/s41598-019-50834-5](https://doi.org/10.1038/s41598-019-50834-5). Target. Published 2019-10-02; received 2019-05-09. [wiki: doi-10.1038-s41598-019-50834-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-50834-5/article.md) [wiki: pmc-6775133-artic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6775133-artic/article.md) [wiki: pmc-6775133-articulclass](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6775133-articulclass/article.md) [wiki: pmc-6775133-smcartic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6775133-smcartic/article.md)
2. <a id="ref-2"></a>Bleichner, M. G., Jansma, J. M., Salari, E., Freudenburg, Z. V., Raemaekers, M., Ramsey, N. F. “Classification of mouth movements using 7 T fMRI.” *Journal of Neural Engineering*, 2015, 12(6), 066026. doi:[10.1088/1741-2560/12/6/066026](https://doi.org/10.1088/1741-2560/12/6/066026). Prior; same group; four non-speech articulator movements (lips, tongue, jaw, larynx) decoded with 7 T fMRI; cited by the target (ref. 18) as the design the Articulator Task replicates.
3. <a id="ref-3"></a>Kern, M., Bert, S., Glanz, O., Schulze-Bonhage, A., Ball, T. “Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production.” *Communications Biology*, 2019, 2, 118. doi:[10.1038/s42003-019-0360-3](https://doi.org/10.1038/s42003-019-0360-3). Prior (online 2019-03-26, six weeks before the target was received); four natural orofacial behaviours including speech, six participants, up to 85%; no preselection for multivariate decoding; not cited by the target. [wiki: doi-10.1038-s42003-019-0360-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-019-0360-3/article.md) [wiki: pmc-6435746-sparsemotor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6435746-sparsemotor/article.md)
4. <a id="ref-4"></a>Conant, D. F., Bouchard, K. E., Leonard, M. K., Chang, E. F. “Human Sensorimotor Cortex Control of Directly Measured Vocal Tract Movements during Vowel Production.” *The Journal of Neuroscience*, 2018, 38(12), 2955-2966. doi:[10.1523/JNEUROSCI.2382-17.2018](https://doi.org/10.1523/JNEUROSCI.2382-17.2018). Prior; regresses articulator kinematics, including tongue position and velocity, from vSMC during vowels. [wiki: pmc-5864145-vsmcvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5864145-vsmcvowel/article.md)
5. <a id="ref-5"></a>Branco, M. P., Freudenburg, Z. V., Aarnoutse, E. J., Bleichner, M. G., Vansteensel, M. J., Ramsey, N. F. “Decoding hand gestures from primary somatosensory cortex using high-density ECoG.” *NeuroImage*, 2017, 147, 130-142. doi:[10.1016/j.neuroimage.2016.12.004](https://doi.org/10.1016/j.neuroimage.2016.12.004). Prior; same group; template classifier for hand gestures; informative electrodes from random combinations of increasing number; 80% from 2 cm² regardless of grid position. [wiki: pmc-5322832-s1ecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5322832-s1ecog/article.md)
6. <a id="ref-6"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Later; state of the art for M04 (33 attempted orofacial movements, offline, two area-6v arrays, one participant with ALS). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
7. <a id="ref-7"></a>Ramsey, N. F., Salari, E., Aarnoutse, E. J., Vansteensel, M. J., Bleichner, M. G., Freudenburg, Z. V. “Decoding spoken phonemes from sensorimotor cortex with high-density ECoG grids.” *NeuroImage*, 2018, 180, 301-311. doi:[10.1016/j.neuroimage.2017.10.011](https://doi.org/10.1016/j.neuroimage.2017.10.011). Prior; same group; significance filter before a template classifier on HD-ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids) [wiki: doi-10.1016-j.neuroimage.2017.10.011](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.neuroimage.2017.10.011/article.md) [wiki: pmc-6433278-hdecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6433278-hdecog/article.md)
8. <a id="ref-8"></a>Offenberg, E. C., Berezutskaya, J., Müller, L., Freudenburg, Z. V., Ramsey, N. F., Vansteensel, M. J. “Optimal positioning and size of high-density electrocorticography grids for speech brain-computer interfaces.” *Clinical Neurophysiology*, 2026, 190, 2111940. doi:[10.1016/j.clinph.2026.2111940](https://doi.org/10.1016/j.clinph.2026.2111940). Later (bioRxiv 2025-03); same group; state of the art for M05 (32-electrode subgrids for 12 spoken words). [later] [wiki: doi-10.1016-j.clinph.2026.2111940](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.clinph.2026.2111940/article.md)
9. <a id="ref-9"></a>Alba Diaz, P. A., Kwon, J., Berstis, K., Weed, M., Ferrari, P., Wang, J. “Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication.” *Frontiers in Human Neuroscience*, 2026, 20, 1925703. doi:[10.3389/fnhum.2026.1925703](https://doi.org/10.3389/fnhum.2026.1925703). Later; state of the art for M12 (sensor selection on the training set only, chronological hold-out). [later] [wiki: pmc-13642280-megsensor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensor/article.md) [wiki: pmc-13642280-megopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megopt/article.md) [wiki: pmc-13642280-megsens](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsens/article.md) [wiki: pmc-13642280-megsensors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensors/article.md) [wiki: pmc-13642280-megsensorset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensorset/article.md) [wiki: pmc-13642280-megspk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megspk/article.md)
10. <a id="ref-10"></a>Martin, S. “Understanding and Decoding Imagined Speech using Electrocorticographic Recordings in Humans.” *École Polytechnique Fédérale de Lausanne, PhD thesis 7740*, 2017. doi:[10.5075/epfl-thesis-7740](https://doi.org/10.5075/epfl-thesis-7740). Prior; deciding prior for M12 (electrode features chosen by forward selection inside an inner cross-validation loop, Sec. 3.3.4). [wiki: doi-10.5075-epfl-thesis-7740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5075-epfl-thesis-7740/article.md)
11. <a id="ref-11"></a>Salari, E., Freudenburg, Z. V., Vansteensel, M. J., Ramsey, N. F. “Classification of Facial Expressions for Intended Display of Emotions Using Brain-Computer Interfaces.” *Annals of Neurology*, 2020, 88(3), 631-636. doi:[10.1002/ana.25821](https://doi.org/10.1002/ana.25821). Later; same group; maximum searchlight accuracy over grid locations for five facial expressions. [later] [wiki: pmc-7496460-facebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7496460-facebci/article.md)
12. <a id="ref-12"></a>Mugler, E. M., Tate, M. C., Livescu, K., Templer, J. W., Goldrick, M. A., Slutzky, M. W. “Differential Representation of Articulatory Gestures and Phonemes in Precentral and Inferior Frontal Gyri.” *The Journal of Neuroscience*, 2018, 38(46), 9803-9813. doi:[10.1523/JNEUROSCI.1206-18.2018](https://doi.org/10.1523/JNEUROSCI.1206-18.2018). Prior; classifies articulatory gesture types during speech. [wiki: doi-10-1523-jneurosci-1206-18-2018](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10-1523-jneurosci-1206-18-2018/article.md)
13. <a id="ref-13"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; deciding prior for M12 (best-sensor accuracy tested against an extreme order-statistic null). [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)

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
- [`components/M04/neural-articulator-movement-classification.csv`](../../components/M04/neural-articulator-movement-classification.csv): M04 topic "neural-articulator-movement-classification", every candidate paper with its decision (5595 slot-filled, 79 pattern match, usual design in 2, 4 read in full)
- [`components/M05/neural-speech-channel-subset-selection.csv`](../../components/M05/neural-speech-channel-subset-selection.csv): M05 topic "neural-speech-channel-subset-selection", every candidate paper with its decision (7329 slot-filled, 37 pattern match, usual design in 7, 8 read in full)
- [`components/M12/neural-speech-channel-selection-validation.csv`](../../components/M12/neural-speech-channel-selection-validation.csv): M12 topic "neural-speech-channel-selection-validation", every candidate paper with its decision (6960 slot-filled, 37 pattern match, usual design in 5, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text (M11) is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers (M12).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote (M06) is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation (M12) is behind: no chance, spread or separate selection data.
- [Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts](../deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts/) (2019). Decoder (M06) standard: covariance input and CNN-LSTM-autoencoder hierarchy are the group's AAAI-19 design. Evaluation (M12) behind: no chance reference for the LOSO results.
- [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/) (2019). Unit selection (M06) and own-voice concatenation (M08) are standard: an EMG design new to ECoG, never compared on its folds; 4-choice test (M12) on 30 best words; naturalness unmeasured.
- [Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG](../hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg/) (2019). M06 standard: deep CNN+LSTM hierarchy absent from 14 priors but unablated, on the baseline's covariance input. M12 behind: one validation split vs copied 10-fold baselines, no spread or chance.
- [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/) (2019). Dorsal hand-knob arrays (M05) are ahead: no prior speech decoder read them, two participants; the SVM (M06) and trial-level split (M12) are standard; overt-speech confounds untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
