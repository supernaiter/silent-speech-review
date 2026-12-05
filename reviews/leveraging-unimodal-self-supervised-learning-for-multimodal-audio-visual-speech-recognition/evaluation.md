# Evaluator: a language model separate from the writer

Review: Pan et al., "Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition", ACL 2022 (doi:10.18653/v1/2022.acl-long.308; arXiv:2203.07996). Evaluated 2026-12-05 against the target's full text (ACL Anthology version, pp. 4491-4503) and the sources of every work the review cites for a number.

Findings: 17 (High 1, Medium 7, Low 9). The body is at 6,784 of 7,000 characters, so the fixes below should replace text, not add to it.

## Checked and confirmed (no finding)

- Version: the source is the ACL 2022 long paper itself (title, authors, venue and pages match the first page). arXiv v1 was submitted on 2022-02-24 and given a 2203 identifier, so first public 2022-03 is defensible. No cited work changes label if 2022-02 is used instead.
- AV-HuBERT (arXiv:2201.02184) v1 was submitted on 2022-01-05, inside the 2021-09 to 2022-09 window, so [concurrent] is correct. LiRA (arXiv 2021-06) and the global-local contrastive model (arXiv 2021-04) are prior.
- The target cites neither LiRA nor the global-local contrastive model. Its reference list names only Shukla et al. (2020) as self-supervised work on this task (Sec. 1, Sec. 2.1).
- LiRA: 38.8% LRS2 VSR WER, decoded with a Transformer LM trained on LRS2, LRS3 and LibriSpeech text (LiRA Sec. 3.5, Sec. 4.2, Table 2). Global-local contrastive: 45.0% (ResNet-50, K-AV-15K) and a MoCo ResNet-18 baseline at 71.5% (Table 1), trained with CTC and no LM.
- USR (NeurIPS 2024) LRS2 Table 6: 223 labelled and 1,759 unlabelled hours, no LM, VO 16.0%, AO 2.0%, AV 1.9%. USR 2.0 (ICLR 2026) LRS2 Table 8: 656 labelled and 2,649 unlabelled hours, no LM, VO 12.6%, AO 1.3%, AV 1.3%.
- Arithmetic: (2.6-1.9)/2.6 = 27%, (43.2-16.0)/43.2 = 63%, 60,000/1,759 = 34.1, (32.5-24.5)/32.5 = 24.6%, (58.0-33.5)/58.0 = 42.2%, (2.7-2.6)/2.7 = 3.7%.
- Target values: 2.6% AV and 2.7% AO clean (Table 3); 32.5% and 24.5% at 0 dB (Table 8); 3.4% AO and 68.9% VO at 28 h (Table 9); +2.3 points LRW and -5.8 points LRS2 WER from MoCo v2 (Tables 5, 7); 15.3% to 3.6% in the audio ablation (Table 6); training babble at 5 dB with probability 0.25 (Sec. 4.2); four A100 GPUs for one week (Sec. 4.2); no external LM (Sec. 4.2).
- Afouras et al. add 0 dB babble with probability 0.25 during training, then fine-tune audio-only and audio-visual models with 0 dB babble always added (Sec. 5.3). The review's description is correct.
- How-to-teach repeats each experiment 5 times and reports 95% confidence intervals. AV Taris reports a standard deviation over five random initialisations on LRS2 (see finding 12 for its scope).
- All six DOIs resolve at Crossref to the stated titles and authors: target, Conformer, LiRA, Afouras, Shukla and Sterpu. Pages 4491-4503, 7613-7617, 3011-3015, 6299-6303 and 1052-1064 match.
- Consistency: the published Efficient Conformer review gives the target's LRS2 result as 2.6% without an LM, which matches. The AV-HuBERT review labels LiRA [concurrent] relative to its own 2022-01 date, which is consistent with LiRA being prior here.
- No Japanese, Chinese or Korean text, and no model names, in the review, JSON files, plan or references.

## Findings

