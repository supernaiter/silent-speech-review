Evaluator: a language model separate from the writer

Evaluation of adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models.md (target arxiv-2502.01709, first public arXiv v1, 3 Feb 2025; ICASSP 2025). Checked against the target text (Table I re-computed cell by cell), the comparator texts (CMA arxiv-2407.03563 v3, DoubleHelix arxiv-2607.29112, AVGER arxiv-2501.04038, MMS-LLaMA arxiv-2503.11315, Whisper-Flamingo arxiv-2406.10082 v3, Dai et al. arxiv-2403.04245, same-group isca-simic26-adaptive), Crossref for all six DOIs and arXiv for DoubleHelix and AVFormer. check_review.py: 0 FAIL, 0 WARN, body 6,851 characters.

Verified correct (no action): 6.4 / 6.3 / 6.1 / 4.7 at babble 0 dB; 16-cell means 7.2 -> 6.5 vs 5.6 (calc 7.17 / 6.52 / 5.62); 52.0 -> 44.6 at babble -10 dB; mean at 0 dB and above 2.7 vs 2.8 (calc 2.67 / 2.76); base Sidespeaker 10 dB 3.7 -> 5.4; "behind full fine-tuning in every cell at 0 dB or below" (true for both sizes, 8 of 8 cells each); 10 of 16 cells worse than retrained AV Fusion (10 worse, 1 equal, 5 better); 98.1% / 94.7%; 36M/55M/72M/110M vs 18M/28M; 88.5% vs AV-HuBERT Large; the 0 dB split vs 5 dB threshold; the HighNoise/LowNoise label pattern in Table I; CMA 4.0 is the MUSAN-babble value and 4.4 the LRS3-babble value (the 4.4 cell is the coloured one in the CMA PDF, page 5). All DOIs, arXiv ids, venues and years match. Prior / [concurrent] / [later] labels are right (Whisper-Flamingo 2024-06 and CMA 2024-07 are prior; EVA 2024-09 and MoHAVE 2025-02 are concurrent).

## Findings

**1. (major) The "today" standing and both state-of-the-art lines name a value that is not the best, even in the passage the review itself quotes.**
Text at fault: Verdict "the [later] DoubleHelix [4] reports 3.8% with its own babble mixing"; M06 "**State of the art:** the best LRS3 value at babble 0 dB is 3.8% from DoubleHelix [4] (2026), 2.6 points below this paper"; M03 "**State of the art:** DoubleHelix [4] (2026) ... reaches 3.8% at babble 0 dB"; table cells for M03 and M06; verdict.json `standing.today`; extra.json `state_of_the_art`; linkedin.txt "a later system reports 3.8%".
Evidence: the DoubleHelix quote the audit records reads "while being competitive at 0dB (3.8% vs AVGER [21] 3.7%)", and DoubleHelix Table 2 (Sec. 4.3) lists AVGER 3.7 at 0 dB ("AVGER [21] achieves the best result at 3.7% WER"). AVGER (Liu et al., arXiv 2501.04038, Jan 2025, [concurrent]) reports 3.7% at babble 0 dB with MUSAN babble in its own Table 1. With NOISEX babble at 0 dB, MMS-LLaMA (arXiv 2503.11315, Mar 2025, [concurrent]) reports 1.9% (1,759 h) and 2.4% (433 h) (Table 1), and LP Conformer (Chang et al., prior, 100k h) reports 1.9% (Whisper-Flamingo Table 3; MMS-LLaMA Table 1). DoubleHelix does not name its noise source, so "own babble mixing" gives it no matched-condition advantage over these.
Fix: replace "today" with the best value per noise source: MUSAN-derived babble 3.7% (AVGER [concurrent], generative error correction over AV-HuBERT N-best lists, 270 h retrained split) and NOISEX babble 1.9% (MMS-LLaMA [concurrent], 1,759 h); keep DoubleHelix only as [later] context, or drop it. Update the M03/M06 State of the art lines and cells, `standing.today`, extra.json and linkedin.txt; rewrite "2.6 points below this paper" accordingly with <!--calc-->.

