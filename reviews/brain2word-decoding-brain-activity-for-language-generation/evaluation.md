Evaluator: a language model separate from the writer

# Evaluation: brain2word-decoding-brain-activity-for-language-generation (arxiv-2009.04765)

Sources checked: the paper's text and PDF in the wiki (arXiv v3, 2020-11-11; the v1 abstract of 2020-09-10 and the Medical Imaging Meets NeurIPS 2020 workshop version give the same 5.22% / 13.59%), Fig. 2 rendered from the PDF, the work-dir notes, audits, slots, verdict and claims; PubMed abstracts of Pereira, Detre & Botvinick 2011 (PMID 21927602) and Shinkareva et al. 2011 (PMID 20974270); the ACL Anthology abstract of Gauthier & Levy 2019; the authors' ICASSP 2022 slides and poster (sigport); the wiki text of Afouras et al. 2018 (arxiv-1806.06053); Crossref for all 10 DOIs and arXiv for all 5 arXiv ids.

## Findings

1. **Major. M07 `ahead` and the Verdict's "first demonstration" are worded too broadly; an earlier fMRI text generator with a pretrained language model is missing.**
   Text at fault (Verdict): "none of the 9 earlier fMRI language decoders in the Appendix generates text with a pretrained language model." Also the M07 table cell "No language model (9 of 9 earlier)" and Appendix "no language model at decoding time 9; pretrained neural language model 0".
   Evidence: Pereira, Detre & Botvinick, "Generating text from functional brain images", Front. Hum. Neurosci. 5:72, 2011, doi:10.3389/fnhum.2011.00072. Participants "read names of concrete items" (the Mitchell 2008 data, which this review already includes as [4]). The authors trained an LDA topic model on Wikipedia, learned a mapping from its topics to the fMRI patterns, and generated "a collection of semantically pertinent words (e.g., 'door,' 'window' for 'Apartment')" from left-out images. That is text generated from fMRI of read words through a language model pretrained on text. It fits this review's own inclusion rule ("output is ... text"), yet it is not in the 9-study population. Separately, Gauthier & Levy 2019 [9], which is counted as "no language model at decoding time", starts "from a pre-trained BERT model" and decodes fMRI into BERT sentence representations to identify the sentence being read. So a pretrained neural language model was already used at decoding time, though as the target space, not as a generator.
   Fix: add Pereira 2011 to the population (it becomes 10 prior; count it under M06 regression and M07 "topic-model word generation"). Recount M07 as follows: no language model 8 of 10; pretrained neural LM as decoding target space 1 (Gauthier & Levy); generative language model producing words 1 (Pereira 2011); autoregressive neural LM producing running text 0. `Ahead` can stay only on the narrow claim. Reword the Verdict to: "Steering an autoregressive pretrained language model (GPT-2) with decoded words is ahead as a first demonstration for fMRI: the one earlier fMRI text generator, [Pereira 2011], outputs a bag of topic-model words, and [9] uses BERT only as the space that sentences are matched in." Change the table cell to "No generative language model (8 of 10 earlier)".

2. **Major. The cross-signal claim in M07 is false.**
   Text at fault: "no earlier decoder of any signal in the Appendix keyword run uses a pretrained neural language model at decoding time; the one other match is a [concurrent] lip-reading system [[16]]."
   Evidence: Afouras, Chung & Zisserman 2018, "Deep lip reading: a comparison of models and an online application" (arXiv 1806.06053, in the collection), Sec. 2.5 "External Language Model (LM)": "During inference we use a character-level language model, which is a recurrent network with 4 unidirectional layers of 1024 LSTM cells each ... combined with the model's outputs via shallow fusion". This is a prior decoder that uses a pretrained neural LM at decoding time. Afouras et al. 2018 (arXiv 1809.02108) does the same. The keyword run (GPT, GPT-2, BERT, "pretrained or transformer language model") cannot match "external language model" or "LSTM language model", so the absence claim goes beyond what those terms can find.
   Fix: limit the claim to fMRI, or say: "in lip reading, pretrained neural language models were already used in beam search (Afouras et al. 2018); in fMRI none was used to generate text". Bound the Appendix keyword statement to the terms used.

3. **Major. A possible test-subject leak in pretraining is missed, and it bears on "subjects never seen in training".**
   Text at fault: the Verdict's "fMRI scans of subjects never seen in training", and the M03 cell "Other subjects only; sentence-scan pretraining".
   Evidence: the paper pretrains on "two additional sets of fMRI scans, amounting to a total of 4, 530 scans" (Unsupervised pretraining). 4,530 = 8 × 384 + 6 × 243<!--calc-->, which is every sentence scan of every subject that has them (Dataset: 8 and 6 subjects). The paper never says that the left-out subject's sentence scans are removed from pretraining in each fold. For up to 8 of the 14 test subjects, the encoder may therefore have reconstructed that subject's own brain data before testing. The data is unlabelled, but it comes from the test subject.
   Fix: under "Where the claims outrun the evidence", add a bullet that names the 4,530 = all sentence scans arithmetic and states as an inference that the test subject's sentence scans are not shown to be excluded. Add a question: "Were the left-out subject's sentence scans removed from pretraining in each fold, and what is Top-1 for the 6 test subjects without sentence scans versus the 8 with them?" Reword "never seen in training" to "whose word scans were never seen in training".

