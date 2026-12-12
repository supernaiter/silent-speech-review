# Triage: Adaptive Decision Fusion for Audio-Visual Speech Recognition

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | DOI record of the IEEE Trans. Multimedia paper: online 2008-07-17; its abstract describes neural-network integration and speaker-independent isolated-word tests; chapter Sec. 3.3 cites it for the network | Verdict sentences 1 and 3, M03 section, standing.basis, short, reference note, Question 4 |
| 2 | accepted | Yu et al. abstract gives 51% against the hybrid audio-only model and 43% for E2E-DFN against a more competitive baseline; Table 4 is on the LRS2 test set under additive noise | Verdict sentence 1, M03 state of the art, standing.basis, audit state_of_the_art metric, extra.json |
| 3 | accepted | Potamianos and Neti 2000 abstract: clean audio, phonetic classification; Shao and Barker map an SNR estimate; Heckmann et al. 2001 abstract: sigmoid fitted over all noise types and SNR values | Verdict sentence 2, M03 usual approach, slots note, Appendix, audit usual_approach and dated_population |
| 4 | accepted in part | ICMI 2007 paper exists (DOI record, abstract); its abstract reports audio-visual gains in noise but names no weight rule and no data set | Added to the population as unclassified same-group prior; Appendix |
| 5 | accepted in part | Keyword check of the 12 automatic priors with source text for unseen or untrained noise conditions found none; 11 have no source text, so no absence is established; the estimator is of a known kind and appears first in the authors' journal paper | One clause in M03 on why it stays standard; Appendix states the check |
| 6 | accepted | Marcheret, Libal, Potamianos, ICASSP 2007 (doi:10.1109/ICASSP.2007.367227) abstract: sigmoid and Gaussian-mixture weight estimation from acoustic observations and single-modality likelihoods | Added to the population (automatic or trained) and named in M03 |
| 7 | accepted | Writer lessons ban "pattern match" outside the tier label | Appendix counts sentence |
| 8 | accepted | Cell rendered the count twice | slots.json M03 field |
| 9 | accepted | Chapter Sec. 4.5 attributes the measure-error argument to Lewis and Powers 2004 | Claims-outrun bullet 4 |

Counts: 7 accepted, 2 accepted in part, 0 rejected.
