Evaluator: a language model separate from the writer

# Evaluation: open-vocabulary-auditory-neural-decoding-using-fmri-prompted-llm (arxiv-2405.07840)

Sources checked: the target text in the collection (arXiv v1, Tables 1-4, Secs. 3.4, 4.2-4.6, reference list); Tang et al. 2023 (PMC text, Table 1 and Methods "window similarity"); BrainLLM arXiv v6 (Table 2, Suppl. B.7.1, Tables 10 and 15); PredFT (arXiv 2405.11597, HTML Table 1); MapGuide (arXiv 2403.17516); Sato & Kobayashi, WRAICOGS 2025; arXiv 2502.15172 (abstract page); the Crossref records for all seven DOIs.

Points verified as correct:
- Every Table 2/3/4 number quoted, and every calculation marked <!--calc-->: METEOR 0.017-0.021 and BLEU-1 0.028-0.048 below Tang under WR; the contrastive gain of 0.0018-0.0139; all 18 cells of Table 3 raised; floor gaps of 0.020-0.025 and 0.042-0.056; BERTScore gains of 0.0216-0.0243 against the stated "1.87% to 2.43%"; BrainLLM-small within 0.0041 METEOR; BrainLLM-xl ahead in 5 of 6 subject-metric pairs.
- The M12 claim holds on the paper's own numbers. BP-GPT (WR) gives METEOR 0.1451/0.1476/0.1497 against Tang's 0.1621/0.1677/0.1703, and BLEU-1 0.2052/0.1944/0.2017 against 0.2331/0.2426/0.2470. Sec. 3.4 says the WR strategy "adopt[s] an approach from recent work [28]".
- Labelling BrainLLM [concurrent] is correct: arXiv v1 is 2023-11-16, the target 2024-05-13, a gap of under 6 months. BrainLLM's own Suppl. B.7.1 says the same. Its full-story values first appear in later versions, as the reference says.
- No later decoder (2024-11 to 2026) found reports raw METEOR or BLEU-1 on "Where There's Smoke" above BrainLLM-xl. arXiv 2607.12079 reports mean METEOR 0.149 and BLEU-1 0.200. Sato & Kobayashi 2025 report BERTScore and box plots only. MapGuide reports z-scored metrics only. "Today = BrainLLM-xl" therefore stands for METEOR, with the caveat in finding 2.
- DOIs, titles, venues and years match Crossref for refs 2, 3, 6, 7, 8 and 10 and for the ICASSP version. The arXiv ids 2309.14030, 2309.12056, 2009.04765 and 2307.05355 match their titles.
- Body (Verdict to Appendix, table included, markers stripped) is about 6,770 characters. English only. No banned or pipeline wording before the Appendix or in the JSON. `short` has no slot codes.

## Findings

1. **major. The causal attribution in the Verdict is stated as fact, and it runs together the stop rule, the voxel set and the scoring windows.**
   Text at fault: "The METEOR lead does not come from the fMRI prompt: under the word-rate stop rule that Tang et al. use, BP-GPT is below them ... so the gain belongs to the TR-boundary stop tokens, a length rule."
   Evidence:
   - (a) The `$` tokens are emitted by the fMRI-conditioned GPT-2 (Sec. 3.4, Sec. 4.6.2). They are a learned TR segmentation, not a fixed length rule. That they work through output length is the review's own inference, and output lengths are not reported, as the review itself says further down.
   - (b) The WR comparison is still not matched. BP-GPT (WR) uses auditory-cortex voxels only (Sec. 4.2), while Tang et al. use "responses from multiple cortical regions". The Tang row is also scored on different windows (finding 3 of the review). So "below them under the same rule" cannot isolate the stop rule.
   - (c) BrainLLM [concurrent] shows that a brain-prompted GPT-2 small does beat Tang's METEOR under Tang's word-rate rule: 0.2041/0.1982/0.2062 against 0.1621/0.1677/0.1703 (BrainLLM Table 15; Suppl. B.7.1, "BrainLLM uses a word rate model followed by Tang et al."). The METEOR lead of a prompt-conditioned generator is therefore not a stop-token artefact in general; the shortfall is specific to BP-GPT's WR configuration.
   Fix: "Within the paper, the METEOR lead depends on the stop rule: with the word-rate model BP-GPT is below Tang et al. on METEOR and BLEU-1 in all three subjects (Tables 2, 3), and the special tokens raise METEOR from 0.1451 to 0.2082 for UTS01 (Table 4). That this works through output length is our inference, since lengths are not reported, and the WR comparison still differs in voxels (auditory cortex only, Sec. 4.2) and scoring windows." Change the M06 sentence "The stop rule carries the result" and the verdict.json `basis` in the same way.

2. **minor. A concurrent decoder of the same data with higher BLEU-1 is not mentioned in the standing.**
   Text at fault: standing.today "BLEU-1 0.2539 / 0.2518 / 0.2497 for BrainLLM with GPT-2-xl", and the Verdict "today the [concurrent] BrainLLM ... ahead of BP-GPT".
   Evidence: PredFT (Yin, Ye, Li; arXiv 2405.11597, v1 2024-05-19, [concurrent]) decodes LeBel subjects 1-3 with 20 s windows. It reports BLEU-1 34.95/32.46/33.22 against its own re-run of Tang (22.25/23.05/23.08) and of BrainLLM (24.18/23.69/24.90) (PredFT Table 1). BrainLLM v6 Table 10 lists PredFT at "BLEU-1=25.98" on Huth's data. PredFT gives no METEOR and re-scores its baselines, so it does not displace BrainLLM on METEOR. BLEU-1 is one of the two standing metrics, however.
   Fix: add one clause, for example: "PredFT [concurrent] reports BLEU-1 0.32-0.35 on the same subjects under its own re-scored protocol, with no METEOR". Add it to the references with the [concurrent] label, and restrict standing.today to METEOR or state the protocol difference.

