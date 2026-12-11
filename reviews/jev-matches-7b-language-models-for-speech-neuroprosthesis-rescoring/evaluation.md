Evaluator: a language model separate from the writer

Review: jev-matches-7b-language-models-for-speech-neuroprosthesis-rescoring (wiki pid arxiv-2609-33538-jevres, arXiv 2609.33538v1, 27 Sep 2026). Evaluated 2026-12-11.
Sources checked: target text (papers/arxiv-2609-33538-jevres/source/text.txt, the right article, v1); LightBeam (papers/arxiv-2603.14002-lightbeam, v1 14 Mar 2026); BIT, Zhang et al. (papers/arxiv-2511.21740, v5; v1 Nov 2025); LISA (arxiv-2403.05583 v1); DCoND (arxiv-2411.10657 v1); Brain-to-Text '24 lessons (arxiv-2412.17227 v1); time-masked Transformer (arxiv-2507.02800); Card 2024 and Willett 2023 main texts; Crossref for the LightBeam and NEJM DOIs. The authors' GitHub repository could not be opened from here; its content is judged only through the quotes in notes.json.
Gate: check_review.py 0 FAIL / 0 WARN, body 6,957 characters.

## Findings

### 1. major: the standing "level with the best" uses an in-paper arm as the prior best, cites it to the wrong paper, and misses earlier T15 results
Text at fault: Verdict sentence 1, "level with the reference rescorer OPT-6.7b at 7.80% (7.20%) [[1]], [[2]]"; verdict.json `standing.at_publication: "level with the best"`, `prior_best: "7.80% and 7.20% for OPT-6.7b, the reference pipeline's rescorer, on the same lists [@card2024]"`.
Evidence:
- 7.80% and 7.20% are the target's own arms (Table 1). Card et al. 2024 [2] never reports them. A baseline run inside the paper is a control, not a prior published result.
- The target's OPT arm does not reproduce the reference pipeline. Its lists come from "the published Kaldi decoder with an OpenWebText 3-gram" (Sec. 4). The reference pipeline uses a 5-gram first pass followed by OPT-6.7b. BIT, App. Table 5, gives "5-gram LM with beam search + OPT sentence re-scoring", and LightBeam, App. Tables A3/A4, gives the published weights: acoustic 0.325, n-gram 0.45, LLM 0.55. The target also z-scores and length-normalises the scores (Sec. 3). So the "reference rescorer" is a weaker variant, run on 3-gram lists.
- Earlier T15 results exist for the same released network with the published 5-gram + OPT stage. "RNN (Baseline) 6.67%" on the Brain-to-Text '25 hold-out of 1,450 sentences (BIT [7], Table 2; first public Nov 2025, so prior). LightBeam Table 1 has "WFST-Based (Orig.) ... 6.67 7.00" (public / private, one seed from the original authors). Both are on the hidden test, not on the validation split, but they are the best prior published values from the same network and rescorer family. They sit below the target's 7.46% at the published weight.
- On the validation split itself, LightBeam (concurrent by month) reports 6.36% ± 0.05 (10 seeds) for the baseline GRU with its own decoder (Table 3). Its language model was fine-tuned with "the combined training and validation sentences" (Sec. 3.4), so that number is not clean either.
Fix: set `at_publication` to "no shared measure". The headline is the gap between two rescorers on the paper's own 3-gram lists. No prior system result exists on the 978-sentence test half. Cite [1] alone for 7.80/7.20. Add one clause to Verdict sentence 1: the prior published value for the same released network with the published 5-gram + OPT stage is 6.67% / 7.00% on the hidden '25 hold-out [BIT; LightBeam]. Also say that the paper's OPT arm runs on 3-gram lists, not on the published 5-gram first pass. Change `prior_best` to that value with its condition. Add the 3-gram vs 5-gram difference to the M06 table cell, and add a question for the authors: does Jev's lead over OPT survive on the published 5-gram lists?

