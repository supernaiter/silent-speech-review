Evaluator: a language model separate from the writer

# Evaluation: Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in EMG-Based SSIs (doi-10.21203-rs.3.rs-10426456)

Version check: the source is Research Square v1 (posted 23 July 2026), with a 32-page PDF and SHA256 b4f4b214… matching the review. The cover lists three authors and the review matches that. The source manifest lists five authors (adding Jung and Kim), which disagrees with the PDF; this does not affect the review. Every target number in the review was checked against the text: 82.85, 90.17, 91.12, 66.39, 88.21 (Table 2), 82.93 and 66.37 (Table 1, §3.1), and adjusted p = 1.000 and 0.982 (§3.2, §3.3). All match, and 91.12 − 88.21 = 2.91 is correct. The comparator numbers also match their sources: Stafylakis Table 4 ID-W350 43.8 / 23.7 at Nc = 1 / 4; LipLearner 81.7% one-shot (§1, Table 1), 98.75% five-shot (§8.2.2) and the frozen encoder with a linear classifier (§5.2); Walliczek Table 3 Phonemes (CL) 62.4. All seven checked DOIs and four arXiv ids match their titles, venues and years. Tang et al. omits volume 8; this is cosmetic. Body length is 6,797 characters (6,775 without comments). No banned words appear before the Appendix.

Counterexample hunt for "first EMG demonstration": I searched for few-shot, one-shot, prototypical, Siamese, meta-learning, user-defined, customizable and unseen-word EMG silent speech work, and for EMG sign or gesture-to-word work. I found no surface-EMG silent-speech study before July 2026 that enrols words held out of network training from a user's examples. Satterlee 2025 and Kang 2025 draw their reference samples from the trained classes (Satterlee §2.5.1 confirmed). Kanagachalam & Kim (BSPC 112, online 2025-09-25) is described by its own abstract as an EMG-to-speech transduction model with a variational vocoder and cross-accent meta-learning on the Gaddy digital-voicing data, so it is synthesis, not word enrolment. SilentWear (arXiv 2603.02847) adapts by fine-tuning on a fixed 8-command set. Le et al. (arXiv 2609.21288, later) tests unseen sentences without enrolling them. Few-shot new-class EMG work exists only for hand gestures and signs (Rahimian 2021, cited by the target in §1; Shovkoplias 2022). The factual core of the "first" claim survives. The problems are how the boundary is drawn and the denominators.

## Findings

1. **major — the setting boundary changes between the usual approach and the novelty verdict.**
   Text: "The changed component, enrolling new words as stored embeddings or prototypes of a frozen network, is ahead for EMG as a first demonstration" (Verdict), alongside "Of 17 earlier decoders that use few-shot learning, metric matching or words absent from training" (M03 Usual approach), where those 17 come from an any-signal population (plan.json `setting_boundary`: "One population across signals").
   Evidence: rules.txt says "Apply ONE setting definition across slots; published reviews count precedents from any signal when deciding novelty — follow that, or justify a narrower boundary explicitly." Under the review's own any-signal population, the exact design already exists twice before the target: held-out words modelled from 1–16 examples in a frozen embedding (Stafylakis 2017, design A) and user-enrolled silent commands on a frozen encoder (LipLearner 2023, design B, 81.7% one-shot). The review even calls the target "a port" of them. The verdict then narrows to EMG and gives no reason why the signal changes what counts as novel. The target itself (§1) credits few-shot new-class learning on EMG hand gestures (Rahimian 2021; Wang 2023). That makes the EMG-only claim narrower still: it is first for EMG *speech*.
   Fix: choose one of two options. (a) Keep `ahead` and add one sentence that justifies the EMG boundary on grounds the evidence supports. For example: no EMG word corpus exists on the scale of LRW for pre-training, and EMG drifts between sessions, so transfer from video is not given; also state that the claim is limited to speech because EMG gesture few-shot precedes it. (b) Apply the any-signal boundary and change M03 to `standard`, with "first EMG instance of a 2017 design" as the note, and set `standing.at_publication` to match. Under either option, the `short` and `standing.basis` should name the boundary.

2. **major — the EMG denominator and the design counts leave out EMG decoders that the target cites and that meet the inclusion rule.**
   Text: "none of the five earlier EMG decoders in the population enrols a word from the user's examples" (Verdict); "Surface-EMG studies among the 17: 5; enrolling a new word from examples: 0 of 5"; "unseen words without examples 4 [5]"; "Known-item recall: 1.0 (1 of 1 …)" (Appendix).
   Evidence: the inclusion rule admits decoders that "test words absent from training". The target cites Gaddy & Klein 2020 and 2021 as "open-vocabulary synthesis" (§1). Both are in the collection (arxiv-2010.02960, arxiv-2106.01933), both are EMG, both are prior and both have an open-vocabulary condition. They are missing from the population. Benster et al. 2024 (arxiv-2403.05583, EMG open-vocabulary recognition) and Gowda & Miller 2025 (arxiv-2502.05762, EMG, more than 6,500-word vocabulary, evaluated on unseen individuals) are also in the collection and missing. So is Arulkumaran et al., Interspeech 2025 (arxiv-2506.13835, EEG+EMG, "calibration for a novel healthy participant", design F). Lessons require "every decoder the target cites" in the population. With these added, the EMG prior count is at least 10, not 5, and design C is at least 8, not 4. The known-item set of one item hides the gap: the target-cited EMG decoders Gaddy 2020/2021 would be missed. The audit also has `recall_sample: []` and no full-text pattern for this slug, so the absence claim has no recall sample.
   Fix: add these studies with decisions. Recount A–F, the EMG denominator and "no word added" over the larger prior population; the zero for EMG enrolment from examples should hold. Recompute known-item recall over all target-cited decoders in the collection. Record a recall sample. Update the Verdict, the M03 usual-approach line, the table cell, the Appendix and the JSON `emg_prior_unique` / `design_counts_prior`.