3. **minor. The M06 prior population misses a pretrained encoder-decoder fMRI-to-text prior and the prefix lineage the target cites.**
   Text at fault: "4 of the 6 earlier fMRI decoders of language stimuli with multi-word output use no generator conditioned on brain features", and "2 of 6 earlier fMRI language decoders conditioned a pretrained language model on brain features (Appendix)".
   Evidence:
   - Zou, Wang, Zhang, Zong, "Towards Brain-to-Text Generation: Neural Decoding with Pre-trained Encoder-Decoder Models" (NeurIPS 2021 workshop AI for Science) generates text from fMRI with a pretrained encoder-decoder. It is a prior under the review's own inclusion rule, and it is cited by MapGuide and by UniCoRN's line of work.
   - The target's learned 30-token prefix for GPT-2 follows ClipCap (Mokady et al. 2021, the target's ref. [16], "Clip prefix for ..."). The review names only BART/UniCoRN as the design origin.
   The count becomes 3 of 7. The verdict (standard) does not change, but it gets stronger.
   Fix: add Zou et al. 2021 to the population (3 of 7 conditioned a pretrained model; 4 of 7 no generator), and add half a sentence: "the prefix itself is the ClipCap design (target ref. [16]) moved from image features to fMRI".

4. **minor. Same-group prior not counted for M02.**
   Text at fault: "none of the 9 earlier fMRI language decoders trains with a contrastive brain-to-text term".
   Evidence: the target cites its own group's earlier fMRI work, Du, Fu, Li, He 2023 (ref. [7], "Decoding visual neural representations by multimodal learning of brain-visual-linguistic features"). That work aligns fMRI with linguistic (text) features through a mutual-information objective. It falls outside the review's rule because it uses visual stimuli, but the rules ask for same-group earlier designs to be named.
   Fix: name it in the M02 Appendix as a same-group, visual-stimulus prior with brain-text alignment, excluded by the stimulus rule. This also strengthens "standard".

5. **minor. The standing omits BERTScore, the metric the paper leads on.**
   Text at fault: standing.task "... METEOR and BLEU-1"; and the Verdict "level with the one prior decoder".
   Evidence: BP-GPT's BERTScore is 0.832/0.8322/0.8332 against Tang's 0.8077/0.8104/0.8116 (Table 2), higher in all three subjects. With two of three metrics ahead, "level with the best" still holds only because of the stop-rule and window caveats. The basis should say so rather than drop the metric. BrainLLM Table 15 uses only BLEU-1 and METEOR because they are "used across all these papers", so this choice can be justified.
   Fix: add to the basis: "BERTScore is also higher (Table 2), but Tang et al.'s values were scored on different windows; BLEU-1 and METEOR are the metrics shared with BrainLLM."

6. **minor. Inconsistent description of BrainLLM's input design.**
   Text at fault: M06 "the [concurrent] BrainLLM, with the same input design", against "What the field needs next": "compare an fMRI prefix with BrainLLM's input embedding".
   Evidence: BrainLLM inserts brain embeddings through an adapter alongside a text prompt and uses Tang's word-rate model (BrainLLM Suppl. B.7.1, which lists "three key differences"). It is a similar design, not the same one.
   Fix: "with a closely related input design (brain embeddings fed through an adapter into the language-model input, with Tang et al.'s word-rate model)".

7. **minor. Author name in the ICASSP version and the reference list.**
   Text at fault: "Chen, X., Du, C., Che, L., ..." in ref. 1, and "Liu Che" in the bibliographic line.
   Evidence: Crossref for 10.1109/ICASSP49660.2025.10890142 and arXiv 2502.15172 give the author as "Che Liu" (family name Liu). The arXiv v1 first page prints "Liu Che".
   Fix: keep the name as printed in v1 in the bibliographic line, but use "Liu, C." in ref. 1 and the .bib. Also link the ICASSP preprint arXiv:2502.15172, which arXiv marks as overlapping with 2405.07840.

8. **minor. A later supporting result for the no-floor critique is not cited.**
   Text at fault: "No brain-free reference shows how much of it comes from fMRI at all."
   Evidence: arXiv 2607.12079 ([later], 2026) reports that, for a Huth-type decoder on this data, a blind control with zeroed fMRI gives scores close to those with real fMRI. BrainLLM's own null input reaches BLEU-1 0.1417 and METEOR 0.1181 with GPT-2-xl (BrainLLM Table 2), which gives a public-model floor closer to BP-GPT's model than Tang's private-model floor does.
   Fix: optionally cite BrainLLM's null row as the closer floor in "Where the claims outrun the evidence", and cite 2607.12079 as [later] support for the shuffled-fMRI control in "What the field needs next".

Count: 8 findings (1 major, 7 minor).
