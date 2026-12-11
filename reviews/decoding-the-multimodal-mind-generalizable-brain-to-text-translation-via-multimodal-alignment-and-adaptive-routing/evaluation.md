Evaluator: a language model separate from the writer

# Evaluation: Decoding the Multimodal Mind (arXiv 2505.10356), wiki pid arxiv-2505.10356

Sources checked: the wiki source (v3 PDF, sha256 c3fcbd51…, matches arXiv v3 downloaded 2026-12-11); arXiv v1 (2025-05-15) and v2 (2025-08-10) PDFs; the arXiv submission history; OneLLM (arXiv 2312.03700); MindLLM v1 (arXiv 2502.15786); BrainJanus (wiki sc_text); Neuro-Vision to Language (arXiv 2404.19438); MindSemantix (arXiv 2405.18812); Wills Aligner (arXiv 2404.13282); Psychometry (arXiv 2403.20022); Crossref entries for every DOI in the reference list.

Confirmed correct: the v1 numbers (Dual-Modal 15.87 / 19.48 / 50.28; UMBRAE 16.76 / 18.41 / 51.93, v1 Table 1); the v3 Table 1, 2, 3, 4 and Fig. 4 values; every Table 7 offset (soft merge and hard select +0.99 / −1.99 on all nine metrics; similarity merge +1.04 to +1.07 and −2.03 to −2.07); the UMBRAE S1→S5 differences (+1.97 BLEU-4, +5.16 CIDEr, +0.63 METEOR); Table 5 (SMN4Lang and ZuCo2 marked ✗ for both auxiliary image and auxiliary audio); every `<!--calc-->` value (1.94/3.90, 0.84, 6.05, 0.53, 1.51, 6.58, 5.03, 2.22); the [concurrent] label of MindLLM (v1 2025-02-21, three months before the target) and the [later] label of BrainJanus (v1 2026-06-29); all DOIs and arXiv ids match their titles; body length about 5,600 characters without the table; no banned words before the Appendix.

## Findings

**1. (major) Standing: v2 is missing, the setting is not held fixed, and "level with the best" is generous.**
Text at fault: Verdict sentence 1, "the first public version [1] was level with the best: BLEU-4 15.87, METEOR 19.48, CIDEr 50.28 against UMBRAE's 16.76, 18.41, 51.93 [2]; today the final version's 21.92 BLEU-4 and 63.88 CIDEr lead single-subject models"; reference 1 "arXiv v1 2025-05-15 …, v3 2026-07-07"; `standing.at_publication` "level with the best"; M06 table cell "BrainJanus 2026: BLEU-4 22.45, cross-subject".
Evidence: (a) Judging at v1 is the house rule, and the v1 numbers are right. But arXiv lists a v2 dated 2025-08-10 that already has the final title, the router with soft merge, hard select and similarity merge, Qwen2.5-Omni 7B, the MindLLM row, and 21.92 / 20.71 / 63.88 (v2 Table 1). So 21.92 has been public since August 2025, inside the ±6-month window. It is not a 2026 "final version" result, and the review never mentions v2. (b) At v1, the paper was below UMBRAE-S1 on BLEU-4 (−0.89) and CIDEr (−1.65) and above it only on METEOR. The authors themselves called it "comparable". UMBRAE's cross-subject model scores 19.03 BLEU-4 and 61.06 CIDEr on subject 1. That model is prior (2024-04), and it is the UMBRAE value that MindLLM (Table 1) and BrainJanus (Table 2) both quote. The review leaves out cross-subject systems when judging publication but uses them for "today" and for the state-of-the-art cell. The rule is one setting definition across the comparison.
Fix: Keep the v1 judgement, with "below the best (single-subject UMBRAE-S1 16.76 / 51.93; cross-subject UMBRAE 19.03 / 61.06 on subject 1)" or an explicit justification for "level". Add one clause: "the router system appeared in v2 (2025-08) at 21.92 BLEU-4, a new best for single-subject training and above concurrent cross-subject MindLLM (21.24)". Add v2 to reference 1. Either restrict the M06 state-of-the-art cell to single-subject results or say in the standing why cross-subject systems count today but not at publication.

**2. (major) M06 "ahead by design" misses OneLLM, a prior fMRI captioner with a per-sample router over projection experts.**
Text at fault: "None of the 10 earlier decoders routes per sample between modality-specific brain projectors"; "ahead by design: none of 10 earlier fMRI caption decoders routes between such projectors". The audit classifies OneLLM as "one pretrained feature space".
Evidence: OneLLM (Han et al., arXiv 2312.03700, Dec 2023, CVPR 2024) is included in the review's own 10-study population and is a Table 1 baseline in the target. Its universal projection module "is composed of several projection experts and modality routers" (Fig. 2 caption). A "dynamic modality router R … calculates the routing weights for each expert, i.e., a soft router" (Sec. 3.1). It is trained on NSD fMRI–caption pairs and scored on NSD captioning. OneLLM also ablates soft, sparse and constant routers (Table 6d), and these correspond to the target's soft merge, hard select and the fixed-average control the review asks for. The real remaining difference is narrower: OneLLM's experts share one image-projection origin, while the target trains each expert against a different target modality (image, text, audio) with alignment losses. Further MoE-routed fMRI decoders predate the target outside captioning: Psychometry (2403.20022, Omni MoE with image and text projections, reconstruction) and Wills Aligner (2404.13282, "mixture of brain experts" with a "global router"). The recall sample (router terms, whole collection) could not find them because OneLLM, Psychometry and Wills Aligner are not in the collection.
Fix: Reclassify OneLLM as "router over projection experts, not modality-specific" (design count 1 of 10 for routing). Name it in the text as the closest prior. Either narrow the claim to "first router whose experts are trained against different target modalities" and keep `ahead` only with that wording, or downgrade M06 to `standard` ("per-sample routing over brain projection experts predates it [OneLLM]"). Cite OneLLM's constant-router ablation in the missing-control point: the field already had this control, and the target dropped it.

