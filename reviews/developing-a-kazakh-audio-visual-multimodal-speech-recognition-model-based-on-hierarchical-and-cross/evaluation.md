Evaluator: a language model separate from the writer

# Evaluation: developing-a-kazakh-audio-visual-multimodal-speech-recognition-model-based-on-hierarchical-and-cross

Target: wiki pid mdpi-info17-756-kazakh-avsr (Information 17(8):756, received 17 June 2026, published 6 August 2026). The wiki source (sc_text.txt, MDPI PDF v1, sha256 ddc5e2b2…) is the target article itself, so the version check passes. The work dir is /home/user/lw/developing-a-kazakh-audio-visual-multimodal-speech-recognition-model-based-on-hierarchical-and-cross/.

Checked and correct: 43.1/31.2 (Table 4); 46.8 MLCA-AVSR reimplementation and the 3.7-point lead (Sec. 3.1); 64.2 vs 60.5 audio baselines; 32.9% and 28.8% relative; the MSI arithmetic (32.81/26.19 from rounded values against 32.87/25.89 from the Table 4 means); Table 6 clean column 64.0/43.0; AdamW (Sec. 2.5) against Adam (Table 3); the abstract quote on reverberation and overlap, and the Sec. 4.3 concession; the [4] Table 1 numbers (en-only 16.2 zh, 35.9 es; monolingual 22.6, 47.2; 1,333 h vs 65 h); [9] Table 2 (54% vs 49%); [3] Table 1/2 Eval CER 27.3 to 24.1 and 29.13% cpCER; QazLip DOI, title, Scientific Data 12:1900, published 2025-12-03 (eight months before the target, so prior is correct); the Petridis 2018 DOI.

## Findings

1. **major. Standing: "first Kazakh audio-visual speech recogniser" is contradicted by an earlier multilingual AVSR system that the collection holds and the review's own M03 audit counts.**
   Text at fault: Verdict s1 "This is the first Kazakh audio-visual speech recogniser … with no earlier Kazakh system to compare"; verdict.json `short` "First Kazakh audio-visual recogniser"; `standing.basis` "No earlier Kazakh AVSR system exists"; Appendix "Kazakh or other Turkic AVSR decoders: 0 prior".
   Evidence: Zero-AVSR (Yeo et al., arXiv 2503.06273, first public 2025-03, 17 months before the target) trains its audio-visual recogniser on the MARC corpus of 82 languages, which has 3.8 h of Kazakh video (MARC statistics table: "Northwestern 56 Kazakh kaz 3.8"), plus Turkish (50.6 h), Azerbaijani, Kyrgyz and Uzbek. It is in the M06 population (decision "include", prior, labelled single_fusion_stage) and in the M03 transfer list (`transfer_pids`), but the Kazakh mention sits in the appendix table after the references, which the main-text keyword step drops. Zero-AVSR reports no Kazakh WER or CER, so the target is still the first *reported* Kazakh AVSR result and the first Kazakh-specific AVSR corpus and system.
   Fix: write "the first Kazakh-specific audio-visual recogniser with a reported Kazakh result: … Zero-AVSR (2025) already trains on 3.8 h of Kazakh video among 82 languages but reports no Kazakh score". Change `short`, `standing.basis` and the Appendix line to match ("Turkic AVSR decoders with a reported Turkic result: 0 prior; multilingual AVSR trained on Turkic video: 1, Zero-AVSR"). Add Zero-AVSR as a reference.

