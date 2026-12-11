Evaluator: a language model separate from the writer

Evaluation of the MoDAl review (arxiv-2605.00025), 2026-12-11. Inputs: the review .md, verdict.json, slots.json, <slug>.json, both audits, claims.md, notes.json, plan.json, linkedin.txt. Sources checked: the target (arXiv v3, sha256 53d9bbc3…, v1 published 2026-04-22 per arXiv API); BIT arXiv 2511.21740 (v5 in the collection, v1 fetched to check the v1 numbers); Feng et al. Interspeech 2024; Willett et al. 2023; Feghhi et al. 2507.02800; Neuro2Semantic (Interspeech 2025); the published BIT and MAS-BIT reviews on origin/main of silent-speech-review (eae34eb); the BrainWhisperer work dir. Crossref checked for 10.1145/3776574.3832754, 10.21437/Interspeech.2024-382, 10.21437/Interspeech.2026-2947 and 10.1038/s41586-023-06377-x: all match title, venue and year. check_review.py: 0 FAIL, 0 WARN, body 6,917 characters.

Numbers verified against the paper: 17.7 ± 0.4 and 18.8 ± 0.5 holdout, 21.6 ± 0.1 and 22.4 ± 0.2 test, 26.3 / 24.7 for Feng (Table 1); 23.9 / 22.0 / 26.1 / 22.2 / 21.6 (Table 2); 24.0 / 22.2 / 22.3 / 22.5 (Table 3); 15.4 cascade and the online 23.8–24.7 note (Table 1); R² .87 / .75 (Table 5); "are selected based on test-set WER" (Sec. 4.1); "arises entirely from the decorrelation mechanism" (Sec. 1, Abstract). Calculations 7.0, 2.03, 10.8, 0.4, 0.2 are right. BIT 15.67% end to end, Aero1-Audio 1.5B and the contrastive aligner are in BIT v1 (2025-11-21) as well as v5. Chronology labels are right (BIT, LightBeam, Anand et al. are within six months; MAS-BIT, 2026-11-22, is [later]).

## Findings

1. **Major. The reason for M03 `ahead` gives the objective credit for a lead that the paper's own ablations assign mostly to other changes.**
   Text at fault: "Against prior work the objective is ahead on result: 17.7% against 24.7% on the same hidden holdout, a 7.0-point lead far beyond the 0.4-point seed interval" (M03 section), and the slots note "Beats best prior end-to-end".
   Evidence: Table 2 row 1 (cross-entropy only, three encoders, neither new term) scores 23.9 ± 0.7 on test, already 2.4 points below Feng et al.'s 26.3. That is about half of MoDAl-Full's 4.7-point test lead, with neither the contrastive nor the decorrelation term<!--calc-->. Table 8: without the ResCNN front end 25.0, without channel dropout 26.4. The decoder also differs: Feng et al.'s best decoder was Llama 2-7B (also GPT-2 and OPT); MoDAl uses Aero-1-Audio-1.5B, and swapping in Qwen2-Audio-7B gives 27.6. The objective's own measured share is 23.9 → 21.6 = 2.3 points (contrastive 1.9, decorrelation 0.4), all on the split used for model selection. The decorrelation benefit also disappears at batch 64 (Sec. 4.3.1; Table 8, 23.9). The authors say this themselves, and the review should credit them for it. Rule (b) needs the component to carry a matched-condition lead over the best prior result. The 7.0-point holdout lead belongs to the system (standing), not to M03.
   Fix: base `ahead` on rule (a), design. None of the 8 prior T12 decoders trains with a neural-text contrastive or decorrelation term, and none of the 22 decorrelation matches across the whole collection trains one between neural encoders (Appendix). The deciding priors Feng and Willett were read. State the repetition: 5 seeds, one participant, one dataset. Rewrite the M03 paragraph so that: about half of the test lead over Feng et al. appears with neither term (Table 2 row 1 against Table 1)<!--calc-->; the objective's share is 1.9 + 0.4 points on the selection split; the decorrelation gain vanishes at batch 64. Change the slots note to "New objective on these recordings; its share is 2.3 points on the selection split." If the writer holds that a design `ahead` needs a gain outside the selection split, the verdict becomes `standard`. In my view, `ahead` by design holds narrowly; `ahead` by result does not.

