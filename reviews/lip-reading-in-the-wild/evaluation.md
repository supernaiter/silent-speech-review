Evaluator: a language model separate from the writer

# Evaluation: Lip Reading in the Wild (Chung & Zisserman, ACCV 2016)

Files checked: lip-reading-in-the-wild.md, verdict.json, lip-reading-in-the-wild.slots.json, the three audits, claims.md, plan.json. Target text: wiki papers/doi-10.1007-978-3-319-54184-6_6/source/sc_text.txt (ACCV version; correct article). Comparators checked in source: Neti et al. 2000 (oa-W3099202502), Petridis & Pantic 2016, Wand et al. 2016, WLAS (arxiv-1611.05358), SyncVSR (arxiv-2406.12233), SwinLip (arxiv-2505.04394), Ma et al. 2022 (arxiv-2209.01383); outside the wiki: Koller, Ney & Bowden, ICCV Workshops 2015 (author PDF, personalpages.surrey.ac.uk/r.bowden/publications/2015/Koller_ACVR_ICCV_2015.pdf) and Pfister, Charles & Zisserman, BMVC 2013 (bmva-archive.org.uk/bmvc/2013/Papers/paper0020/paper0020.pdf).

Verified correct: 61.1% / 57.0% / 3D deficit about 14% / 91.4 vs 89.7 vs 81.8 (Table 4, Sec. 4.1); Petridis & Pantic 81.8% is speaker-dependent (first 3 utterances per subject train, last 2 test); Wand et al. are speaker-dependent ("experiments are speaker-dependent"); the 73.5% OuluVS2 entry is credited to [44], Zhou et al. TPAMI 2014, a year before OuluVS2 (FG 2015); week gap and date split (Sec. 2, Stage 5; Table 3); IBM 290 subjects, about 10,500 words, unused 5-hour CNN/C-SPAN set; SyncVSR 93.2 ± 0.1 / 95.0 ± 0.0, three seeds (Table 1); SwinLip 90.67% (Table 7, Table 9) and Ma et al. 90.4% (from scratch). All nine DOIs and the arXiv ids match their titles, venues and years. No banned or pipeline words before the Appendix; `short` has no slot codes; M12 section undoes a named conclusion (the OuluVS state-of-the-art claim). Concurrent/later labels are right (WLAS Nov 2016, Stafylakis Mar 2017, SyncVSR Jun 2024).

## Findings

1. **Major. M11 "ahead": the absolute absence claim is false within the review's own population.**
   Text: Verdict "as none of 120 earlier lip-reading recognizers used broadcast video or subtitle labels (Appendix)"; slots M11 note "none of 120 earlier recognizers used broadcast video"; M11 Usual approach "Laboratory, studio or in-car recordings, in all 120 earlier recognizers with source text".
   Evidence: the M11 audit includes `t:koller2015mouth` (Koller, Ney, Bowden, "Deep learning of mouth shapes for sign language", ICCV Workshops 2015, cited by the target as [16]) as a prior recognizer, with the reason "CNN viseme classifier on mouth images of signers in weather-forecast broadcasts", yet codes its design as "laboratory, studio or in-car corpus (described by the target)". The target describes it only as "a sign language dataset" (Sec. 1.1), and the paper itself (Sec. 4) says: "The corpus consists of a total of 190 TV broadcasts of weather forecast recorded on German public TV" (RWTH-PHOENIX-Weather). So 1 of 131 included priors trained and tested a mouth-shape recognizer on broadcast video. The "120 with source text" denominator leaves it out only because the wiki has no text, but the paper is openly available from the author's page. Nothing earlier on BBC or other TV lip reading turned up beyond this (LiLiR and TCD-TIMIT are studio recordings; MOBIO is not a lip-reading recognizer; the IBM broadcast-news set was not used, as the review says).
   Fix: recode Koller 2015 as broadcast video (design counts: broadcast decoder data 1 of 131; laboratory/studio/in-car 120 of 120 with source text plus the rest), and name it in M11 as the closest earlier broadcast design. "Ahead by design" can stay on scale and task: more than 1,000 voiced speakers and 500 word classes, against 7 signing interpreters and 12 reduced viseme classes from silent mouthings. Replace "none of 120 ... used broadcast video" in the Verdict, M11 and the slot note with, for example: "the only earlier recognizer on broadcast video classified 12 mouth shapes of 7 sign-language interpreters [Koller 2015]".