### 1. High: the 0 dB comparison with Afouras et al. pairs two different models
- Location: "Where the claims outrun the evidence", first bullet ("against 42.2% for [6] (58.0% to 33.5%, Table 8)").
- Evidence: In Afouras et al. Table 2 (noisy, no external LM), 58.0% is the TM-seq2seq audio-only row and 33.5% is the TM-CTC audio-visual row. The same-model pairs are TM-seq2seq 58.0% to 35.9% (38.1% relative) and TM-CTC 64.7% to 33.5% (48.2% relative). The target's Table 8 mixes the two models under one "Afouras et al. (2018a)" label: its clean values, 10.5% and 9.4%, are both TM-seq2seq. The review adopts that row without saying so. The direction of the review's point holds either way, since both same-model gains exceed 24.6%, but 42.2% is not the visual gain of any one Afouras system.
- Fix: Replace "42.2% for [6] (58.0% to 33.5%, Table 8)" with "38.1% (TM-seq2seq, 58.0% to 35.9%) or 48.2% (TM-CTC, 64.7% to 33.5%) for [6]". Add one clause that the target's Table 8 pairs TM-seq2seq audio-only with TM-CTC audio-visual. This is a defect of the paper and belongs in this section.

### 2. Medium: the AVSR gain is credited to the audio front end alone
- Location: Verdict, third sentence ("comes from the audio front end and its unlabelled hours, not from fusion"); the same wording is in the verdict position text.
- Evidence: Table 6 shows the wav2vec 2.0 (Libri-Light) front end reaching 3.6% audio-only WER, about level with the comparator's 3.7% AV. Hybrid CTC/attention training then adds 0.9 points to reach 2.7% (Sec. 4.4). On the target's own ablation, most of the 1.1-point margin over [3] depends on the decoder objective as well as the front end. "Not from fusion" is supported (2.6% against 2.7%). The attribution to the front end alone is not.
- Fix: Write "comes from the audio pipeline (wav2vec 2.0 front end plus hybrid CTC/attention training, Table 6), not from fusion", and change the verdict position text to match.

### 3. Medium: the lip-reading comparison mixes LM conditions and leaves out the no-LM comparator
- Location: Verdict, fourth sentence ("43.2% visual-only WER trails uncited self-supervised lip reading, 38.8% with an LM [4]"), and the M03 paragraph on LiRA and [8].
- Evidence: LiRA decodes with a Transformer LM. The target uses none, and argues itself that a Transformer LM was worth 4.5 points to the Conformer comparator (Sec. 4.3). The only cited self-supervised result without an LM, 45.0% for [8] (CTC head, no LM), is worse than the target's 43.2%. LiRA's own supervised baseline with a curriculum reaches 39.1% (LiRA Table 2), so LiRA's self-supervised gain is 0.3 points. The 38.8% against 43.2% gap therefore says little about self-supervised pre-training. The claim that the paper misses LiRA as a citation is correct.
- Fix: Write "trails LiRA's 38.8% with a Transformer LM [4] but beats the 45.0% of [8] without one". In the M03 paragraph, state that [8] used no LM. Drop "the visual half is weak" as a conclusion drawn from LiRA; keep it on Table 9 and the MoCo control (findings 4 and 17).

### 4. Medium: an image-initialised lip-reading front end exists before the target but is missing from the count and the argument
- Location: Appendix, M03 (the whole-population figures report self-supervised and MoCo/SimCLR/BYOL hits but no ImageNet figure); "Where the claims outrun the evidence", second bullet ("ImageNet initialisation without self-supervision is untested").
- Evidence: The topic audit records 27 prior ImageNet hits in the 605-study population. The Appendix neither reports them nor classifies them. One of them, Weng and Kitani (BMVC 2019, arXiv:1905.02540), inflates ImageNet-pretrained 2D weights into an I3D lip-reading front end and reports a gain on LRW. That is prior evidence that image-pretrained initialisation helps lip reading. It bears on the authors' Sec. 1 statement that whether single-frame pre-trained visual models "could work for AVSR remains unknown", and it makes the missing supervised-ImageNet control a more pointed criticism.
- Fix: In the Appendix, report "ImageNet 27 hits (pattern match), N initialise the visual front end on reading", giving N with its denominator, or state that they are unclassified. Cite Weng and Kitani as prior in the second bullet, for example: "ImageNet initialisation had already helped word-level lip reading [n]; the paper has no such control."

### 5. Medium: labelled hours are misstated for the target against both comparators
- Location: Verdict, last sentence ("from the same LRS2 labels"); M03 State of the art ("With LRS2 labels only, USR gives ..."); M12 paragraph ("the main comparator used 380 labelled hours [7], the target adds 60,000 unlabelled audio hours [5]").
- Evidence: The target trains its visual front end on LRW word labels (157 h, Sec. 4.1, Sec. 3.6) as well as on LRS2 (224 h). That is about 380 labelled hours, the same budget USR 2.0's Table 8 gives the Conformer comparator (380 h = LRS2 + LRW). USR's table lists the target at 223 h, leaving out LRW. USR itself uses 223 h. "The same LRS2 labels" therefore understates the target's labelled data: USR reaches 1.9% and 16.0% with fewer labels than the target, which strengthens the review's point.
- Fix: Write "from 223 labelled hours, against the target's 224 h of LRS2 plus 157 h of LRW". In M12, write "both use about 380 labelled hours (LRS2 plus LRW); the target adds 60,000 unlabelled audio hours".

