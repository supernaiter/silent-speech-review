Evaluator: a language model separate from the writer

# Evaluation: Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach (arxiv-2505.14336)

Inputs checked: the review .md, verdict.json, slots.json, linkedin.txt, and the target text (arXiv v2, 21 May 2025; v1 20 May 2025). Comparators checked in their source text: Llama-AVSR (arXiv 2409.12319), DoubleHelix (2607.29112), MMS-LLaMA (2503.11315), Llama-MTSK (2503.06362), AVWhisper-LoRA (Interspeech 2025-606), EVA (2409.12370), MoHAVE (2502.10447), Whisper-Flamingo (2406.10082), USR (2411.02256), AVUR-LLM (2603.03811). All DOIs were checked against Crossref and all arXiv ids against the arXiv API. Every one matches its title.

Checks that passed:
- Table 1 values: 3.81/2.80/1.09 Llama-AVSR; 3.46/2.60 DCI; 3.45/2.66 MM-Fuser; 3.31/2.29/0.96 SMoP-3 DEDR.
- Arithmetic: 13% and 18% relative; 30% of the 1.71-point gap; 0.13 points behind 0.83.
- Table 2 AVSR margins: 0.2/tie/0.4/0.3/0.2.
- Fig. 3 VSR values: 51.71 and 39.71.
- Llama-AVSR's 0.95%, 25.3%, compression 4/2 and noise-augmented training (its Sec. III-A, Table I).
- DoubleHelix 0.83% with Whisper-medium, AV-HuBERT Large and Llama 3.2-3B on LRS3 only (its Table 1).
- All quoted target phrases.
- Prior, concurrent and later labels: the window runs from 2024-11 to 2025-11, and every label is correct.
- Body length: 6,934 characters. `short` is 189 characters and contains no slot codes.
- Before the Appendix the review uses no banned or pipeline words, and it is in English throughout.

## Findings

1. **Major. The standing "today" value misses a stronger later LLM-based result.**
   - Text at fault: "today it trails the [later] DoubleHelix [[3]], 0.83% with a 3B LLM on the same data". The same claim appears in `standing.today`, the M06 state-of-the-art cell, the State of the art paragraph, `short` ("now behind 0.83%") and linkedin.txt ("A later system (DoubleHelix) now reaches 0.83%").
   - Evidence: AVUR-LLM (Su et al., arXiv 2603.03811 v1, March 2026; also Interspeech 2026, wiki isca-su26_interspeech) reports 0.75% on the same task. Its Table 1 row reads "AVUR-LLM Whisper AV-HuBERT 433 0.75". The text says "attains a WER of 0.75% with LRS3 (433 h setting) ... establishing a new state of the art among LLM-based AVSR models".
     - Task, data and metric match: LRS3 test AVSR, 433 h of labels, WER.
     - It is LLM-based. It uses LLaMA2-7B with LoRA, Whisper Medium as audio encoder and decoder, and AV-HuBERT Large.
     - It appeared in March 2026, before DoubleHelix (July 2026), and DoubleHelix does not cite it.
     - The same table also lists the concurrent Llama-MTSK (same group, cited by the target as [34]) at 0.9% on 433 h. The standing basis omits it.
   - Fix: change "today" to 0.75% AVUR-LLM [later], and name the conditions that decide the comparison: a Whisper-medium encoder-decoder with LLaMA2-7B refinement and visual discrete units, on 433 h. Keep DoubleHelix (0.83%) as the best result with the target's own encoder-plus-LLM-decoder layout and a 3B LLM. Update `short`, `standing`, the M06 cell, the State of the art paragraph and linkedin.txt. Add Llama-MTSK 0.9% [concurrent] to the standing basis.

2. **Major. The "weakened baseline" reservation leaves out that the rerun reproduces the source's own result at the same compression.**
   - Text at fault:
     - "At 8B the 1.09% baseline (Table 1) is weaker than its source's 0.95%, so 'outperforming previous methods' there rests on a rerun".
     - The first bullet of "Where the claims outrun the evidence".
     - `short`: "the 8B gain rests on a weakened baseline".
     - linkedin.txt: "a rerun baseline (1.09%) that is weaker than its own published 0.95%".
   - Evidence: Llama-AVSR's own Table III (433 h, Whisper plus AV-HuBERT, 8B, clean) reports 1.1% at audio and video compression 3/3 and 0.9% at 4/2. The target ran every method at 3/3 (Sec. 3.1). Its 1.09% baseline therefore agrees with what Llama-AVSR itself reports for that setting.
     - The 8B comparison inside the paper is matched (0.96 vs 1.09 at 3/3).
     - What is missing is SMoP at the published best setting, 4/2, which the review already lists as a next step.
     - "Weakened" implies a defective rerun. The evidence shows a weaker compression choice, documented by the source itself.
   - Fix:
     - Reword. Suggested: "at 8B all methods use compression 3/3, at which Llama-AVSR itself reports 1.1% (its Table III), and the published 0.95% uses 4/2. Against that published value SMoP-3 DEDR (0.96%) is level, so 'outperforming previous methods' holds only within the paper's 3/3 setting."
     - In `short` and linkedin.txt, replace "weakened baseline" with "a baseline run at a less favourable compression than its published best".
     - The noise-training difference can stay as a stated open question.