2. **major. M06 "ahead by design": the deciding prior CMFE is missing and wrongly labelled. It fuses at several layers and builds a memory concatenated from all earlier fusion layers to reduce forgetting.**
   Text at fault: Verdict "5 of 235 earlier AVSR decoders fuse at several depths and none gives each fusion level a memory of all earlier levels"; M06 "The memory survives the closest priors"; Appendix "Multi-level fusion: 5 prior … Memory of all earlier fusion levels: 0 prior"; table "One fusion stage, of 235 (230)".
   Evidence: Dai et al., "Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder", ICME 2023 (doi:10.1109/ICME55011.2023.00447; arXiv 2308.08488), is in the collection and in the population, where it is labelled `single_fusion_stage`. Its Sec. II-C describes "N early fusion layers and M late fusion layers", each with cross-attention, and says: "After the nth fusion layer, all video embedding elements from each early fusion layer are concatenated over the channel dimension and projected into a 512-dimension overall visual memory X_V^O for late fusion" (Eq. 3). It adds: "This multiple-fusion design is aimed at reducing forgetfulness and making full use of modality complementarity in different layers." That is a concatenated memory of all earlier fusion levels, the target's Eq. 6 idea, fed forward to later fusion levels. The target's version differs in being bidirectional and regrown at every level, which is a narrower novelty than "none". A second mislabel is DCIM-AVSR (arXiv 2409.00481, 2024-09): "from each layer of the visual modality are integrated with the audio modality through the DCIM module" (five interaction modules). It is also labelled single_fusion_stage. MLCA-AVSR itself cites a third earlier multi-level system, the XMU MISP2022 system (Li et al., ICASSP 2023, "explored the usage of multi-level modal features"), which is not in the collection. So multi-level fusion is at least 7 of 235, not 5, and cross-level memory is at least 1 prior, not 0. The fulltext regex (`(outputs?|…) (of|from) all …`, `dense(ly)? … fusion`) cannot match "overall visual memory" or "each early fusion layer … concatenated", so the absence claim rests on wording the terms miss.
   Fix: relabel 2308.08488 and 2409.00481 as multi-level fusion and 2308.08488 as cross-level memory (one-directional, one aggregation point), recount (≥7 multi-level, 1 memory), and name CMFE as the closest prior in M06. Then either downgrade M06 to `standard` or keep `ahead` only with a narrowed wording ("the first to regrow a bidirectional memory of all earlier levels at every fusion level; CMFE (2023) already pooled all early-layer visual outputs into one memory for its late layers"). Either way, M06 must say that the memory is never isolated (finding 3), which under the writer lessons ("a novel component shown once is standard") argues for `standard`.

3. **major. M06/M03: the review argues against the paper's own AV-HuBERT row without mentioning it, and its M03 next experiment is largely already in Table 4.**
   Text at fault: "M03: replace the ImageNet ViT with an English-pretrained audio-visual encoder such as AV-HuBERT [6] fine-tuned on QazAVSR"; M03 "Verdict: behind, against the best comparable work".
   Evidence: Sec. 2.5 item 2 lists "AV-HuBERT (Multimodal Baseline): A leading multimodal architecture adapted for Kazakh", and Table 4 gives it 34.5 CER / 49.1 WER, 6 points worse than the ImageNet-ViT system (43.1). That row confounds encoder and fusion, and its checkpoint is not stated, but it is the paper's only evidence on speech-pretrained visual initialisation and it goes against the review's implication. The review never cites it.
   Fix: state in M03 that the paper's adapted AV-HuBERT (49.1% WER, Table 4) changes the fusion and the encoder together, so it does not test the visual initialisation. Reword the next experiment as "swap only the visual encoder (AV-HuBERT or another English-pretrained lip encoder) inside BiModalHformer". Keep `behind` as a design judgment, but say that the paper's own numbers neither confirm nor refute the harm.

4. **minor. M03: "contradicted by [4]" overstates [4].**
   Text at fault: "the authors' reason, English viseme bias, is contradicted by [[4]]"; "English-only pre-training beat target-language pre-training on all five non-English languages of [4]".
   Evidence: the 17-of-32 count, the 16.2 vs 22.6 and 35.9 vs 47.2 figures, and the five-of-five statement are all correct (Table 1). The comparison holds hours unequal (1,333 h against 65 to 337 h), and [4] Sec. 5.2 is titled "Multilingual pre-training surpasses English-only pre-training with the same number of hours" (Multilingual RE 15.9 zh / 32.8 es against English-only 16.2 / 35.9). That is mild evidence that language mismatch costs something once hours are matched. [4] shows the data-volume gain outweighs the bias, not that the bias is absent. Both [4] and [9] are visual-only recognition, not AVSR.
   Fix: "is outweighed in [4]: English-only pre-training (1,333 h) beat target-language-only pre-training on all five languages, although at equal hours multilingual pre-training edges out English-only (Sec. 5.2)".

5. **minor. M03 population ends at 2025-04, ten months short of the target's prior window.**
   Text at fault: Appendix "the 32 … decoders … (first public 2019 to 2025-04, all prior)".
   Evidence: the population was copied from another review's dated table (`dated_population… source`). Prior for this target runs to 2026-02, and cross-lingual VSR/AVSR studies from 2025-05 to 2026-01 were never classified.
   Fix: extend the population to 2026-02 and recount, or state the 2025-04 boundary as the population rule in the Body as well as the Appendix ("17 of 32 earlier cross-lingual decoders up to April 2025").