2. **Major. A central overclaim is missing from "Where the claims outrun the evidence".**
   Text at fault (paper, Sec. 4.2): MoDAl-1's 3.9 / 5.9-point gain over Feng et al. "is attributable to contrastive alignment with text in the MoDAl space", "despite sharing the same two-stage paradigm ... and BiGRU encoder architecture".
   Evidence: the cross-entropy-only three-encoder model (Table 2 row 1, 23.9) is already 2.4 points below Feng et al.'s 26.3. MoDAl also adds a ResCNN (Table 8, 3.4 points), channel dropout (4.8 points) and a different decoder family. There is no one-encoder cross-entropy-only row, so the attribution is never isolated.
   Fix: add a bullet: "The gain over Feng et al. 'is attributable to contrastive alignment' (Sec. 4.2), but the three-encoder model without it already scores 23.9% against 26.3% (Table 2, row 1), and the ResCNN front end and the decoder also differ (Table 8; Feng et al. Sec. 3)<!--calc-->." Add a question: "What does a one-encoder model with cross-entropy only score?"

3. **Major. The contrastive term is wrongly attributed to BIT as its introducer.**
   Text at fault: Verdict "its largest step is the text-contrastive term that BIT introduced"; linkedin.txt "a text-contrastive term that BIT introduced"; Appendix "contrastive term 0 of 8 (first in the [concurrent] BIT [3])".
   Evidence: before BIT, neural-to-text-embedding contrastive alignment followed by text generation existed in intracranial EEG. Shams et al., "Neuro2Semantic", Interspeech 2025 (doi 10.21437/Interspeech.2025-1010; arXiv 2506.00381, first public 2025-05-31; collection id isca-shams25-neuro2sem): "we train an LSTM adapter to align neural data with a pre-trained text embedding space ... using a contrastive loss function". EEG (arXiv 2506.00854, 2025-06) and MEG (arXiv 2505.13446, D-SigLIP to text) have the same design. Rules require precedents from any signal when judging novelty. The T12-scoped count (0 of 8) is correct; "introduced" is not.
   Fix: "the text-contrastive term, first used on these recordings by the [concurrent] BIT and earlier in intracranial EEG [Neuro2Semantic]". Add the reference as prior. Change the Appendix wording to "first on these recordings in the [concurrent] BIT".

4. **Minor. The prior cascade figures in standing and in "claims outrun" are not the best prior values.**
   Text at fault: verdict.json `prior_best` "8.00% single model and 5.77% ensemble"; body "the organisers' single model 8.00% and the best 2024 entry 5.77%"; linkedin "cascaded systems were at 5.77-8.00%".
   Evidence: Feghhi et al. 2025 (arXiv 2507.02800, 2025-07, prior, already cited as [10]), Table 1: "Time-Masked Causal Transformer ... 5.68 w/ Llama 3.1 8B" on the '24 holdout. BIT's Table 1 lists "Feghhi et al. (2025) 7.98%" as a single model and "+ Ensemble 5.68%".
   Fix: give the best prior cascade as 5.68% (merged, Feghhi et al. [10]) and the best prior single model as 7.98% [3]. "Best 2024 entry 5.77%" may stay only if 5.68% is added.

5. **Minor. BIT's end-to-end ensemble (10.22%) is omitted, unlike in the sister reviews.**
   Text at fault: Verdict and M03 "State of the art" give only BIT's 15.67%.
   Evidence: BIT v1 abstract (2025-11-21): "reduces the word error rate (WER) of the prior end-to-end method from 24.69% to 10.22%". The published MAS-BIT review cites "BIT's end-to-end ensemble (10.22% / 7.76%, Table 1)". The BrainWhisperer review gives BIT's '25 single and ensemble (11.06% / 7.76%).
   Fix: "15.67% for one model, 10.22% with an LLM-merged ensemble [3] [concurrent]". MoDAl is a single model, so 15.67% remains the like-for-like figure.

6. **Minor. The Verdict's novelty wording for area 44 contradicts the M05 section.**
   Text at fault: "Feeding the area-44 arrays (M05) is a design no earlier decoder of these recordings used (Appendix)"; Appendix "area 44 as input 0 of 8".
   Evidence: Willett et al. 2023 (Extended Data, quoted in the audit) trained an RNN on the area-44 arrays: "word error rates from IFG recordings appear to be at chance level (~100%)". The review's own M05 paragraph says so. MoDAl's Sec. 3.1 adds that "including it degrades decoding performance".
   Fix: "no earlier decoder of these recordings kept the area-44 arrays in its final input; Willett et al. tested and dropped them (Appendix)". Adjust the Appendix and table cell wording the same way.

7. **Minor. The state-of-the-art line omits the conditions that decide MAS-BIT's 6.929%.**
   Text at fault: "6.929% end-to-end on the '24 holdout (MAS-BIT, 2026)" (M03, M05, table cells).
   Evidence: the published MAS-BIT review states that MAS-BIT trains with one seed (App. A.4) and starts from BIT encoders with label-free cross-species pretraining on additional recordings.
   Fix: "6.929%, one model, one seed, BIT-pretrained encoder (extra unlabelled recordings), no external LM".