4. **Major. The M03 count leaves out a second cross-participant prior that the authors' own group of labs published.**
   Text at fault: "8 of the 9 earlier fMRI decoders ... train and test within one subject" and "cross-participant ... 1".
   Evidence: Shinkareva, Malave, Mason, Mitchell & Just 2011, NeuroImage 54:2418-2425, doi:10.1016/j.neuroimage.2010.10.042. The abstract says: "we were able to identify the category of the word that the participant was viewing based on the patterns of neural activation generated during word-viewing by that participant or by all other participants." This is a decoder of read words trained only on other participants (2 categories over 10 words), before the target. With it, "Unlike existing work" fails twice, not once. It does not undo the narrow standing: neither prior does 180-way Top-1, so "no matched predecessor" holds.
   Fix: add Shinkareva 2011 to the population. Report per-subject training as 8 of 11 with Pereira 2011 added (or 8 of 10 without it) and cross-participant as 2. Name it next to [[2]] in M03 and the Verdict.

5. **Minor. The "today" half of the standing is not backed by the cited Appendix.**
   Text at fault: "with no later work above the preprint under the same condition (Appendix)". The same sentence is under M03 **State of the art**, and verdict.json `today` says the same.
   Evidence: the Appendix population stops at 2021-03. Its only [later] entries are the M07 generation papers. No search after 2021 for 180-word unseen-subject classification on the Pereira data is recorded. The audit note "among the screened later works" points to nothing. The 2.62% figure itself is right: ICASSP 2022 abstract, and slides and poster "Leave-one-out Top-1: 2.6% Top-5: 9.8%", 14 subjects. The ICASSP paper is the same group with the same data and split, and it reports half the preprint's Top-1. The standing today is therefore "unreplicated by its own authors" rather than "unbeaten".
   Fix: record a later-work search for this task in the Appendix, or drop "(Appendix)". Say in the Verdict that the only later value under the same leave-one-subject-out condition is the authors' own 2.62%, so the 5.22% has not been reproduced.

6. **Minor. The "clearly outperform" objection compares across conditions.**
   Text at fault: "'Clearly outperform classical models trained on the target subject' ... holds against the authors' per-paradigm ridge re-run (near 0.69, Fig. 2), not against the 0.77 of [[6]]."
   Evidence: the 0.77 of Pereira et al. is for images averaged over the three paradigms. Their per-paradigm values are 0.64 to 0.73 (notes p1). The target scores per scan per paradigm, and M06 of this same review calls that "a harder condition". Under per-paradigm scoring, the model's ~0.76 (Fig. 2, checked on the rendered figure) is above all three of Pereira's own per-paradigm means. The authors' sentence therefore holds against [[6]] under the matched condition, and the bullet contradicts the review's own M06 paragraph.
   Fix: drop the bullet, or rewrite it: "holds against per-paradigm ridge (0.64-0.73 in [[6]], ~0.69 in the authors' re-run); the gap to averaged-image decoding (0.77) is not tested."

7. **Minor. "Pretraining is the largest step in Table 1" is not true for Top-1.**
   Evidence: the Top-1 steps are +0.18, +0.56, +0.74 and +0.74<!--calc-->. Pretraining ties with mean regularization on Top-1 and is largest only on pairwise (+0.0173) and Top-5 (+1.86).
   Fix: "pretraining is the largest step for pairwise accuracy and Top-5 and ties for largest on Top-1 (Table 1)".

8. **Minor. An inference is stated as fact.**
   Text at fault: "a target-word count of 0.52 per 30 tokens follows from any anchor set holding that word."
   Evidence: no experiment with anchors from a mismatched scan exists, so this is the reviewer's expectation.
   Fix: "would plausibly follow from any anchor set holding that word; the paper has no mismatched-anchor control."

9. **Minor. Under the deciding-priors rule, the M07 verdict rests on a paper that was not read.**
   Evidence: Appendix "Read in full: [[2]], [[6]], [[11]]". [[9]] (Gauthier & Levy), [[7]] (Sun et al.) and [[8]] (Gauthier & Ivanova) are labelled "no language model" without being read, and [[9]] does use BERT (finding 1). The M07 `ahead` needs the deciding priors read.
   Fix: read [[9]] at least, plus Pereira 2011 once added, and list them as read.

10. **Minor. Body length is at the limit.**
    Evidence: from "## Verdict" to the Appendix the body is 6,957 characters; with the title block it is 7,152. Findings 1 to 4 add text.
    Fix: compensate by trimming. For example, shorten the M07 State-of-the-art sentence and merge the two ablation bullets.

Citations: all 10 DOIs and 5 arXiv ids match their titles, venues and years. Fenghour et al. (IEEE Access, 2020-11) is correctly [concurrent]. ICASSP 2022, pages 1476-1480, is correct. Numbers checked against the paper: 5.22/13.59, 1.91/2.97, 0.94/4.5, Table 1, 5.89/13.55, Table 2, 4,530, 540, 0.06% versus 0.6%, and the scan arithmetic (1/540 = 0.185 points). All are correct. Format: English only; no banned words before the Appendix; `short` has no slot codes.

Pointed questions from the caller:
- Is Just 2010 a precedent that undoes "first"? No, not for the stated task (180-way Top-1 on the Pereira data versus 60-noun rank accuracy). Together with Shinkareva 2011, it does undo "Unlike existing work".
- Did Pereira 2018 use a language model? No: it uses GloVe targets with pairwise and rank matching. Earlier fMRI work did: Pereira 2011 used an LDA topic model to generate words, and Gauthier & Levy 2019 used BERT as the target space.
- The M06 pretraining confound is valid. Finding 3 adds a possible test-subject leak through the same pretraining.

Count: 10 findings (4 major, 6 minor).