**3. (minor) The prior population of 10 omits NSD captioners with published caption scores.**
Text at fault: Appendix "10 prior included"; "Of 10 earlier fMRI decoders that caption viewed images or videos".
Evidence: MindEye2 (2403.11207; BLEU-4 18.21 and CIDEr 58.21 as quoted in BrainJanus Table 2), Neuro-Vision to Language (2404.19438, Table 1: BLEU-4 15.85 single model), MindSemantix (2405.18812, Table 1 subject 1) and MindGPT (2309.15729) all meet the inclusion rule and are prior. All of them use one feature space, so the router count does not change, but the denominator does.
Fix: Add them with their decisions (about 14 prior; one feature space about 10). Note that none beats UMBRAE-S1 single-subject on BLEU-4.

**4. (minor) The state-of-the-art comparison does not state the test subjects.**
Text at fault: "The final version is 0.53 BLEU-4 below it and 1.51 CIDEr above it".
Evidence: BrainJanus trains on 8 subjects and tests on 4 (subj01, 02, 05, 07; App. A). Its Table 2 does not say "subject 1", while the target's 21.92 is subject 1 only. According to the target's own Table 7, its subjects differ by up to 3 BLEU-4.
Fix: State "BrainJanus, 8-subject training, test subjects as in its App. A". Word the 0.53 gap as approximate across differing test conditions.

**5. (minor) The MindLLM discrepancy is called "unexplained" though the review itself gives the reason.**
Text at fault: "The MindLLM row (16.14 BLEU-4) differs from MindLLM's own 21.24 [3] unexplained."
Evidence: 21.24 is MindLLM's subject-agnostic, cross-subject model (MindLLM Table 1). The target says it compares "models trained solely on single-subject data" (§4.2), so a lower retrained value is expected. What is missing is the retraining procedure.
Fix: "The MindLLM row (16.14) is presumably a single-subject retraining of a model reported at 21.24 cross-subject [3]; the paper gives no code, seeds or procedure for it."

**6. (minor) "Baselines copied from other papers" is an inference stated as fact.**
Text at fault: "baselines copied from other papers (Table 1) supply no runs to test against".
Evidence: The UMBRAE, BrainCap, OneLLM, SDRecon and BrainChat rows match the published values (UMBRAE-S1 exactly), so copying is likely. The MindLLM row does not match its source (finding 5). The paper does not say which rows were copied.
Fix: "baselines whose values match their source papers (UMBRAE, BrainCap, OneLLM) supply no runs to test against".

**7. (minor) The MEG/EEG mechanism is asserted and then asked as a question.**
Text at fault: "come from a text-only branch and do not bear on multimodal routing" and, in the Questions, "Do the MEG and EEG models contain more than one projector?".
Evidence: Table 5 shows no auxiliary image or audio for SMN4Lang and ZuCo2. The paper never states the projector set for these runs, so "text-only branch" is an inference.
Fix: "with no auxiliary image or audio (Table 5), the gains can only come from the text-aligned projector, so they do not test multimodal routing." Keep the question.

**8. (minor) The Verdict overstates the Table 7 pattern, and a second inconsistency in App. D is missed.**
Text at fault: Verdict "Table 7 shifts every metric by one constant per subject".
Evidence: The shift is exact for soft merge and hard select only. Similarity merge moves by 1.04–1.07 and 2.03–2.07, as the claims section itself says. Separately, App. D says soft merge outperforms hard select "by a clear margin in terms of n-gram overlap (BLEU)", but in Table 7 hard select is higher on BLEU-4 for every subject (for example, 21.33 against 21.04 on subject 1). Table 7 first appears in v3; it is not in v2.
Fix: "Table 7 shifts two of the three routers by one constant per subject on all nine metrics". Optionally add the BLEU-4 contradiction to the claims section.

**9. (minor) "Stays at 8.62" implies a cross-version baseline that v1 does not have.**
Text at fault: "the same-LLM linear baseline stays at 8.62 BLEU-4 (Table 1), but the rise of 6.05 BLEU-4 from the first version is attributed to no single change".
Evidence: v1 Table 1 has no linear baseline. 8.62 exists only from v2 on.
Fix: "the linear baseline with the 7B decoder reaches 8.62 BLEU-4 (Table 1); no version separates the effect of the larger decoder from that of the router in the 6.05 rise".

**10. (minor) The venue for MindLLM is wrong.**
Text at fault: reference 3, "*arXiv preprint*, 2025".
Evidence: arXiv 2502.15786 comments field: "Forty-Second International Conference on Machine Learning (ICML 2025)".
Fix: Set the venue to ICML 2025 (PMLR) in refs.json and the bib. The [concurrent] label stays.

**11. (minor) The `short` line repeats the standing problem.**
Text at fault: "Level with the best single-subject fMRI captioner at first release".
Fix: Align it with finding 1, for example: "Behind the best single-subject fMRI captioner at first release, then best by its August 2025 revision; the router is close to OneLLM's and untested against plain averaging."

Count: 11 findings (2 major, 9 minor).