**2. (major) M06 "ahead by design" rests on an AVSR-only, noise-only boundary that is not justified, and the target's own reference list holds adapter-set switching priors the review does not name.**
Text at fault: "keeping adapter sets per noise category or SNR range and choosing one per utterance with a noise classifier is ahead by design, since none of 173 earlier AVSR studies selects among noise-condition parameter sets (Appendix)"; M06 "Verdict: ahead by design (Appendix)".
Evidence: rules.txt requires novelty to count precedents from any signal "or justify a narrower boundary explicitly", and to name priors from the target's reference list. The target cites [7] Multilingual DistilWhisper ("Language-Specific Experts", ICASSP 2024: per-language modules in Whisper chosen per input) and [4] Octavius ("Mitigating Task Interference in MLLMs via MoE", ICLR 2024: LoRA experts routed per input); the review's own deciding prior Dai et al. [7] already switches a condition-specific LoRA set on a detected condition ("For entirely missing video input, the MS-Adapter is activated to enable a dynamic decision switch", Sec. 4; "LORA [35] is adopted to self-attention layers", Sec. 5). SKILL.md step 4: "A component that existed elsewhere but is first made to work for this task ... is ahead under (b) or (c)". The verdict can stand, but as (c) first demonstration in AVSR, not as (a) a design absent from the field.
Fix: relabel the basis as first demonstration of noise-condition adapter-set selection in AVSR; name DistilWhisper and Octavius as the nearest priors outside AVSR (cited by the target) and Dai et al. as the nearest AVSR prior, saying in one sentence why the boundary is the noise condition; state the repetition that exists (two Whisper sizes, four noise types). Adjust the Appendix M06 entry to list the target-cited priors.

**3. (minor) "Best configuration" at the headline condition is misstated.**
Text at fault: "At publication the best configuration of this paper [1] reached 6.4% WER on LRS3 with babble at 0 dB"; verdict.json `standing.paper`.
Evidence: Table I, Whisper small, babble 0 dB: noise-level + classifier 6.4, noise-category + classifier 6.3, single LoRA set ("Full noise spectrum") 6.1. The paper's lowest value at this condition is 6.1, from the system the review says the selection beats.
Fix: "its noise-level selection system, the best on the 16-cell mean, reached 6.4% (the paper's lowest at this condition is 6.1% from one shared adapter set)".

**4. (minor) The prior-best line omits an equal and a lower prior and does not bound the comparison.**
Text at fault: "behind the best earlier 4.0% (CMA [2], MUSAN babble)"; `standing.prior_best`.
Evidence: CMA Table 1 also lists UniVPM (2023) "noisy" at 4.0 for MUSAN babble 0 dB (tie, earlier). LP Conformer (prior) reaches 1.9 at 0-SNR NOISEX babble with 100k h of training video (Whisper-Flamingo Table 3). The matched-noise question: the target builds babble from 30 MUSAN speech samples with its own 80/10/10 split (Sec. III.C); CMA uses MUSAN babble from the AV-HuBERT protocol with its own split, on an AV-HuBERT Large encoder with 1,759 h pretraining; the construction is similar, the files are not identical. The basis sentence covers the files but not the model scale.
Fix: "4.0% (CMA [2], equal to UniVPM; MUSAN babble, AV-HuBERT Large, LRS3 plus VoxCeleb2), the best among systems trained on public LRS3/VoxCeleb2 data; LP Conformer reaches 1.9% with 100k h of training video and NOISEX babble".

**5. (minor) The capacity confound omits the authors' own statement that only one set is active at inference, and misses the training-cost side.**
Text at fault: Verdict "the selection systems store two or four times the trainable parameters of the single adapter set they beat (55M or 110M against 28M)"; "Capacity, not selection."
Evidence: Table I caption: "** For all classifier-based models, all available adapter-set parameters are listed, while only one particular adapter-set is used for inference (same number of parameters as for the noise-specific models listed above)". The writer's own notes question log records "one set is active at inference". Each specialised set is trained with the full schedule (Sec. IV.B), so the selection systems also receive two or four times the training updates.
Fix: credit the caption, then state the confound as stored capacity and training updates (not active size); the missing control is one set trained for the same total updates, or an equal-size mixture.