8. **Minor. Wrong location given for BE(1)'s inputs.**
   Text at fault: "BE(1) also receives area-6v spike power (Table 3)".
   Evidence: Table 3 rows do not give inputs. The input composition is in Sec. 3.2.2 (X(1)) and in the text "(area 6v+44 spike power vs. area 44 only)" (Sec. 4.3.2) and "BE(1) (area 6v+44 spike power)" (Sec. 4.4.3).
   Fix: cite Sec. 3.2.2 and Sec. 4.4.3.

9. **Minor. "Selection on the test set" needs its context.**
   Text at fault: "the set used for model selection"; "models 'are selected based on test-set WER' (Sec. 4.1)"; M12 choice "selection on test WER".
   Evidence: the 880-sentence partition the paper calls "test" is the benchmark's validation split in earlier work. Feghhi et al. Sec. 3.3: "All hyperparameter tuning was performed on the validation set". Selecting models there is normal practice, and the holdout is untouched. The real defect is that every ablation is reported only on that split. The review's point stands, but a reader may think the holdout was contaminated.
   Fix: add once: "(the benchmark's validation partition, called test in the paper)".

10. **Minor. Concurrent papers are labelled as prior in the topic table.**
    Text at fault: M03 audit `read_fulltext` entries for arxiv-2511.21740 (BIT) and arxiv-2510.22603 (Anand et al.) carry `role: "prior"`, and both appear in `tally.read_prior`.
    Evidence: BIT is from 2025-11-21 and Anand et al. from 2025-10-26, both within six months of 2026-04-22. The review text labels them [concurrent] correctly. This table will be published to components/M03.
    Fix: relabel both as concurrent or nearest-design reads, and keep `read_prior` to the read prior papers (Feng, Willett).

11. **Minor. The M06 row hides gain-carrying differences.**
    Text at fault: M06 "BiGRU encoder, utterance-level side encoders, QLoRA LLM | GRU encoder; LLM decoder as in Feng et al. | standard".
    Evidence: MoDAl adds a ResCNN front end (Table 8: 25.0% without) and uses an audio-language model (Aero-1-Audio-1.5B), not Feng et al.'s text LLMs (GPT-2, OPT, Llama 2-7B). Per finding 1, these carry part of the lead.
    Fix: choice "ResCNN + BiGRU encoder, utterance-level side encoders, QLoRA audio-LLM (Aero-1-Audio-1.5B)"; note "front end and decoder differ from Feng et al.; same decoder as the concurrent BIT". The verdict can stay standard.

12. **Minor. linkedin.txt repeats the errors above and adds one of its own.**
    Text at fault: "the objective beats prior end-to-end work, mostly through a text-contrastive term that BIT introduced"; "cascaded systems were at 5.77-8.00% on that holdout"; "its own Table 2 shows half of it without decorrelation".
    Evidence: findings 1–4. "Mostly through" is wrong: the cross-entropy-only model already accounts for about half of the test lead over Feng et al., more than the contrastive step (2.4 against 1.9 points). The half-of-the-gain comparison uses Table 2 row 2 against MoDAl-1 in Table 1.
    Fix: "the new objective is a first on these recordings, though about half of the lead over earlier end-to-end work appears without it"; "cascaded systems were at 5.68-8.00%"; "its own Tables 1 and 2 show half of it without decorrelation". Add BIT's 10.22% ensemble if space allows.

13. **Minor, about the sister review rather than this one. The chronology label conflicts between reviews.**
    Text at fault (published MAS-BIT review, M12 section): "[concurrent] MoDAl reports 18.8 ± 0.5".
    Evidence: MAS-BIT v1 is 2026-11-22 and MoDAl v1 is 2026-04-22, seven months apart, so MoDAl is prior work for MAS-BIT. This review's [later] label for MAS-BIT is correct.
    Fix: correct the label in the MAS-BIT review in a later pass. No change needed here.

Consistency checks that passed. 24.7% (24.69%) for Feng et al., 15.67% for BIT single, 6.929% for MAS-BIT and 5.01% for LightBeam agree with the BIT, MAS-BIT and BrainWhisperer reviews. BrainWhisperer concerns '25 (T15) only and does not conflict. M07 `standard` through the earlier end-to-end precedent (Feng et al.) matches the MAS-BIT review's reasoning. The BIT review rates BIT's end-to-end decoder `behind` against the 8.00% cascade; this review's end-to-end-only standing is acceptable because the standing names the condition and gives the cascade values.

13 findings: 3 major (1, 2, 3), 10 minor.