3. **Minor. The M06 `ahead` rests on rule (b), which the margins do not meet. Rule (a) carries it.**
   - Text at fault: "Verdict: ahead, by matched result at 1B and 3B on one dataset."
   - Evidence:
     - At 1B the lead over the best competitor is 0.14 points (3.31 vs 3.45 for MM-Fuser), or about 4% relative<!--calc-->. Table 1 reports no repeated runs and no spread.
     - DCI and MM-Fuser are the authors' own first adaptations to AVSR ("we are the first to investigate their efficacy in AVSR", Sec. 3.1), so they are not prior AVSR results.
     - The design count (0 of 5 earlier VSR or AVSR systems with a language-model decoder use expert projectors, all five read) meets rule (a) on its own. Hunting for counterexamples found none:
       - EVA puts experts in the encoder.
       - MoHAVE is concurrent and puts experts in a non-LLM decoder.
       - Llama-AVSR, VSP-LLM, SynesLM, Personalized Lip Reading and LipGER each use one dense mapping.
   - Fix: state the verdict as "ahead by design (none of 5 earlier systems; Appendix), with consistent matched gains at 1B and 3B whose size against run spread is unknown".

4. **Minor. The absence claim is wider than the population that was searched.**
   - Text at fault: "so the design is a transfer, new to speech recognition".
   - Evidence: the Appendix inclusion rule excludes audio-only recognisers. The audio-only LLM-ASR literature was never searched for MoE connectors.
   - Fix: write "new to visual and audio-visual speech recognition with a language-model decoder".

5. **Minor. A prior in the target's own reference list goes unnamed.**
   - Text at fault: the M06 Usual approach paragraph and the Appendix name EVA and MoHAVE but not the target's ref. [57].
   - Evidence: Sec. 3.5 says "Recent MoE-based AVSR models also use 4 [57] or 8 [58] experts". [57] is Cheng et al., "Mixtures of experts for audio-visual learning", NeurIPS 2024, which is prior. It is not in the collection.
   - Fix: name it in the Appendix as a prior expert-based audio-visual design from the target's reference list. Say that, as published, it adapts frozen encoders for audio-visual event and question-answering tasks rather than projecting into an LLM recogniser. Otherwise state that it was excluded and why.

6. **Minor. The noise-robustness critique leaves out the stronger counter-evidence in the ASR rows.**
   - Text at fault: "In noise (Table 2, Whisper-base, Llama 3.2-3B), SMoP-3 DEDR leads the better of DCI and MM-Fuser by 0.2 to 0.4 points at four SNRs and ties at 5 dB, a thin basis for 'the most resilient method' (Sec. 3.3)."
   - Evidence: the authors write "For both tasks, Llama-SMoP proves to be the most resilient method". In the ASR rows, SMoP-4 is worse than MM-Fuser at 7.5, 5 and 2.5 dB (6.1 vs 5.8, 9.8 vs 9.3, 18.3 vs 17.6). It leads only at 0 and -2.5 dB.
   - Fix: add "and in the audio-only rows SMoP-4 trails MM-Fuser at 7.5, 5 and 2.5 dB<!--calc-->, which contradicts 'for both tasks'".

7. **Minor. The scale arithmetic conflates LLM size with audio encoder.**
   - Text at fault: "The 3B model closes 30% of the 1.71-point gap between the 3B and 8B baselines".
   - Evidence: the 1B and 3B columns use Whisper Base and the 8B column uses Whisper Medium (Sec. 3.2). The gap therefore mixes two changes.
   - Fix: add "(the 8B column also uses Whisper Medium instead of Base)".

8. **Minor. The M04 table cell asserts more than the paper states.**
   - Text at fault: "Voiced; babble noise at test only".
   - Evidence: the target lists flipping, cropping and time masking as augmentation, and is silent on noise in training. It says it follows [11, 33], and [33] trained with noise. The review's own question ("Was noise added in training...?") treats the point as open.
   - Fix: write "Voiced; babble noise at test; training noise not stated".

9. **Minor. The non-LLM comparator is not like-for-like in scoring.**
   - Text at fault: "the [concurrent] AVWhisper-LoRA [[11]] reports 0.56% by fine-tuning Whisper large-v2 on the same 433 h (Table 1)". The same figure appears in the standing basis.
   - Evidence:
     - The same table gives 0.54% for audio-only Whisper large-v2 and 0.59% for TS-Whisper-LoRA. In the LLM papers, audio-only 433 h results are 1.0-1.1% (Llama-AVSR Table I; AVUR-LLM Table 1). That gap points to a different transcript normalisation or scoring.
     - The paper's results hold no AV gain over audio-only (0.56 vs 0.54).
     - DoubleHelix lists AVWhisper at 0.8%.
   - Fix: mark the value as "different text normalisation; audio-only baseline in the same table 0.54%", or drop it from the standing basis.

10. **Minor. A citation lacks its DOI.**
    - Text at fault: reference 8 (EVA) gives no DOI.
    - Evidence: Crossref lists "Robust Audiovisual Speech Recognition Models with Mixture-of-Experts", 2024 IEEE SLT, doi:10.1109/SLT61566.2024.10832196.
    - Fix: add the DOI to refs.json and the .bib.

## linkedin.txt against the review

linkedin.txt matches the review's numbers: 0.96 vs 0.95, 13% and 18%, 0 of 5, and 6 vs 4 experts. Two of its lines carry the faults from Findings 1 and 2: "DoubleHelix now reaches 0.83%" and "rerun baseline ... weaker than its own published 0.95%". Update both together with the review.

Count: 10 findings (2 major, 8 minor).
