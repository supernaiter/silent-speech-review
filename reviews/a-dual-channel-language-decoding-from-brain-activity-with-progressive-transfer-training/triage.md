# Triage: A dual-channel language decoding from brain activity with progressive transfer training

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | PT-LDM, Neural Networks 144:90-100, published online 2021-08-12; abstract: "The PT-LDM consists of an image-encoder, a fMRI encoder and a language-decoder." Within the six-month window, so [concurrent]. | M03 section (credited); M03 audit candidate design and abstract quote; refs first_public 2021-08 |
| 2 | accepted in part | Matsuo et al. swap the image encoder for the brain map (Sec. 3). WLAS (arXiv:1611.05358) samples audio, lips or both per training example for one decoder (Sec. 3.3), and raises scheduled sampling from 0 to 0.25 (Sec. 3.2). Afouras and Hearing Lips removed as the wrong design class. Synonym search added: scheduled sampling or a teacher-forcing ratio gives 19 hits, 5 unique studies first public by 2021, all annealing the decoder's own outputs. On the merits the verdict moves from ahead to standard, not kept: the annealed blend is a scheduled form of Matsuo's hard swap and of WLAS's mixed-modality training, and its gain is about 0.04 WCS on one split. | Verdict; M03 section; slots M03; M03 audit (inclusion rule, cross_signal_scan, read_fulltext); Appendix |
| 3 | accepted | The Discussion bases the choice on the histograms ("Through the comparison of frequency histograms, we found that WCS was the best indicator"; Fig. 5). Figs. 7, 8 and 10 plot raw WCS. It is not shown which metric has the smallest spread. | Verdict sentence removed; claims bullet rewritten as the evaluator suggested |
| 4 | accepted | NSD/COCO BLEU-4 is a different task and condition. | slots M03 and M06 sota set to "–" |
| 5 | accepted in part | Basis reworded to "no numeric result on a shared measure". The PT-LDM BLEU, ROUGE and CIDEr means could not be confirmed from an available text, so they are not stated. | verdict.json standing basis; Verdict first sentence |
| 6 | accepted | Data availability: "We will release the data at the appropriate time." | Verdict; standing task |
| 7 | accepted | Sec. 3.4 defines Strategy II only as α held at 0. | Verdict ("holding the image weight at 0"); M03 ("zero-weight run") |
| 8 | accepted | Secs. 3.3-3.4: paired t test, p < .05. | Verdict; M03; M06 |
| 9 | accepted in part | BrainJanus Table 2 caption confirms COCO captions as the ground truth; the subject list was not found in its text, so it is not stated. | Verdict; M03 and M06 state-of-the-art lines |
| 10 | accepted in part | "seed" removed and prose reworded. The tier labels "slot-filled" and "pattern match" stay, in parentheses, because the Appendix must state the tier. | Appendix |
| 11 | accepted | The paper's reference point is the training-text histogram (Fig. 5); no chance level is given. | Verdict first sentence |