### 6. Low: the M12 state-of-the-art cell suggests the 1.3% result carries a spread
- Location: 13-components table, M12 State of the art ("[7] 1.3%; seeds reported"); M12 State of the art sentence.
- Evidence: USR 2.0 reports mean and standard deviation over three seeds only for LRS3 low-resource Base models (Table 13, Fig. 8). The LRS2 Huge result (1.3%) is reported without spread, and the paper fixes the seed to 42 (training resources paragraph). The prose qualifies this ("for its low-resource models"); the table cell does not.
- Fix: Change the cell to "[7] 1.3%, no spread (seeds only for LRS3 low-resource models)". In the prose, add "LRS3" before "low-resource models".

### 7. Medium: banned wording in the Appendix, the appended topic-table entry and the notes
- Location: Appendix, M03 inclusion rule ("prior and [concurrent] hits read as ..."); the inclusion rule appended under this review in the M03 topic table, same wording; notes entry t66 condition field.
- Evidence: The Appendix and the appended M03 inclusion rule use the banned phrase built on "snippets". The notes entry t66 condition field uses the past tense of "audit", which is also on the banned list.
- Fix: Write "prior and [concurrent] hits read in the matching passage and classified as used or mentioned" in both the Appendix and the appended table entry. Rewrite t66's condition as "Speaker overlap and subject-level generalization are not reported".

### 8. Medium: a [concurrent] work is recorded as a prior in the appended M03 table entry
- Location: The M03 topic-table read entries appended for this review.
- Evidence: The entry for arXiv:2201.02184 (AV-HuBERT, first public 2022-01) carries role "prior". The review text labels it [concurrent], which is correct. The published table would show a [concurrent] work as a deciding prior, against the rule that [concurrent] works are not prior work.
- Fix: Relabel the entry to match the review: role "concurrent", or a deciding-comparator role with timing "concurrent".

### 9. Low: two quotations change the source's capitalisation
- Location: "Where the claims outrun the evidence", second bullet ("Self-supervised learning is actually functioning") and fourth bullet ("The overall training time has been decreased").
- Evidence: The source reads "which implies that self-supervised learning is actually functioning in better represent the lip movement" (Sec. 4.4) and "and the overall training time has been decreased" (Sec. 1). Both are lower-case in mid-sentence.
- Fix: Quote "self-supervised learning is actually functioning" and "the overall training time has been decreased", or mark the changed letter with brackets: "[S]elf-supervised", "[T]he".

### 10. Low: the training-time point leaves out the authors' second statement
- Location: "Where the claims outrun the evidence", fourth bullet.
- Evidence: Sec. 4.4 also says "using MoCo v2 front-end could significantly reduce the training time". This is likewise not quantified: no time or epoch figures are given. The bullet cites only Sec. 1 and the hardware line in Sec. 4.2.
- Fix: Write "... (Sec. 1; repeated without figures in Sec. 4.4) is not measured".

### 11. Low: the review says LRW was used for the 28-hour visual model, which the paper does not state
- Location: "Where the claims outrun the evidence", third bullet ("with 157 LRW hours still used").
- Evidence: Table 9 and Sec. 4.4 name only "LRS2 train set (28)". Neither says whether the LRW-trained front end was kept for that model. The pipeline makes this likely (Sec. 3.6), but it is the reviewer's reading.
- Fix: Mark it "(inference)", or move it to Questions for the authors ("Was the LRW stage kept for the 28-hour models?").

### 12. Low: the AV Taris spread is not a WER spread
- Location: Appendix, M12 ("spread reported on reading 2 ([10]; arxiv-2012.07467)"); M12 Usual approach.
- Evidence: AV Taris reports a standard deviation over five initialisations for character error rate and word-count loss in a word-counting experiment (text at its Fig. 2), not for its LRS2 WER results. How-to-teach reports 95% intervals on its WER results.
- Fix: Write "spread over runs reported by 2 (one on WER with 95% intervals [10], one on CER in an auxiliary experiment)", or count 1 of 13 for WER spread and say so.