### 2. major: the M07 usual approach conflates multi-model generative merging with n-best list selection
Text at fault: "5 of 11 prior benchmark studies give the whole list to one model, hosted GPT-3.5 or GPT-4 in 4 [4], [6], [5], [7] and a local Llama 3.1 8B in 1 [8]", together with Verdict "reading the whole list in one call is the design of 5 of 11 prior benchmark studies". Table cell M07: "Whole list read in one call, of 11 prior (5)".
Evidence: four of the five priors pass the top-1 outputs of several models to a generative model that rewrites them. None passes one decoder's n-gram 100-best list for selection:
- Brain-to-Text '24 lessons [5]: "These ten candidates are then merged into a single hypothesis using either a fine-tuned GPT-3.5 model, or GPT-3.5 with in-context learning."
- DCoND [6]: "Given an ensemble of phoneme and transcription ..."
- Time-masked Transformer [8]: "fine-tuned Llama 3.1 8B ... on the outputs of 10 seeds"
- BIT [7]: "merge the phoneme and sentence outputs from these 29 models"
- LISA's Brain-to-Text '24 entry also used "an ensemble of 10× LSTM" (Sec. 5). LISA's "Direct top 10 beams" prompt (Table 4) was run on silent EMG, not on neural data.
These designs can produce sentences outside the candidate set and depend on ensembles. The typed format exists to remove both properties. The count as written overstates how familiar the target's design is.
Fix: rewrite the Usual approach line, for example: "5 of 11 prior benchmark studies merge the top outputs of 10 to 29 decoders with one generative LLM call (hosted GPT-3.5/4 in 4, local Llama 3.1 8B in 1); none passes one decoder's n-best list to a model that only selects. The closest list-selection precedent is LISA's top-10-beam prompt on silent EMG [4]." Keep `standard` only if the reason is stated as the repetition rule: a new component, one participant, a result level with OPT. Say so explicitly instead of resting it on the 5-of-11 count. Update the table cell to match.

### 3. major: M13 "ahead (design)" is earned by reporting, not by design, and rests on weak repetition and a borderline label
Text at fault: "Deployment (M13) is ahead: no prior benchmark study prices or times the language stage (Appendix)"; "Verdict: ahead, as the first stage-level price and latency accounting, measured from two client sites"; slots M13 `verdict: "ahead"`.
Evidence:
- The deployment design, a hosted LLM API call as the language stage with no local GPU for it, already appears in four of the review's own M07 priors (GPT-3.5/4 in LISA, DCoND, Brain-to-Text '24, BIT). What is new is that the paper measures it. Rule 7 grants ahead by design, matched result or first demonstration. A cost accounting is none of these: it is an evaluation practice.
- "Times the language stage" has a near precedent. LightBeam Table 1 reports RTF, peak RAM and VRAM for the WFST + OPT stage ("WFST-Based (Re-impl.) ... 322.9 ... 0.01"). It was first public on 2026-03-14, which is 6 months and 13 days before 2026-09-27. By day it is prior, and only the month-level window makes it concurrent. Either way, "first ... latency accounting" is fragile.
- The measured answer goes against the deployment. Latency is about ten times worse: 282 vs 27 ms median (Table 4). The cost advantage holds only against a dedicated GPU that sits mostly idle: at full use the GPU costs $0.029 vs $0.069 per thousand, and it wins above 43% utilisation (Sec. 5.3).
- Repetition: one hosted model, one participant, and price from one token sample of 140 lists. The two client sites (Finland, London) repeat only the latency of the same service. The review denies ahead to the novel typed output on "one participant" (M07), yet grants it here on equally thin repetition. That is inconsistent.
Fix: set M13 to `standard`, and credit the accounting in the text: "the first money-cost accounting of the language stage in this population (Appendix); latency goes against the hosted call". Drop "or times" from the absence claim, or name LightBeam's RTF/memory measurements beside it. Reword the Verdict sentence to match. Change the table note from "First accounting" to "Cost reported; slower than a local GPU". If ahead is kept, name which rule (a, b or c) it meets, and apply the same repetition standard as M07.

### 4. major: undated material from the authors' repository is used as evidence and labelled [concurrent]
Text at fault: M07 "Verdict: standard, because ... and the authors' pre-registered T12 replication meets the margin in two of four comparisons [[9]] [concurrent]"; claims list "Training-text overlap is 107 test sentences, not 83 (Sec. 5.4), by the authors' own correction, which changes no conclusion [[9]]"; reference 9, "accessed 2026-12-11 [concurrent]"; slots M11 note "Overlap 83, corrected to 107."
Evidence:
- The README and T12 pre-registration belong to no public version of the paper. arXiv has only v1, and the review is meant to judge the first public version. Their first-public date is unknown: an access date is not a publication date, so the correct label is "date unresolved", not [concurrent].
- The repository is a mutable, unreviewed source, yet it is cited as a reason in a slot verdict.
- The review's own notes quote "the other two are inconclusive (point estimates +0.10 ...)". In those two comparisons the point estimate favours the 7B model. The review drops this, so "meets the margin in two of four" reads more favourably than the source.
- verification_status itself says the repository describes "a later version". That conflicts with using it as the basis of the verdict.
Fix: remove the T12 clause from the M07 verdict reason. Move both items to Questions for the authors, for example: "Your repository reports a pre-registered T12 replication (two of four comparisons within the margin, the other two with point estimates +0.10 and +0.08 against Jev) and an overlap count of 107; will these appear in a revised version?" Relabel ref 9 "date unresolved". Put the paper's own value (83) in the M11 cell.