**6. (minor) The Table I label swap is stated as "appear to be swapped" when the classifier row decides it.**
Text at fault: "so the small labels appear swapped."
Evidence: For Whisper small, the noise-level + classifier row equals the row labelled LowNoise at babble -10 dB (44.6) and the row labelled HighNoise at babble 20 dB and Sidespeaker 20 dB (1.8 and 1.8); a 5 dB-threshold selector picks the HighNoise set at -10 dB and the LowNoise set at 20 dB (Sec. V.C), so the labels must be reversed. The base rows follow the expected pattern.
Fix: add this one sentence of evidence and state the swap plainly.

**7. (minor) Wrong location.**
Text at fault: "the classifier sees only the four training categories (Sec. III.C, p. 2)".
Evidence: Sec. III.C (p. 2) is the MUSAN data split; the four-class classifier is defined in Sec. IV.C (p. 3): "This results in four classes representing the four noise categories."
Fix: cite Sec. IV.C, p. 3.

**8. (minor) Appendix population bins do not add up.**
Text at fault: "leaving 315; dated against 2025-02: prior 173, [concurrent] 30, [later] 56, no resolvable month 55".
Evidence: 173 + 30 + 56 + 55 = 314 <!--calc-->, not 315 (the audit `dated_design_labels.bins` gives the same four numbers with `population_unique` 315).
Fix: find the missing study and correct one bin or the population figure.

**9. (minor) The M03 section misses that the target mischaracterises its closest prior, which strengthens the M03 finding.**
Text at fault: M03 section (no sentence on it).
Evidence: the target writes "In contrast to [23] and [19], which perform a full fine-tuning for the pre-trained ASR model, we add LoRa adapters" (Sec. IV.A). Whisper-Flamingo [19] freezes Whisper (after audio-only fine-tuning) and trains gated cross-attention layers: "we freeze the fine-tuned Whisper ... The new layers can therefore be seen as a (large) set of adaptors" (Sec. 2). The review's Appendix already classes it as frozen.
Fix: add one sentence: the contrast drawn in Sec. IV.A does not hold for Whisper-Flamingo, which already froze Whisper and trained adaptor layers.

**10. (minor) Concurrent LoRA-based AVSR on a frozen Whisper is not labelled.**
Text at fault: M03 "none uses low-rank adapters (Appendix)".
Evidence: the statement is bounded to 12 prior reuse designs and is correct for prior work, but Llama-AVSR (Cappellazzo et al., arXiv 2409.12319, Sep 2024, [concurrent]) trains LoRA modules with frozen Whisper and AV-HuBERT encoders and reports 4.2% at 0-SNR NOISEX babble (Whisper-Flamingo Table 3; MMS-LLaMA Table 1). Dai et al. [7] (prior) used LoRA inside an AVSR model, though not to add vision to an audio-only recogniser.
Fix: add "[concurrent] Llama-AVSR also uses LoRA with frozen Whisper and AV-HuBERT encoders" and note Dai et al.'s LoRA use, so the reader does not read "none" as "no LoRA in AVSR".

**11. (minor) "What the field needs next" asks for soft conditioning without citing the same group's later answer.**
Text at fault: "M06: selection against one adapter set of equal stored size, and soft mixing against hard selection, on the same noise protocol."
Evidence: Simic, Riedhammer, Bocklet, Interspeech 2026 (doi 10.21437/Interspeech.2026-2081, wiki isca-simic26-adaptive, [later]) replace hard selection with noise-level and noise-category embeddings that condition one AVSR model (Sec. 4.1; Table 1: 4.42 -> 4.26% averaged WER with gated weighting).
Fix: cite it as [later] in the M06 section or this bullet and narrow the bullet to the equal-capacity hard-vs-soft comparison that it still lacks.

Count: 11 findings (2 major, 9 minor).