6. **minor. A cross-metric, cross-dataset comparison is presented as a finding.**
   Text at fault: "Video cuts WER from 64.2% to 43.1% … 32.9% relative … In MLCA-AVSR's far-field Mandarin data, video lowered Eval CER from 27.3% to 24.1%, 11.7% relative … A gain three times larger on clean audio points to a weak audio branch".
   Evidence: this sets a WER relative gain on Kazakh against a CER relative gain on far-field Mandarin. On the target's own CER the gain is (42.1 − 31.2)/42.1 = 25.9% <!--calc-->, about 2.2 times, not 3. The 64.2 audio baseline is also in-the-wild, not "clean" in MISP's sense.
   Fix: use CER on both sides ("25.9% relative CER against 11.7%, about twice"), and word the conclusion as an inference ("suggests a weak audio branch, as the stronger Whisper-Small baseline also indicates").

7. **minor. A paper statement is uncredited.**
   Text at fault: "it counts only if that baseline shared the encoders, decoder and 46 h of training data, which Sec. 2.5 implies but does not state."
   Evidence: Sec. 4 states: "Since all comparative configurations were trained using the same data split and hyperparameters, the observed differences are attributable to architectural components". Data and hyperparameters are therefore stated. Only the encoders, the decoder and the initial checkpoints are not.
   Fix: "Sec. 4 says all configurations shared the data split and hyperparameters but not whether MLCA-AVSR used the same HuBERT/ViT encoders and decoder."

8. **minor. An internal inconsistency in the paper is missed.**
   Evidence: Table 8 gives the character-level model "31.2 +/−0.2" CER, while Table 4 gives 31.2 ± 0.3 for the same configuration.
   Fix: add it to the Arithmetic bullet ("Table 8 reports a CER SD of 0.2 for the configuration that Table 4 gives as 0.3").

9. **minor. The M12 state-of-the-art cell cites the target itself.**
   Text at fault: M12 row "[[1]] 43.1% WER (only system on this corpus)"; slots.json M12 `sota`.
   Evidence: the format allows a state-of-the-art cell only for an external result on the same task and condition. The target as its own state of the art is a listed prep defect.
   Fix: set it to "–".

10. **minor. There is process wording before the Appendix.**
    Text at fault: M06 "Searching every source text in the collection finds such dense connections only inside single-modality networks (Appendix)."
    Evidence: this describes the reviewer's search, not the field, so it is a process note under review-format rule 3. After finding 2 it is also wrong.
    Fix: replace it with a field statement, for example "Dense connections across fusion levels appear earlier only in CMFE's pooled visual memory and in single-modality networks."

11. **minor. Two citations give the wrong venue.**
    Text at fault: ref 4 "*arXiv preprint*, 2023. arXiv:2303.09455"; ref 7 "*arXiv preprint*, 2018. arXiv:1810.03414".
    Evidence: Crossref has "Learning Cross-Lingual Visual Speech Representations", ICASSP 2023, doi:10.1109/ICASSP49357.2023.10094585, and "Dense Multimodal Fusion for Hierarchically Joint Representation", ICASSP 2019, doi:10.1109/ICASSP.2019.8683898. Ref 7's prior label stands, since the 2018 arXiv version is the first public date.
    Fix: add the ICASSP venues and DOIs in both the .md and the .bib, keeping the arXiv ids.

12. **minor. The "no later one" claim is causal without support.**
    Text at fault: "and no later one, because the corpus is shared only on request".
    Evidence: the target appeared four months before today. The Data Availability Statement also promises full public access later. The cause is the reviewer's inference.
    Fix: "and none since (the corpus is available only on request)".

13. **minor. The body length is at the cap.**
    Evidence: the text from Verdict to the Appendix heading is 7,085 characters including the table markup and link syntax, by the evaluator's count <!--calc-->. Check it against the gate's counting. If the gate counts it the same way, it is over 7,000. Findings 1–4 add text, so tighten elsewhere: the M13 and M01 cells and the duplicated MLCA cpCER sentence in M06.
    Fix: trim to fit after the revisions.

Count: 13 findings (3 major, 10 minor).