### 13. Low: the M03 denominator is the full AVSR history and the table mislabels it
- Location: M03 Usual approach ("99 of 99 prior AVSR studies"); 13-components table, M03 ("pattern match 99").
- Evidence: The 99 prior AVSR studies include HMM-era systems from 2001 to 2017, which predate wav2vec 2.0 and MoCo v2, so the absence is trivially true for most of them. The deep, LRS2-era subset, the 13 prior LRS2 AVSR studies already counted for M12, is the more informative denominator. Also, 99 is a population size with 0 users on reading, not 99 pattern matches. The table label "pattern match 99" reads as 99 hits.
- Fix: Add "(0 of the 13 prior LRS2 AVSR studies)" in M03. Relabel the table count as the population (for example "0 of 99 prior AVSR studies, pattern match then read").

### 14. Low: deciding works appear as bare wiki ids instead of references
- Location: Appendix, M03 ("arxiv-2201.01763, arxiv-2202.07428") and M12 ("arxiv-2012.07467").
- Evidence: These works decide the [concurrent] count (2 of 12 joint audio-visual designs) and the M12 spread count. arXiv:2201.01763 has its own published review. As bare ids they give the reader no author, year or link.
- Fix: Cite them as numbered references with [concurrent] or prior labels (Shi et al. 2022, Robust Self-Supervised AVSR; Zhang et al. 2022, contextually fused AV representations; Sterpu and Harte 2020, AV Taris).

### 15. Low: "34 times fewer unlabelled hours" and "self-supervision" understate how USR differs
- Location: Verdict, last sentence ("unified audio-visual self-supervision"); M03 State of the art ("34 times fewer unlabelled hours").
- Evidence: USR combines self-supervised pre-training with greedy pseudo-labelling of the unlabelled set (USR abstract, Sec. 6). Its 1,759 hours are in-domain audio-visual speech (LRS3 plus VoxCeleb2). The target's 60,000 hours are audio-only audiobooks, plus 1.28M still images. The hours ratio mixes modality and domain, and "self-supervision" leaves out the semi-supervised part.
- Fix: Write "unified self- and semi-supervised training" and "from 34 times fewer, but in-domain audio-visual, unlabelled hours (inference)".

### 16. Low: the Afouras reference gives the early-access year with no volume or pages
- Location: References, [6].
- Evidence: Crossref gives IEEE TPAMI vol. 44, pp. 8717-8727, issue date 2022, for doi:10.1109/TPAMI.2018.2889052. The reference gives 2018 with no volume or pages. The DOI itself is correct.
- Fix: Write "IEEE TPAMI 44, 8717-8727 (2022; early access 2018)", or keep 2018 and add "early access".

### 17. Medium: the authors' own caveats on the visual front end are presented as the review's findings
- Location: Verdict ("The visual half is weak ..."); "Where the claims outrun the evidence", second and third bullets.
- Evidence: The authors themselves say that "self-supervised model in audio modality has an even larger improvement than that of the visual counterpart". They give two reasons: ImageNet's 1.28M images are "roughly equivalent to 14 hours silent video", and MoCo v2 has "no pre-training steps to model the temporal correlation between frames" (Sec. 4.5). They also name temporal visual and cross-modal self-supervision as future work (Sec. 4.5). The review credits only the Sec. 4.4 low-resource concession and the Sec. 4.3 LM caveat.
- Fix: Add a short credit, for example "The authors concede that the visual gain is the smaller one and lacks temporal pre-training (Sec. 4.5)". Then keep as the review's own points what goes beyond that: the missing supervised-ImageNet control, the Table 9 gap and the uncited priors. Also quote the first-use claim in full with its hedge, "To our best knowledge, this is the first work that successfully applies unimodal pre-trained models in the multimodal setting of AVSR" (Sec. 1).

## Verdicts

- M03 standard: supported. 0 of 99 prior AVSR studies use self-supervised pre-training; 2 of 12 [concurrent] AVSR studies use joint audio-visual pre-training and none transfers unimodal front ends. One test set, no spread, so the rule for ahead is not met. The denominator wording needs fixing (finding 13).
- M12 standard: supported. 11 of 13 prior LRS2 AVSR studies report no spread on reading (the scope of AV Taris is in finding 12).
- No verdict changes are needed. Findings 1 to 5 change numbers and attributions in the Verdict and the M03 and M12 sections.