2. **Major. M02 "ahead": same-group and nearest priors for subtitle or transcript supervision from TV are missing.**
   Text: M02 "Usual approach: Prompts or transcripts supplied with a recorded corpus, in all 120 earlier recognizers"; "Verdict: ahead by design"; slot note "No earlier lip reader derived its training labels from subtitles".
   Evidence: (a) Koller 2015 (target [16]) trains its mouth-shape CNN with weak labels from the broadcast's spoken-German transcripts: "Our approach relies on spoken language transcripts as a source of weak supervision" (Sec. 1), which the review's own population classifies as a recognizer. (b) The authors' group had already learned visual models from BBC TV subtitles: Buehler, Everingham & Zisserman, CVPR 2009, "Learning sign language by watching TV (using weakly aligned subtitles)" (target [2]); Everingham, Sivic & Zisserman, BMVC 2006, subtitle and script alignment for naming characters in TV video, with lip motion to find the speaker (target [6]); Pfister, Charles & Zisserman, BMVC 2013, "Large-scale learning of sign language by watching TV", which uses subtitles as weak supervision and a mouthing classifier ("co-occurrences of lip and hand motion can be used to substantially narrow down the correspondence search space"). The target cites [2, 6] for its OCR step (Sec. 2, Stage 2). The rules require the authors' own earlier designs to be counted as same-group priors. None appears in the review or in the M02 audit (whose subtitle-derived count is 0 of 120).
   Fix: keep "ahead" as a first demonstration only for lip-reading word labels: subtitles force-aligned to the audio, with no human labelling of the training set. State in M02 that the design carries over the group's subtitle supervision for sign language from BBC TV [Buehler 2009; Pfister 2013] and that the nearest lip-reading prior used weak transcript labels on broadcast video [Koller 2015]. Add these to the audit as read priors, with dates, and to the references. Drop "or subtitle labels" from the Verdict's absolute claim, or limit it to "subtitle-aligned word labels".

3. **Major. Slot denominators: `n` is the whole collection, set even where `matched` is null.**
   Text: slots.json `"n": 7388` on all 13 slots; M06 `"matched": 101`, M02/M11 `"matched": 120`.
   Evidence: the rules say `n` is an integer only when `matched` is set and the counts are design counts with denominators at the target's time. The Appendix gives 101 of 120 and 120 of 120, not out of 7,388. Rendered as "101 of 7,388", the count misstates the usual approach. Also, the M06 101 is the complement of a deep-network keyword count ("deep-network keyword 19 of 120 (upper bound)"), not a design classification.
   Fix: set `n` to 120 (or 131 once finding 1 is applied) for M02, M06 and M11, and to null on every slot whose `matched` is null. In the Appendix, label M06 "hand-crafted features, 101 of 120 (120 minus 19 keyword matches for deep networks)", or classify the 19 by design.

4. **Minor. The concurrent 76.2% was reached under different training conditions, but the text does not say so.**
   Text: Verdict "within four months [concurrent] work reached 76.2% [[2]]".
   Evidence: WLAS Sec. 5.3: "The network is fine-tuned for one epoch to classify only the 500 word classes"; the model was trained on the much larger LRS BBC sentence corpus. The 76.2% is 1 − 23.8% WER (WLAS Table 8). The standing task is defined as "trained on LRW only".
   Fix: "76.2% after pre-training on the authors' larger BBC sentence corpus [2]", or keep only 83.0% as the like-for-like concurrent figure.

5. **Minor. Today's best uses audio at training; the conditions should say so.**
   Text: verdict.json standing.basis "Today's value is on the same released test split, visual input, LRW training video only"; Verdict "the best today is 93.2% ... [[4]]".
   Evidence: SyncVSR adds an audio-token synchronisation loss (L = L_task + λL_Sync, Sec. 2). SwinLip Table 9 marks SyncVSR with "∗ indicates that audio data was used". The best visual-only result without word boundaries is SwinLip at 90.67% (Table 9). The M06 section mentions the audio-token targets, but the standing and the Verdict do not.
   Fix: add "with audio-token targets during training" to the Verdict and the standing, and, optionally, "90.67% without audio at training [10]".

6. **Minor. M06 state of the art: SwinLip is not a residual trunk.**
   Text: "3D-convolution stems with residual trunks and temporal back ends ... 90.67% (2025) [[10]]".
   Evidence: SwinLip replaces the ResNet18 encoder with a Swin Transformer encoder (Table 7: "SwinLip visual encoder and the ResNet18-based baseline").
   Fix: "3D-convolution stems with residual or Swin-transformer trunks and temporal back ends".

7. **Minor. Wrong location for the IBM vocabulary.**
   Text: "IBM ViaVoice [[6]], had 290 studio subjects and about 10,500 words (Table 2.1)".
   Evidence: the vocabulary of about 10,500 words is in the Sec. 2.1 text. Table 2.1 gives only the subjects (290) and hours.
   Fix: "(Sec. 2.1; Table 2.1)".

8. **Minor. M06 deep-network priors leave out the target's own cited CNN.**
   Text: "Deep networks existed: a per-speaker CNN on mouth images [[5]], bottleneck features [[7]], an LSTM [[8]]."
   Evidence: Koller 2015 (target [16]) fine-tuned a 22-layer GoogLeNet on mouth images from broadcast video, across signers, and reported state-of-the-art viseme classification (Sec. 3, Table 2). It strengthens "standard", because the closest CNN prior was not per-speaker.
   Fix: add it to that sentence, and to the M06 audit as a read prior.

9. **Minor. "Test clips per class" is framed as an inconsistency that the text does not establish.**
   Text: "Test clips per class: at least 40 in the text (Sec. 2, Stage 5), 50 in Table 3."
   Evidence: "at least 40 times in each of the validation and test sets" and the fixed 50 in Table 3 conflict only if some words have fewer than 50 test occurrences, which the paper does not report.
   Fix: either drop the bullet or turn it into a question for the authors ("Do all 500 words have exactly 50 test clips, given the stated minimum of 40?").

Count: 9 findings (3 major, 6 minor).