3. **minor — the "usual approach" figure joins two designs into one.**
   Text: "9 never add a word after training: they match only the classes the network was trained on, or adapt to a new user on a fixed vocabulary"; table "No word added after training, of 17 earlier studies (9)".
   Evidence: E (6) and F (3) are different designs, joined to make a 9 of 17 plurality. After finding 2, design C may come close to that number.
   Fix: report the largest single design with its own count, or say in the text that it is a grouping of E+F and give both parts.

4. **minor — "exact design" and "port" claim more than the evidence shows.**
   Text: "The paper's exact design, a network trained on other words, frozen, with new words modelled from a few examples in its embedding, is Stafylakis and Tzimiropoulos's"; "The design itself is a port of lip-reading work from 2017 and 2023 that the paper does not cite."
   Evidence: Stafylakis scores with a PLDA model fitted on embeddings of the 350 seen words (arXiv 1710.11201 §3.2.1). The target uses nearest-prototype distance with episodic training and adds a participant-specific training stage. LipLearner trains a per-user logistic classifier (§5.2), not a prototype store. "Port" implies the authors derived their design from these works, which is an inference; the target cites neither.
   Fix: "The same enrolment scheme, a frozen network trained on other words with new words modelled from a few examples in its embedding, was shown on lip video by Stafylakis and Tzimiropoulos (PLDA scoring) …"; replace "is a port of" with "repeats".

5. **minor — the description of the LipLearner comparator is slightly off.**
   Text: "81.7% one-shot on 30 user-registered silent commands" (Verdict, standing.today); ref [3] note "user-defined silent commands".
   Evidence: of the 30 commands, 10 were pre-defined by the researchers, and 20 were user-described or user-created (user-study command set; appendix Table 3). Registration used Voice2Lip: the one-shot example is spoken aloud and the queries are silent. The 98.75% five-shot figure comes from the live study with active or on-demand learning.
   Fix: "81.7% one-shot on 30 silent commands (20 user-defined), registered from one voiced example each". In ref [3], write "silent commands registered by each user (20 of 30 user-defined)".

6. **minor — the Table 1 / Table 2 "inconsistency" is presented without its likely cause.**
   Text: "**One condition, two values.** One-shot Prototypical accuracy with 80 system words is 82.93% in §3.1 and Table 1 but 82.85% in Table 2 …"; Question "Why do Tables 1 and 2 differ …?"
   Evidence: §2.4.1 defines one-shot in two ways. In the "one-shot scenario", one session is the support set and four are queries. In the "k-shot setting" with k=1, one session is the query and one of the other four is the support. Both average over the same 20 ordered session pairs, and episodic training is matched to k, so the difference of 0.02–0.08 points most likely comes from separate training runs. Relation network also differs (72.36 vs 72.35), and the review does not list it. Siamese and Matching are identical in both tables. The finding is correct but small. The useful point is that it shows run-to-run spread that the paper never reports.
   Fix: shorten it to one sentence. Name the two one-shot protocols in §2.4.1, list all three differing cells, and say that the gap (≤0.08 points) is negligible beside the 16-point lead over fine-tuning. Do not present it as a substantive inconsistency.

7. **minor — "fine-tuning settings unstated" is too strong.**
   Text: "with the fine-tuning settings unstated (§2.5)".
   Evidence: §2.5 states the loss (categorical cross-entropy), the optimizer (Adam) and the learning rate (0.001). The number of epochs, which layers are updated, and which pre-training strategy is used are not stated.
   Fix: "with epochs, updated layers and pre-training strategy of the fine-tuning baseline unstated (§2.5)".

8. **minor — a next step the authors already list is not credited to them.**
   Text: "M08: reject words that were not enrolled and grow the set beyond 100 words".
   Evidence: §4 limitations: "the present results provide limited evidence for generalization to words outside the predefined vocabulary … Future studies should evaluate a larger vocabulary and other languages".
   Fix: credit the larger vocabulary to the authors (§4), and keep rejection of words that were not enrolled as the review's own addition.

9. **minor — the JSON verification note is out of date, and Kanagachalam is characterised only from the target's wording.**
   Text: verification_status "whether it enrols held-out words is unconfirmed"; body "The paper places Kanagachalam and Kim [6] … in synthesis (§1)".
   Evidence: the published abstract describes an EMG-to-speech transduction model with a vocoder that includes variational uncertainty, cross-accent meta-learning, and WER on the public (Gaddy) dataset. This is synthesis with no word enrolment.
   Fix: describe [6] from its own abstract (EMG-to-speech, cross-accent meta-learning) and remove the "unconfirmed" status line.

10. **minor — design classification counts carry the label "pattern match".**
    Text: "Designs (pattern match tier, unique prior studies)"; "Usual design: no word added after training, 9 of 17 (pattern match)"; slots.json M03 `matched_tier: "pattern match (unique studies)"`.
    Evidence: the A–F counts are per-study design decisions over a screened population, not keyword matches. The label understates them and conflicts with the denominators given.
    Fix: label them as design counts over the screened prior population (unique studies), consistent with finding 2.

Count: 10 findings (2 major, 8 minor).