### 5. major: the claims-section objection to position bias drops one of the three open models
Text at fault: "Sec. 5.2 says the open models' answers track label position, yet they put 28% to 35% of answers on label A against 72% for Jev (Table 3)".
Evidence: Table 3 has three open typed arms. The paper counts Laya (421M, open) among "the three open models" (Sec. 5.2). Laya puts 69% of its answers on A, and its departures pick the truth only 2.3% of the time. That is the pattern the authors call position tracking. The 28–35% range covers only Qwen2.5-7B and OPT-6.7b. The objection is fair for those two models but not for the open models as a group.
Fix: "For Qwen2.5-7B and OPT-6.7b (28% and 35% on label A, Table 3) position bias does not explain the failure; Laya's 69% on A fits it. Without a shuffled-order control on this decoder, the paper cannot separate the two explanations." Keep the point about no shuffled-order control.

### 6. minor: 67.9% / 68.0% misread
Text at fault: "Alone, Jev picks the exact sentence in 67.9% of lists, the decoder's top candidate in 68.0% (Table 3)".
Evidence: in Table 3, 68.0% is the share of lists where the decoder's top candidate is the truth ("Decoder's top candidate ... 68.0%"). Jev picks label A in 72% of lists.
Fix: "Alone, Jev picks the exact sentence in 67.9% of lists, against 68.0% for the decoder's top candidate, and it picks that candidate 72% of the time (Table 3)."

### 7. minor: LISA's format failures belong to one prompt variant
Text at fault: "3% of answers broke the format, and keeping them pushed word error above 30% [[4]]".
Evidence: LISA App. A.4.1 is the chain-of-reasoning prompt ("Respond first with your reasoning ... 'TRANSCRIPT: '"). The 3% noncompliance and the ">30%" refer to that variant. Table 4 shows chain of reasoning at 19.5%/19.2%, against 18.0%/17.6% for direct top-10 beams.
Fix: "with a chain-of-reasoning prompt, 3% of answers broke the format, and keeping them pushed word error above 30% [4]".

### 8. minor: Laya is not a general language model
Text at fault: "is shown only for open models of 421M to 7B parameters (Table 3, Sec. 4)".
Evidence: Laya is "an open 421M typed-decision model" (Sec. 4). The general models tested are OPT-6.7b and Qwen2.5-7B.
Fix: "is shown only for two open general models of 6.7B and 7B parameters (Table 3)".

### 9. minor: wrong location for 62 ms
Text at fault: "a median 62 ms at the provider (Table 4, Sec. 5.3)".
Evidence: Table 4 lists only 282/346 ms for Jev. The 62 ms (London, proxy header) is in Sec. 5.3 and the abstract.
Fix: "(Sec. 5.3)".

### 10. minor: `short` says "cheaper" without its condition
Text at fault: verdict.json `short`, "cheaper but slower".
Evidence: Table 4 and Sec. 5.3 give $0.069 for Jev against $0.029 per thousand for a fully used GPU. Jev is cheaper only at one user's volume against a dedicated GPU.
Fix: "cheaper at one user's volume but slower".

### 11. minor: LightBeam chronology label
Text at fault: "[concurrent]" on [3] throughout, and the Appendix line "[concurrent] means 2026-03 to 2027-03".
Evidence: LightBeam v1 is dated 14 Mar 2026 (arXiv stamp in its text), and the target is dated 27 Sep 2026. That gap is more than six months by day. The month-level window counts it as concurrent. This does not change the "today" anchor, but it bears on finding 3.
Fix: state the boundary rule once in the Appendix (month granularity) and use it consistently. Alternatively, treat LightBeam as prior and name its RTF/memory measurements in M13.

### 12. minor: linkedin.txt carries findings 2, 3, 4 and 10, and omits the 3-gram condition
Text at fault:
- "5 of 11 earlier Brain-to-Text studies do it, mostly with hosted GPT-3.5/GPT-4" (finding 2);
- "the first study to price and time the rescoring stage" (finding 3);
- "$0.069 per thousand sentences vs a rented GPU" (finding 10: a fully used GPU is $0.029);
- "The authors' own pre-registered T12 replication meets the margin in two of four comparisons" (finding 4: undated repository material, and the other two lean against Jev);
- "replaces the GPU rescoring stage of the T15 brain-to-text pipeline (OPT-6.7b)" (finding 1: on 3-gram lists, not the published 5-gram pipeline).
Fix: after triage, regenerate the post from the corrected review, for example:
- "earlier studies merge several decoders' outputs with one GPT call; none selects from one decoder's n-best list";
- "the first to price the rescoring stage";
- "$0.069 per thousand vs $43.68 a day for an idle dedicated GPU; a fully used GPU is cheaper";
- drop the T12 sentence, or label it "the authors' repository, not yet in the paper".

## Count
12 findings: 5 major (1, 2, 3, 4, 5), 7 minor.
