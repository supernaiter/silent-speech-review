# M12 Evaluation

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## acoustic-sensing-test-split

- Table: [`acoustic-sensing-test-split.csv`](acoustic-sensing-test-split.csv) (6960 slot-filled, 22 pattern match, usual design in 7, 3 read in full)
- Inclusion rule: Same population as active-acoustic-speech-sensing; the design compared is how the reported test set is separated from training: user-held-out (leave-one-user-out or cross-user), session- or day-held-out, or a random sample split. Boundary: a paper counts under every protocol its text names; reviews count as pattern matches only.
- Used in: [End-to-End Silent Speech Recognition with Acoustic Sensing](../../reviews/end-to-end-silent-speech-recognition-with-acoustic-sensing/), [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../../reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/), [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../../reviews/sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/)

| Paper | Year | Evidence |
| --- | --- | --- |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  | Sec. 4.3 |
| M2SILENT: Enabling Multi-user Silent Speech Interactions via Multi-directional Speakers in Shared Spaces |  | Sec. 5 |
| Multimodal Speech Recognition with Ultrasonic Sensors |  | Sec. 5.1 |

## appearance-vs-shape-feature-comparison-protocol

- Table: [`appearance-vs-shape-feature-comparison-protocol.csv`](appearance-vs-shape-feature-comparison-protocol.csv) (7345 slot-filled, 975 pattern match, usual design in 4, 4 read in full)
- Inclusion rule: The same population and prior set, each classified decoder labelled by whether it compares appearance (pixel-based) features with shape or contour features on the same speakers and recordings. Boundary: comparisons only cited in related work do not count; a comparison of two appearance front ends (for example DCT against an appearance model) does not count; a comparison across different speakers or corpora does not count.
- Used in: [DCT-based video features for audio-visual speech recognition](../../reviews/dct-based-video-features-for-audio-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Diffusion Network Approach to Visual Speech Recognition | 1999 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| A multiple deformable template approach for visual speech recognition |  |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Lip-reading based on a fully automatic statistical model |  |  |
| See me, hear me: integrating automatic speech recognition and lip-reading |  |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| Towards robust lipreading |  |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| isca-matthews98_avsp |  |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Automatic speechreading of impaired speech | 2001 |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Lip-reading of Japanese Vowels Using Neural Networks |  |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| Using Aerial and Geometric Features in Automatic Lip-reading |  |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| Lip Location Normalized Training for Visual Speech Recognition | 2000 |  |
| Adaptive determination of audio and visual weights for automatic speech recognition |  |  |
| An image transform approach for HMM based automatic lipreading |  |  |
| On the integration of auditory and visual parameters in an HMM-based ASR |  |  |
| Adaptive fusion of acoustic and visual sources for automatic speech recognition |  |  |
| Optimal weighting of posteriors for audio-visual speech recognition |  |  |
| Speechreading using shape and intensity information |  |  |
| isca-baldwin99_avsp |  |  |
| isca-niyogi99_avsp |  |  |

## arabic-ssdc-inner-speech-eeg-evaluation

- Table: [`arabic-ssdc-inner-speech-eeg-evaluation.csv`](arabic-ssdc-inner-speech-eeg-evaluation.csv) (6960 slot-filled, 4 pattern match, usual design in 2, 5 read in full)
- Inclusion rule: Decoders evaluated on the ABC 2025 Silent Speech Decoding Challenge recordings (native Arabic silent speech dataset; six commands, ten participants). Design compared: the test split (random trial split, held-out session, held-out participant), whether selection data are separate from test data, and whether chance or a significance test is reported. Boundary: the challenge overview, reviews, and other Arabic EEG datasets (ArEEG) are excluded; versions count once. prior = first public before 2024-12; [concurrent] 2024-12 to 2025-12 (target first public 2025-06, version of record); [later] after 2025-12
- Used in: [Inner Speech Recognition Using EEG Signals with Reservoir Computing](../../reviews/inner-speech-recognition-using-eeg-signals-with-reservoir-computing/)

## articulated-speech-noninvasive-muscle-artifact-control

- Table: [`articulated-speech-noninvasive-muscle-artifact-control.csv`](articulated-speech-noninvasive-muscle-artifact-control.csv) (6960 slot-filled, 407 pattern match, usual design in 11, 4 read in full)
- Inclusion rule: Decoders of speech content or speech activity from scalp EEG or MEG recorded while the participant articulates (overt, read-aloud or mouthed speech), where the articulated condition is decoded, first public before 2024-01; design compared: the control for muscle contamination (none stated; artifact removal only; decoding window before articulation; an EMG-only decoder; decoding from the muscle reference alone as a contamination test). Boundary: imagined-only, attempted-without-articulation and perception-only decoders, intracranial recordings, reviews, datasets without a decoder and analyses without a decoder are excluded; versions of one study count once.
- Used in: [Neural Decoding of Spontaneous Overt and Intended Speech](../../reviews/neural-decoding-of-spontaneous-overt-and-intended-speech/), [Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data](../../reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Continuous Speech Recognition using EEG and Video | 2019-12 |  |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection | 2020-10 |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition | 2020-11 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021-07 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021-07 |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech | 2021-12 |  |
| Towards Neural Decoding of Imagined Speech based on Spoken Speech | 2022-12 |  |
| NeuroTalk: Towards Voice Reconstruction from EEG during Imagined Speech | 2023-01 |  |
| Towards Voice Reconstruction from EEG during Imagined Speech | 2023-01 |  |
| Towards Ultrasound Tongue Image prediction from EEG during speech production | 2023-06 |  |
| Neural representations of the content and production of human vocalization | 2023 |  |
| Neural representations of the content and production of human vocalization | 2022 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| doi-10.1109-tbme.2021.3132861 | 2022 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| Temporal dynamics of the speech readiness potential, and its use in a neural decoder of speech-related movements | 2015 |  |
| Towards Ultrasound Tongue Image prediction from EEG during speech production | 2023 |  |
| Towards Ultrasound Tongue Image Prediction from EEG during Speech Production | 2023 |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation | 2019 |  |
| Neural Speech Decoding for Amyotrophic Lateral Sclerosis | 2020 |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography | 2023 |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography | 2023 |  |
| Neural representations of the content and production of human vocalization | 2023 |  |
| Semantic categorization of naming responses based on pre-articulatory EEG | 2023 |  |
| Determining the Optimal Number of MEG Trials: A Machine Learning and | 2019 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals | 2020 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| The Time Course of Language Production as Revealed by Pattern Classification | 2020 |  |

## articulator-sensor-recognizer-test-protocol

- Table: [`articulator-sensor-recognizer-test-protocol.csv`](articulator-sensor-recognizer-test-protocol.csv) (6960 slot-filled, 92 pattern match, usual design in 5, 8 read in full)
- Inclusion rule: Recognizers that output phones, vowels, words or phrases as text from sensors that track or touch the articulators: EMA coils, magnets read by magnetometers (PMA), palatal contact (EPG), palatal optical distance (optopalatography or glossometry) or contact plus optical distance (EOS); acoustic input at test, acoustic-to-articulatory inversion, synthesis, talking heads, displays, corpora, tools and reviews excluded; versions merged by title. Prior = first public before 2016-03 (target first public 2016-09, Interspeech 2016, 8-12 September); [concurrent] 2016-03 to 2017-03; [later] after 2017-03. Population for this topic: the word, phrase or command recognizers in the setting (phone- and vowel-level recognizers excluded). Classified by test protocol: number of speakers tested; test folds rotated (cross-validation or jack-knife) or one fixed split; any test after the sensors were removed and re-attached (cross-session); chance level stated.
- Used in: [Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph](../../reviews/preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul/), [Silent-Speech Command Word Recognition using Electro-Optical Stomatography](../../reviews/silent-speech-command-word-recognition-using-electro-optical-stomatography/), [Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces](../../reviews/whole-word-recognition-from-articulatory-movements-for-silent-speech-interfaces/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Speaker-Independent Silent Speech Recognition from Flesh-Point Articulatory Movements Using an LSTM Neural Network | 2017 |  |
| doi-10.1145-3491102.3502015 |  |  |
| Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition |  |  |
| Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph |  |  |
| Advances in combined electro-optical palatography |  |  |
| Data Augmentation for End-to-End Silent Speech Recognition for Laryngectomees |  |  |
| An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces | 2000 |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interface | 2025 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces |  |  |
| Automatic Speech Recognition Experiments with Articulatory Data | 2006 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces | 2012 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces |  |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition | 2014 |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition |  |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training | 2015 |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training |  |  |
| Continuous Speech Recognition Using Articulatory Data | 2000 |  |
| Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing | 2016 |  |

## articulatory-inversion-evaluation

- Table: [`articulatory-inversion-evaluation.csv`](articulatory-inversion-evaluation.csv) (6960 slot-filled, 83 pattern match, usual design in 75, 9 read in full)
- Inclusion rule: Studies whose system estimates articulatory parameters, trajectories or vocal-tract shapes from the acoustic speech signal (with or without video), by supervised regression, codebook or analysis-by-synthesis search, or training on synthesizer-generated pairs. Excluded: forward articulatory-to-acoustic synthesis only, non-acoustic inputs (EMA, ultrasound, MRI, video, EMG, EEG), speech-to-EMG, phoneme- or text-driven articulation, inversion used only as a front end for recognition, verification, conversion or analysis, corpora without an inversion system, reviews and neuroscience studies; versions merged by title.
- Used in: [Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis](../../reviews/evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/)

| Paper | Year | Evidence |
| --- | --- | --- |
| DNN-based Acoustic-to-Articulatory Inversion using Ultrasound Tongue Imaging | 2019 |  |
| Articulatory-WaveNet: Autoregressive Model For Acoustic-to-Articulatory Inversion |  |  |
| Acoustic-to-articulatory Speech Inversion with Multi-task Learning |  |  |
| Speaker-Independent Acoustic-to-Articulatory Speech Inversion |  |  |
| Towards Streaming Speech-to-Avatar Synthesis |  |  |
| An Audio-textual Diffusion Model For Converting Speech Signals Into Ultrasound Tongue Imaging Data |  |  |
| Coding Speech through Vocal Tract Kinematics | 2024 |  |
| Speaker-Independent Acoustic-to-Articulatory Inversion through Multi-Channel Attention Discriminator |  |  |
| Tracking Articulatory Dynamics in Speech with a Fixed-Weight BiLSTM-CNN Architecture |  |  |
| Reconstruction of the Complete Vocal Tract Contour Through Acoustic to Articulatory Inversion Using Real-Time MRI Data |  |  |
| AURORA Model of Formant-to-Tongue Inversion for Didactic and Clinical Applications | 2026 |  |
| ArtBoost: Synthetic Articulatory Data Augmentation for Acoustic-to-Articulatory Inversion |  |  |
| Modelling the uncertainty in recovering articulation from acoustics | 2003 |  |
| Precisely Controllable Neural Speech Synthesis | 2025 |  |
| Unsupervised Acoustic-to-Articulatory Inversion Neural Network Learning Based on Deterministic Policy Gradient | 2021 |  |
| Speaker-Adaptive Acoustic-Articulatory Inversion using Cascaded Gaussian Mixture Regression | 2015 |  |
| Acoustic-Articulatory Mapping for Speaker Adaptation: The Joint Gaussian Mixture Regression (J-GMR) | 2017 |  |
| Articulatory Copy Synthesis Based on the Speech Synthesizer VocalTractLab and Convolutional Recurrent Neural Networks | 2024 |  |
| A generalized smoothness criterion for acoustic-to-articulatory inversion | 2010 |  |
| Acoustic-to-Articulatory Inversion based on Local Regression | 2010 |  |
| isca-badino17_interspeech |  |  |
| Unsupervised vocal-tract length estimation through model-based acoustic-to-articulatory inversion | 2013 |  |
| Recovering vocal tract shapes from MFCC parameters | 1998 |  |
| Introducing visual cues in acoustic-to-articulatory inversion | 2005 |  |
| isca-gao19e_interspeech |  |  |
| Estimation of articulatory gesture patterns from speech acoustics | 2009 |  |
| Analysis of inter-articulator correlation in acoustic-to-articulatory inversion using generalized smoothness criterion | 2011 |  |
| Information theoretic acoustic feature selection for acoustic-to-articulatory inversion | 2013 |  |
| Acoustic-to-articulatory inverse mapping using an HMM-based speech production model | 2002 |  |
| Teaching a vocal tract simulation to imitate stop consonants | 2005 |  |
| Learning to imitate adult speech with the KLAIR virtual infant | 2013 |  |
| Cross-speaker Acoustic-to-Articulatory Inversion using Phone-based Trajectory HMM for Pronunciation Training | 2012 |  |
| Speaker Adaptation of an Acoustic-Articulatory Inversion Model using Cascaded Gaussian Mixture Regressions | 2013 |  |
| isca-illa18_interspeech |  |  |
| isca-illa19_interspeech |  |  |
| Palate-referenced articulatory features for acoustic-to-articulator inversion | 2014 |  |
| Estimation of vocal-tract shape from speech spectrum and speech resynthesis based on a generative model | 2014 |  |
| Reconstructing Tongue Movements from Audio and Video | 2006 |  |
| Modeling sensory-to-motor mappings using neural nets and a 3D articulatory speech synthesizer | 2006 |  |
| LPC-based inversion of the DRM articulatory model | 1999 |  |
| Self-Supervised Solution to the Control Problem of Articulatory Synthesis | 2023 |  |
| Design of hypercube codebooks for the acoustic-to-articulatory inversion respecting the non-linearities of the articulatory-to-acoustic mapping | 1999 |  |
| Towards Acoustic-to-Articulatory Inversion for Pronunciation Training | 2023 |  |
| Vocal Tract Area Function Inversion by Linear Regression of Cepstrum | 2005 |  |
| Can we retrieve vocal tract dynamics that produced speech? Toward a speaker articulatory strategy model | 2005 |  |
| Formant Trajectories for Acoustic-to-Articulatory Inversion | 2009 |  |
| Independent and Automatic Evaluation of Speaker-Independent Acoustic-to-Articulatory Reconstruction | 2020 |  |
| Using phonetic constraints in acoustic-to-articulatory inversion | 2005 |  |
| A robust variational method for the acoustic-to-articulatory problem | 2009 |  |
| Training an articulatory synthesizer with continuous acoustic data | 2013 |  |
| A Comparison of Acoustic Features for Articulatory Inversion | 2007 |  |
| Articulatory inversion of American English /r/ by conditional density modes | 2010 |  |
| Estimation studies of vocal tract shape trajectory using a variable length and lossy Kelly-Lochbaum model | 2010 |  |
| Method for Speech Inversion with Large Scale Statistical Evaluation | 2011 |  |
| A trajectory mixture density network for the acoustic-articulatory inversion mapping | 2006 |  |
| A Multitask Learning Perspective on Acoustic-Articulatory Inversion | 2007 |  |
| Preliminary inversion mapping results with a new EMA corpus | 2009 |  |
| On the Evaluation of Inversion Mapping Performance in the Acoustic Domain | 2013 |  |
| Estimating velum height from acoustics during continuous speech | 1999 |  |
| Recovering gestures from speech signals: a preliminary study for nasal vowels | 1998 |  |
| isca-seneviratne18_interspeech |  |  |
| Multi-corpus Acoustic-to-articulatory Speech Inversion |  |  |
| Inference of Critical Articulator Position for Fricative Consonants | 2012 |  |
| isca-shahrebabaki19_interspeech |  |  |
| Articulatory analysis using a codebook for articulatory based low bit-rate speech coding | 1998 |  |
| On improving the decision algorithm for articulatory codebook search | 1999 |  |
| Vocal tract length normalization for speaker independent acoustic-to-articulatory speech inversion |  |  |
| Analysis of acoustic-to-articulatory speech inversion across different accents and languages | 2017 |  |
| Speech Inversion and Re-Synthesis | 2005 |  |
| Sparse smoothing of articulatory features from Gaussian mixture model based acoustic-to-articulatory inversion: benefit to speech recognition | 2014 |  |
| isca-sun22b_interspeech |  |  |
| Unsupervised Inference of Physiologically Meaningful Articulatory Trajectories with VocalTractLab | 2022 |  |
| Determination of articulatory positions from speech acoustics by applying dynamic articulatory constraints | 1998 |  |
| Acoustic-to-Articulatory Inversion Mapping based on Latent Trajectory Gaussian Mixture Model |  |  |
| Acoustic-to-articulatory inversion mapping with Gaussian mixture model | 2004 |  |
| A Support Vector Approach to the Acoustic-to-Articulatory Mapping | 2005 |  |
| Enhancing Acoustic-to-EPG Mapping with Lip Position Information | 2007 |  |
| Predicting Tongue Positions from Acoustics and Facial Features | 2011 |  |
| Statistical Acoustic-to-Articulatory Mapping Unified with Speaker Normalization Based on Voice Conversion | 2015 |  |
| Prediction of the articulatory movements of unseen phonemes of a speaker using the speech structure of another speaker |  |  |
| Acoustic-to-articulatory mapping based on mixture of probabilistic canonical correlation analysis | 2017 |  |
| isca-udupa21_interspeech |  |  |
| Deep Architectures for Articulatory Inversion | 2012 |  |
| Generalized Variable Parameter HMMs Based Acoustic-to-articulatory Inversion | 2015 |  |
| Deep Neural Network Based Acoustic-to-articulatory Inversion Using Phone Sequence Information |  |  |
| Combining language corpora in a Japanese electromagnetic articulography database for acoustic-to-articulatory inversion |  |  |
| Acoustic-to-articulatory inversion using speech recognition and trajectory formation based on phoneme hidden Markov models | 2009 |  |
| Acoustic-to-articulatory inversion in speech based on statistical models | 2010 |  |
| Toward a multi-speaker visual articulatory feedback system | 2011 |  |
| Articulatory Movement Prediction Using Deep Bidirectional Long Short-Term Memory Based Recurrent Neural Networks and Word/Phone Embeddings | 2015 |  |
| Toward a speaker-independent visual articulatory feedback system | 2011 |  |
| Adaptation of a Gaussian Mixture Regressor to a New Input Distribution: Extending the C-GMR Framework | 2017 |  |

## avsr-human-listener-benchmark-in-noise

- Table: [`avsr-human-listener-benchmark-in-noise.csv`](avsr-human-listener-benchmark-in-noise.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Include speech recognizers that take lip or face video (alone or with audio) and whose own experiment measures human listeners or viewers on the same test material and scores both with the same measure. Boundary: human figures quoted from other papers, perception studies with no recognizer, and machine and human results on different stimuli are excluded; studies whose "human" is a noise type are excluded; versions count once; the target is excluded. Video-only lip-reading comparisons are also tabulated in the topic table M12/human-lipreader-baseline, which treats this target as a boundary case.
- Used in: [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../../reviews/large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Human Audio-Visual Consonant Recognition Analyzed with Three Bimodal Integration Models | 2009 |  |

## avsr-noise-and-run-variability-protocol

- Table: [`avsr-noise-and-run-variability-protocol.csv`](avsr-noise-and-run-variability-protocol.csv) (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)
- Inclusion rule: The same 349-study AVSR population as M06/avsr-audio-stream-input-representation, classified by evaluation protocol its full text names: additive-noise test at stated SNRs, babble noise in particular, and run-to-run variability (seeds, repeated runs, standard deviation, confidence intervals). Boundary: a study counts under every protocol its text names (upper bound, related-work mentions included); versions count once by key.
- Used in: [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../../reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/), [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../../reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/), [Audio-Visual Efficient Conformer for Robust Speech Recognition](../../reviews/audio-visual-efficient-conformer-for-robust-speech-recognition/), [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../../reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/), [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../../reviews/audio-visual-speech-recognition-is-worth-32x32x8-voxels/), [Audio-visual speech recognition using deep learning](../../reviews/audio-visual-speech-recognition-using-deep-learning/), [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../../reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/), [Cocktail-Party Audio-Visual Speech Recognition](../../reviews/cocktail-party-audio-visual-speech-recognition/), [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../../reviews/cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/), [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../../reviews/deep-multimodal-learning-for-audio-visual-speech-recognition/), [Discriminative Multi-modality Speech Recognition](../../reviews/discriminative-multi-modality-speech-recognition/), [DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs](../../reviews/doublehelix-structured-cross-modal-fusion-for-audio-visual-speech-recognition-with-llms/), [End-to-End Audio-Visual Speech Recognition with Conformers](../../reviews/end-to-end-audio-visual-speech-recognition-with-conformers/), [End-to-End Audiovisual Speech Recognition](../../reviews/end-to-end-audiovisual-speech-recognition/), [How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition](../../reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition/), [Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion](../../reviews/improving-noise-robust-audio-visual-speech-recognition-via-router-gated-cross-modal-feature-fusion/), [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../../reviews/integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/), [Large Language Models are Strong Audio-Visual Speech Recognition Learners](../../reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners/), [Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning](../../reviews/leveraging-modality-specific-representations-for-audio-visual-speech-recognition-via-reinforcement-l/), [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../../reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/), [MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition](../../reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition/), [MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens](../../reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens/), [Modality Attention for End-to-End Audio-visual Speech Recognition](../../reviews/modality-attention-for-end-to-end-audio-visual-speech-recognition/), [Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition](../../reviews/optimal-transport-based-semantic-alignment-for-llm-based-audio-visual-speech-recognition/), [Recurrent Neural Network Transducer for Audio-Visual Speech Recognition](../../reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition/), [Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement](../../reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid/), [Robust Self-Supervised Audio-Visual Speech Recognition](../../reviews/robust-self-supervised-audio-visual-speech-recognition/), [Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video](../../reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video/), [Uncovering the Visual Contribution in Audio-Visual Speech Recognition](../../reviews/uncovering-the-visual-contribution-in-audio-visual-speech-recognition/), [VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning](../../reviews/vatlm-visual-audio-text-pre-training-with-unified-masked-prediction-for-speech-representation-learni/), [VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition](../../reviews/vib-avsr-variational-information-bottleneck-for-noise-robust-llm-based-audio-visual-speech-recogniti/), [Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition](../../reviews/visual-context-driven-audio-feature-enhancement-for-robust-end-to-end-audio-visual-speech-recognition/), [Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring](../../reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling/), [Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation](../../reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr/)

## bangla-lip-reading-evaluation-protocol

- Table: [`bangla-lip-reading-evaluation-protocol.csv`](bangla-lip-reading-evaluation-protocol.csv) (6960 slot-filled, 5 pattern match, usual design in 8, 3 read in full)
- Inclusion rule: The same six prior Bangla visual speech decoders, classified by whether they report a character-level error value measured on speakers absent from training. Boundary: a metric named without a value does not count; the error-unit design (two units for a composed script) is checked against the closest non-Bangla prior, a Korean sentence-level lip reader, named separately.
- Used in: [The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results](../../reviews/the-first-character-level-visual-speech-recognition-for-bangla-task-protocol-and-results/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures | 2025 |  |
| LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures | 2024 |  |
| BenAV: A Bengali audio-visual corpus for visual speech recognition | 2021 |  |
| Lip reading Bengali words | 2022 |  |
| Deep learning and ensemble machine learning for Bengali vowel recognition from consonant pronunciation using face and lip images | 2023 |  |
| Bengali word detection from lip movements using Mask RCNN and generalized linear model | 2024 |  |
| Lip landmark aided Bengali visual speech recognition leveraging Xception and Multi-GRU architecture | 2025 |  |
| Transformer-Driven Multimodal Visual Speech Recognition of Bengali Numerals | 2025 |  |
| Silent voice: harnessing deep learning for lip-reading in Bangla | 2024 |  |

## bci2020-imagined-speech-benchmark

- Table: [`bci2020-imagined-speech-benchmark.csv`](bci2020-imagined-speech-benchmark.csv) (6960 slot-filled, 16 pattern match, usual design in 10, 2 read in full)
- Inclusion rule: Studies that report classification results on the 2020 International BCI Competition Track 3 imagined-speech data (15 subjects, five words or phrases, 64-channel EEG), including the organisers' review, classified by the test data scored: the competition's released test trials, the public validation subset used as test, cross-validation, or held-out subjects. Boundary: papers that only cite the dataset, and multi-dataset benchmarks where Track 3 results are not reported separately, are pattern matches only; versions count once.
- Used in: [Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer](../../reviews/decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer/), [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../../reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/), [Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features](../../reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach/), [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../../reviews/eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/), [EEG-PRIME: Prototype-Aligned Representation Learning with Multi-Level Conditioning for EEG Decoding](../../reviews/eeg-prime-prototype-aligned-representation-learning-with-multi-level-conditioning-for-eeg-decoding/), [Ensemble-based feature engineering mechanism to decode imagined speech from brain signals](../../reviews/ensemble-based-feature-engineering-mechanism-to-decode-imagined-speech-from-brain-signals/), [LEAF: Language-EEG Aligned Foundation Model for Brain-Computer Interfaces](../../reviews/leaf-language-eeg-aligned-foundation-model-for-brain-computer-interfaces/), [NeuroTTT: Bridging Pretrain–Downstream Task Misalignment in EEG Foundation Models via Test-Time Training](../../reviews/neurottt-bridging-pretraining-downstream-task-misalignment-in-eeg-foundation-models-via-test-tim/), [Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication](../../reviews/rapid-calibration-for-cross-subject-imagined-speech-decoding-toward-restoring-communication/), [Speech Imagery Classification using Length-Wise Training based on Deep Learning](../../reviews/speech-imagery-classification-using-length-wise-training-based-on-deep-learning/), [Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding](../../reviews/subject-invariant-dynamic-graph-modeling-for-cross-subject-eeg-imagined-speech-decoding/)

## body-conducted-sensor-noise-test-protocol

- Table: [`body-conducted-sensor-noise-test-protocol.csv`](body-conducted-sensor-noise-test-protocol.csv) (6960 slot-filled, 123 pattern match, usual design in 44, 3 read in full)
- Inclusion rule: Same population as M05 body-conducted-sensor-with-air-microphone; design compared is whether quantitative noise tests expose the conducted sensor to the noise (noise physically present while recording, or noise recorded through both channels) or add noise digitally to the air channel only. Boundary: a paper naming both protocols is counted under each; qualitative field recordings do not count as a quantitative test.
- Used in: [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../../reviews/a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/), [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../../reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone/), [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../../reviews/nasovoce/), [Non-Audible Murmur (NAM) Recognition](../../reviews/non-audible-murmur-nam-recognition/), [Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin](../../reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin/)

## brain-concept-decoding-chance-test

- Table: [`brain-concept-decoding-chance-test.csv`](brain-concept-decoding-chance-test.csv) (6960 slot-filled, 93 pattern match, usual design in 7, 5 read in full)
- Inclusion rule: EEG or MEG classifiers of the identity or semantic category of words or object concepts, elicited during reading, listening, viewing or concept imagery; imagined or overt speech-item classifiers, multi-word text generators, phonetic categorization, perception studies without a classifier, reviews and datasets excluded. Labelled by whether decoding accuracy is tested against chance with a statistical test (binomial, permutation, t-test or rank test).
- Used in: [Hierarchic-EEG2Text: Assessing EEG-To-Text Decoding across Hierarchical Abstraction Levels](../../reviews/hierarchic-eeg2text-assessing-eeg-to-text-decoding-across-hierarchical-abstraction-levels/)

| Paper | Year | Evidence |
| --- | --- | --- |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Using data from cue presentations results in grossly overestimating semantic BCI performance | 2024 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Decoding the Mind: Neural Differences and Semantic Representation in Perception and Imagination Across Modalities | 2024 |  |
| Semantic categorization of naming responses based on pre-articulatory EEG | 2023 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Brain wave recognition of words | 1997 |  |
| ICA-Based Imagined Conceptual Words Classification on EEG Signals | 2017 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| A multivariate comparison of electroencephalogram and functional magnetic resonance imaging to electrocorticogram using visual object representations in humans | 2022 |  |
| Kaneshiro et al., A representational similarity analysis of the dynamics of object processing using single-trial EEG classification | 2015 |  |
| Zhu et al., EEG-ImageNet | 2024 |  |
| Carlson et al., Representational dynamics of object vision (MEG) | 2013 |  |
| Cichy et al., Resolving human object recognition in space and time (MEG) | 2014 |  |
| Spampinato et al., Deep learning human mind for automated visual classification | 2017 |  |
| Tirupattur et al., ThoughtViz | 2018 |  |
| Singh et al., EEG2IMAGE | 2023 |  |
| Song et al., Decoding natural images from EEG for object recognition (NICE) | 2023 |  |
| Singh et al., Learning robust deep visual representations from EEG brain recordings | 2024 |  |

## brain-text-generation-test-controls

- Table: [`brain-text-generation-test-controls.csv`](brain-text-generation-test-controls.csv) (6960 slot-filled, 688 pattern match, usual design in 23, 7 read in full)
- Inclusion rule: Brain-signal studies (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical) whose ledger text names language or text decoding. Included: a decoder whose output is multi-word language (closed-set sentence, phrase or passage identity, or a phone, character, word or token sequence), whether the language was read, heard, produced, attempted or imagined. Excluded: isolated-unit decoders (phonemes, vowels, characters, single words or commands), acoustic reconstruction, selection-based spelling (P300, SSVEP, cursor), attention or perception studies without a language decoder, reviews, datasets, non-brain signals. Versions and further reports of one study merged. Design compared: how test outputs are produced and controlled (free-running versus teacher-forced generation, noise-input or shuffled-input control, chance level, sentence-disjoint test, repetition across seeds). prior = first public before 2021-06; [concurrent] 2021-06 to 2022-06 (target first public 2021-12, arXiv); [later] after 2022-06.
- Used in: [Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding](../../reviews/bridging-brain-signals-and-language-a-deep-learning-approach-to-eeg-to-text-decoding/), [DELTA: Language Diffusion-based EEG-to-Text Architecture](../../reviews/delta-language-diffusion-based-eeg-to-text-architecture/), [Diffusion Latent Representations for Neural Decoding](../../reviews/diffusion-latent-representations-for-neural-decoding/), [EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG](../../reviews/eeg2text-cn-an-exploratory-study-of-open-vocabulary-chinese-text-eeg-alignment-via-large-language-mo/), [EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer](../../reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer/), [Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding](../../reviews/escaping-the-bleu-trap-a-signal-grounded-framework-with-decoupled-semantic-guidance-for-eeg-to-text-decoding/), [On Creating A Brain-To-Text Decoder](../../reviews/on-creating-a-brain-to-text-decoder/), [Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification](../../reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Improving EEG based Continuous Speech Recognition | 2019 |  |
| On Neural Phone Recognition of Mixed-Source ECoG Signals | 2019 |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| Improving EEG based continuous speech recognition using GAN | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems | 2020 |  |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| A dual-channel language decoding from brain activity with progressive transfer training | 2021 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| doi-10.1038-s41593-020-0608-8 |  |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Real-time classification of auditory sentences using evoked cortical activity in humans | 2018 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation |  |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Improving EEG based Continuous Speech Recognition | 2019 |  |
| On Neural Phone Recognition of Mixed-Source ECoG Signals | 2019 |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| Improving EEG based continuous speech recognition using GAN | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems | 2020 |  |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| A dual-channel language decoding from brain activity with progressive transfer training | 2021 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| doi-10.1038-s41593-020-0608-8 |  |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Real-time classification of auditory sentences using evoked cortical activity in humans | 2018 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation |  |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Improving EEG based Continuous Speech Recognition | 2019 |  |
| On Neural Phone Recognition of Mixed-Source ECoG Signals | 2019 |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| Improving EEG based continuous speech recognition using GAN | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems | 2020 |  |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| A dual-channel language decoding from brain activity with progressive transfer training | 2021 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| doi-10.1038-s41593-020-0608-8 |  |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Real-time classification of auditory sentences using evoked cortical activity in humans | 2018 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation |  |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |

## brain-to-text-benchmark-seed-spread

- Table: [`brain-to-text-benchmark-seed-spread.csv`](brain-to-text-benchmark-seed-spread.csv) (6960 slot-filled, 19 pattern match, usual design in 8, 5 read in full)
- Inclusion rule: Text decoders (sentence output) from intracortical attempted-speech recordings of the Brain-to-Text benchmark participants: the '24 T12 data (Willett 2023) and the '25 T15 data (Card 2024), any decoder design, online or offline. Excluded: voice synthesis and cursor control from the same recordings, reviews, and studies matched only by full text that do not use the benchmark recordings. Versions of one study count once. Timing by first-public month against the target (2026-11): prior before 2026-05, [concurrent] 2026-05 to 2027-05. Design compared: whether the reported WER of the main system and its ablations carries a spread over training seeds (mean with SD, SEM or confidence interval over several seeds) or a single value per condition. Boundary: seeds used only to build an ensemble do not count as a reported spread; a study counts if its full text names a spread over seeds (upper bound).
- Used in: [MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding](../../reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding |  |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis |  |  |
| iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding | 2026 |  |
| iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text |  |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring | 2026 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| Diffusion Latent Representations for Neural Decoding | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces | 2023 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces | 2023 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| On Creating A Brain-To-Text Decoder | 2025 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting decoders |  |  |
| Teaching Wav2Vec2 the language of the brain | 2025 |  |

## clinical-fmri-semantics-during-naming-failure

- Table: [`clinical-fmri-semantics-during-naming-failure.csv`](clinical-fmri-semantics-during-naming-failure.csv) (6960 slot-filled, 5 pattern match, usual design in 1, 3 read in full)
- Inclusion rule: Human fMRI studies of post-stroke aphasia that decode the identity or content of concepts. Include comprehension, imagination, feature generation and naming. Count duplicate versions once. Compare a score attached to an observed naming failure against pooled content or task scores. Exclude diagnosis, symptom severity prediction, generic language activity maps, acoustic ASR, reviews and healthy-only studies.
- Used in: [Concept representations are decodable from fMRI during failed naming after stroke](../../reviews/concept-representations-are-decodable-from-fmri-during-failed-naming-after-stroke/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding concept representations in aphasia after stroke | 2026 |  |

## cmlr-lipreading-comparison-coverage

- Table: [`cmlr-lipreading-comparison-coverage.csv`](cmlr-lipreading-comparison-coverage.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Lip-reading decoders that report a character error rate on the CMLR test set (seen-speaker official split or an unseen-speaker split), including those the target cites (five with no source text, unclassified). Each study with text is labelled by: run-to-run spread reported for its CMLR result; an unseen-speaker CMLR test; and, for studies first public after Ma et al. (2022-02), whether its CMLR comparison lists Ma et al.'s result. Excluded: papers that mention CMLR without a CMLR lip-reading result, other languages, surveys, toolkits and the CMLR acronym used for other methods. Dated against 2026-03.
- Used in: [Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment](../../reviews/cascade-free-mandarin-visual-speech-recognition-via-semantic-guided-cross-representation-alignment/), [CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading](../../reviews/cmtd-cascaded-multi-token-disambiguation-model-for-lip-reading/), [Learning Speaker-Invariant Visual Features for Lipreading](../../reviews/learning-speaker-invariant-visual-features-for-lipreading/), [LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition](../../reviews/linprovsr-linguistics-knowledge-guided-progressive-disambiguation-network-for-visual-speech-recognition/), [LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers](../../reviews/lipformer-learning-to-lipread-unseen-speakers-based-on-visual-landmark-transformers/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition | 2026 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers |  |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition |  |  |
| Learning Speaker-Invariant Visual Features for Lipreading |  |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance | 2025 |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance |  |  |
| MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading | 2026 |  |
| MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading |  |  |
| Multi-Dimensional Attention Networks for Robust Lipreading | 2026 |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment | 2026 |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment |  |  |
| LoopVSR: A Loop Engineering Framework for Automated Repair of Visual Speech Recognition Inference Pipelines | 2026 |  |
| LoopVSR: A Loop Engineering Framework for Automated Repair of Visual Speech Recognition Inference Pipelines | 2026 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading | 2019 |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers | 2020 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |

## contactless-sensing-word-recognition-split

- Table: [`contactless-sensing-word-recognition-split.csv`](contactless-sensing-word-recognition-split.csv) (6960 slot-filled, 49 pattern match, usual design in 8, 5 read in full)
- Inclusion rule: Include decoders that recognise speech units (words, commands, phrases, sentences, syllables or phonemes) from radio sensing (impulse or continuous-wave radar, mmWave, Wi-Fi, RFID backscatter, microwave) or active acoustic sensing (ultrasonic Doppler, inaudible echoes) of articulator motion, silent or voiced, with the sensor contactless, worn or skin-attached (marked per study). Boundary: recovery of the acoustic waveform from throat or wall vibration, speech synthesis without recognition, voice activity or mouth-state detection, authentication, physical modelling, reviews and recordings without an evaluated recognizer are excluded; versions of one study are merged by title and count once; studies the target cites that are absent from the collection are included and counted as having no source text; timing against the target's first public month 2025-09: prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after 2026-03.
- Used in: [IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks](../../reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol/)

| Paper | Year | Evidence |
| --- | --- | --- |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  |  |
| A large-scale multimodal dataset of human speech recognition |  |  |
| IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases |  |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces |  |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| A comprehensive multimodal dataset for contactless lip reading and acoustic analysis | 2023 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar |  |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases | 2023 |  |
| HPSpeech: Silent Speech Interface for Commodity Headphones |  |  |
| M2SILENT: Enabling Multi-user Silent Speech Interactions via Multi-directional Speakers in Shared Spaces |  |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar |  |  |
| A user-friendly headset for radar-based silent speech recognition | 2022 |  |
| A User-Friendly Headset for Radar-Based Silent Speech Recognition |  |  |
| RaSSpeR: Radar-based Silent Speech Recognition | 2021 |  |
| RaSSpeR: Radar-based Silent Speech Recognition |  |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interface | 2025 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces |  |  |
| Evaluation of different antenna types and positions in a stepped frequency continuous-wave radar for silent speech recognition | 2022 |  |
| Evaluation of Different Antenna Types and Positions in a Stepped Frequency Continuous-Wave Radar-Based Silent Speech Interface |  |  |
| SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces | 2026 |  |
| A comprehensive multimodal dataset for contactless lip reading and acoustic analysis | 2023 |  |
| A comprehensive multimodal dataset for contactless lip reading and acoustic analysis | 2023 |  |
| Microwave Speech Recognizer Empowered by a Programmable Metasurface | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| A large-scale Wi-Fi channel state information dataset for contactless human speech recognition | 2026 |  |
| Towards contactless silent speech recognition based on detection of active and visible articulators using IR-UWB radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar | 2022 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar | 2022 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar |  |  |
| Multimodal Speech Recognition with Ultrasonic Sensors |  |  |
| Enhancing Multimodal Silent Speech Interfaces with Feature Selection |  |  |
| Word Error Rate Comparison between Single and Double Radar Solutions for Silent Speech Recognition |  |  |
| SoundLip: Enabling Word and Sentence-level Lip Interaction for Smart Devices |  |  |
| mSilent: Towards General Corpus Silent Speech Recognition Using COTS mmWave Radar |  |  |
| TWLip: Exploring Through-Wall Word-Level Lip Reading Based on Coherent SISO Radar |  |  |
| TWLip-Seq: A Novel Through-Wall Lip-Reading Approach via Sequence-to-Sequence Models and 4-D Radar |  |  |

## cross-corpus-avsr-generalization

- Table: [`cross-corpus-avsr-generalization.csv`](cross-corpus-avsr-generalization.csv) (6960 slot-filled, 75 pattern match, usual design in 33, 4 read in full)
- Inclusion rule: Studies that test already trained visual-only or audio-visual sentence recognizers on at least one corpus or recording condition outside the training domain (another corpus, in-the-wild or conversational video, video calls, Lombard speech, non-frontal views) and report WER per condition. Boundary: in-domain tests with only synthetic noise added are excluded; word-level classification (LRW-type) is excluded; benchmark papers built for such testing are included; versions count once.
- Used in: [Assessing True Generalisability of Audio-Visual Speech Recognisers](../../reviews/assessing-true-generalisability-of-audio-visual-speech-recognisers/), [AVSRBench: A Multi-Condition AVSR Benchmark](../../reviews/avsrbench-a-multi-condition-avsr-benchmark/)

## cued-speech-mandarin-split-protocol

- Table: [`cued-speech-mandarin-split-protocol.csv`](cued-speech-mandarin-split-protocol.csv) (6960 slot-filled, 44 pattern match, usual design in 3, 4 read in full)
- Inclusion rule: Earlier systems evaluated on the Mandarin four-cuer corpus (1,000 sentences, 4,000 videos), classified by whether the split keeps sentences disjoint between training and test and whether a held-out-cuer test is reported. Population: automatic cued speech recognition systems (hand cues, lips or both, from video to phonemes, syllables or words) first public before 2025-02; cue synthesis, perception and neuroimaging studies, temporal segmentation without recognition and system definitions are excluded; versions count once; first public within six months of 2025-08 is concurrent.
- Used in: [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../../reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/), [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../../reviews/cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition |  |  |
| Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition | 2021 |  |
| An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech |  |  |
| Multistream neural architectures for cued-speech recognition using a pre-trained visual feature extractor and constrained CTC decoding |  |  |
| Cross-Modal Mutual Learning for Cued Speech Recognition | 2022 |  |
| A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus |  |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding |  |  |
| Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| Automatic Recognition of Gesture Identity and Onset of Cued-Speech | 2023 |  |
| AUTOMATIC RECOGNITION OF GESTURE IDENTITY AND ONSET OF CUED-SPEECH | 2024 |  |
| isca-aboutabit06_interspeech |  |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus | 2023 |  |
| Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects | 2009 |  |
| isca-heracleous09_interspeech |  |  |
| Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach | 2018 |  |
| Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach | 2018 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and transformers | 2023 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding | 2023 |  |

## degraded-articulatory-input-test

- Table: [`degraded-articulatory-input-test.csv`](degraded-articulatory-input-test.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Include studies in the setting of the M06 topic (decoders that synthesize speech audio or acoustic synthesis parameters from measured articulatory signals: point tracking (EMA, PMA), ultrasound with or without lip video, surface EMG; excluded: acoustic-to-articulatory inversion, talking heads, recognisers, body-conducted acoustic input, articulatory synthesizers driven by targets rather than measurements, corpora and reviews; versions merged by title. Prior = first public before 2014-03 (target first public 2014-09); [concurrent] 2014-03 to 2015-03; [later] after 2015-03.) that test synthesis quality when the articulatory input is degraded at test time: added noise or perturbation, fewer sensors or parameters, or a reduced control space. Boundary: noise in the recorded audio, PCA used only to build input features, articulatory models whose parameter count is fixed by construction without a quality-versus-dimension test, and robustness of recognisers excluded. Later systems that train the acoustic stage on decoded rather than measured articulatory input are counted as the state of the art.
- Used in: [Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications](../../reviews/robust-articulatory-speech-synthesis-using-deep-neural-networks-for-bci-applications/)

## du-in-seeg-word-evaluation-protocol

- Table: [`du-in-seeg-word-evaluation-protocol.csv`](du-in-seeg-word-evaluation-protocol.csv) (6960 slot-filled, 6 pattern match, usual design in 2, 3 read in full)
- Inclusion rule: Same population as the M06 topic of this review; design compared: evaluation protocol on the 61-word task (split, repeated seeds, spread reported, whether comparators are re-run or taken from their sources). Boundary: per-subject protocols only; versions merged by title.
- Used in: [NeuroSketch: A Practical Design Recipe for Neural Decoding](../../reviews/neurosketch-a-practical-design-recipe-for-neural-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals | 2024 |  |
| BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics | 2025 |  |
| A Robust Multi-Scale Framework with Test-Time Adaptation for sEEG-Based Speech Decoding | 2025 |  |
| NeuroSketch: A Practical Design Recipe for Neural Decoding | 2025 |  |
| Du-IN-v2: Unleashing the Power of Vector Quantization for Decoding Cognitive States from Intracranial Neural Signals | 2024 |  |

## dvs-lip-benchmark

- Table: [`dvs-lip-benchmark.csv`](dvs-lip-benchmark.csv) (6960 slot-filled, 6 pattern match, usual design in 6, 4 read in full)
- Inclusion rule: Studies that report a recognition result on the DVS-Lip event-camera lip-reading dataset (100 isolated words, 40 speakers, speaker-disjoint 30/10 train/test split). Boundary: other event datasets (EventLRW, LIPSFUS, private recordings) are excluded unless DVS-Lip is also reported; versions of one study count once.
- Used in: [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../../reviews/lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/), [MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading](../../reviews/mtga-multi-view-temporal-granularity-aligned-aggregation-for-event-based-lip-reading/), [TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading](../../reviews/tvta-trajectory-aware-viseme-guided-temporal-aggregation-for-event-based-lip-reading/)

## eeg-acoustic-feature-regression-test-condition

- Table: [`eeg-acoustic-feature-regression-test-condition.csv`](eeg-acoustic-feature-regression-test-condition.csv) (6960 slot-filled, 116 pattern match, usual design in 6, 6 read in full)
- Inclusion rule: Neural-network decoders that regress a continuous acoustic feature of heard speech (speech envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded while people listen to speech. Boundary: linear backward decoders, TRF and CCA, match/mismatch and attention classification networks without a regressed output, intracranial, MEG-only and fMRI recordings, imagery, covert and production tasks, text or semantic output, datasets, reviews and neurophysiology studies are excluded; versions and further reports of one study are merged by title; works the target cites and works described by the included studies are screened by the same rule, also when the collection has no source text for them. One population for M06 and M12.
- Used in: [Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction](../../reviews/cross-attention-guided-wavenet-for-eeg-to-mel-spectrogram-reconstruction/), [DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction](../../reviews/dmf2mel-a-dynamic-multiscale-fusion-network-for-eeg-driven-mel-spectrogram-reconstruction/), [SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG](../../reviews/ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| LE25 |  |  |
| Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG | 2025 |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG | 2026 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors |  |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors |  |  |
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding |  |  |
| NEUROTOKEN: Joint Source and Directional AAD with Envelope Decoding via Conditional Flow Matching | 2026 |  |
| NEUROTOKEN: Joint Source and Directional AAD with Envelope Decoding via Conditional Flow Matching | 2026 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2023 |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods | 2019 |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2023 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2022 |  |
| HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction | 2026 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction |  |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| EEG-based Short-time Auditory Attention Detection using Multi-task Deep Learning | 2020 |  |
| HappyQuokka System for ICASSP 2023 Auditory EEG Challenge | 2023 |  |
| ConvConcatNet: a deep convolutional neural network to reconstruct mel spectrogram from the EEG | 2024 |  |
| Machine learning for decoding listeners attention from EEG evoked by continuous speech | 2017 |  |
| Cross-Attention-Guided WaveNet for Mel Spectrogram Reconstruction in the ICASSP 2024 Auditory EEG Challenge | 2024 |  |
| Robust decoding of the speech envelope from EEG recordings through deep neural networks | 2022 |  |
| Decoding auditory EEG responses using an adapted WaveNet | 2023 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG | 2024 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods. |  |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2022 |  |
| Contrastive representation learning with transformers for robust auditory EEG decoding | 2025 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |

## eeg-held-out-subject-test

- Table: [`eeg-held-out-subject-test.csv`](eeg-held-out-subject-test.csv) (6960 slot-filled, 153 pattern match, usual design in 46, 2 read in full)
- Inclusion rule: EEG decoding studies that report accuracy on subjects whose data were not used to train the decoder (leave-one-subject-out, a fixed set of held-out subjects, or subject-independent cross-validation). Boundary: within-subject cross-validation only, fine-tuning on the test subject's labeled trials before scoring (counted, but recorded as calibrated transfer), and reviews are excluded; versions of one study count once.
- Used in: [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../../reviews/cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/), [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../../reviews/do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/), [MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding](../../reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding/), [Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration](../../reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration/)

## eeg-letter-decoder-accuracy-reporting

- Table: [`eeg-letter-decoder-accuracy-reporting.csv`](eeg-letter-decoder-accuracy-reporting.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Same population as the M04 topic (scalp EEG letter decoders, prior before 2025-03). Design compared: the accuracy a study reports, a mean over folds, sessions or participants (or every participant) with selection data kept apart from the test data, versus the maximum over folds of the best-epoch accuracy on the held-out fold. Keyword counts over the topic candidates (averaged accuracy; validation set or early stopping) are upper bounds and include later work.
- Used in: [Handwriting Imagery EEG Classification based on Convolutional Neural Networks](../../reviews/handwriting-imagery-eeg-classification-based-on-convolutional-neural-networks/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Low-Latency Neural Inference on an Edge Device for Real-Time Handwriting Recognition from EEG Signals | 2025 |  |
| Neural Spelling: A Spell-Based BCI System for Language Neural Decoding | 2026 |  |
| An EEG dataset for handwriting imagery decoding of Chinese character strokes and Pinyin | 2026 |  |
| Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition | 2026 |  |
| Online recognition of handwritten characters from scalp-recorded brain activities during handwriting | 2021 |  |
| Imagined character recognition through EEG signals using deep convolutional neural network | 2021 |  |
| NeuroAiR: Deep Learning Framework for Airwriting Recognition from Scalp-recorded Neural Signals | 2023 |  |
| Handwritten character classification from EEG through continuous kinematic decoding | 2024 |  |
| Decoding Imagined Handwriting from EEG | 2025 |  |
| Mind-pinyin speller | 2025 |  |
| Towards Scalable Handwriting Communication via EEG Decoding and Latent Embedding Integration | 2024 |  |

## eeg-speech-envelope-decoder-evaluation

- Table: [`eeg-speech-envelope-decoder-evaluation.csv`](eeg-speech-envelope-decoder-evaluation.csv) (6960 slot-filled, 165 pattern match, usual design in 29, 7 read in full)
- Inclusion rule: Decoders that reconstruct the speech envelope (or relate continuous speech features to EEG) from scalp or ear EEG recorded while participants listen to speech: linear backward (stimulus-reconstruction) decoders and CCA, nonlinear neural-network reconstruction, and neural-network match/mismatch models; attention decoding counts when it works through envelope reconstruction. Boundary: neural networks that classify attention from EEG alone, without a speech input, are excluded; MEG is excluded; also excluded are forward-only (encoding/TRF) neurophysiology without a backward decoder, phase or coherence analyses, reviews, editorials, toolboxes, intracranial or stereotactic recordings, production tasks and isolated-phoneme classification. Versions and further reports of one study are merged. prior = first public before 2022-03; [concurrent] 2022-03 to 2023-03 (target first public 2022-09, bioRxiv 10.1101/2022.09.28.509945); [later] after 2023-03.
- Used in: [Decoding of the speech envelope from EEG using the VLAAI deep neural network](../../reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods | 2019 |  |
| Neurophysiological Indices of Audiovisual Speech Processing Reveal a Hierarchy of Multisensory Integration Effects | 2021 |  |
| Eye Can Hear Clearly Now: Inverse Effectiveness in Natural Audiovisual Speech Processing Relies on Long-Term Crossmodal Temporal Integration | 2016 |  |
| Decoding Speech Comprehension from Continuous EEG recordings | 2019 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2022 |  |
| Robust EEG-Based Decoding of Auditory Attention With High-RMS-Level Speech Segments in Noisy Conditions | 2020 |  |
| A Comparison of Regularization Methods in Forward and Backward Models for Auditory Attention Decoding | 2018 |  |
| Decoding the Attended Speaker From EEG Using Adaptive Evaluation Intervals Captures Fluctuations in Attentional Listening | 2020 |  |
| A Speech-Level–Based Segmented Model to Decode the Dynamic Auditory Attention States in the Competing Speaker Scenes | 2021 |  |
| Ear-EEG Measures of Auditory Attention to Continuous Speech | 2022 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Relating the Fundamental Frequency of Speech with EEG Using a Dilated Convolutional Network |  |  |
| EEG-based Short-time Auditory Attention Detection using Multi-task Deep Learning | 2020 |  |
| Neural Entrainment to Natural Speech Envelope Based on Subject Aligned EEG Signals |  |  |
| Towards a Greater Understanding of the Neurophysiology of Natural Audiovisual Speech Processing: a System Identification Approach to EEG | 2016 |  |
| Target speaker detection with concealed EEG around the ear | 2016 |  |
| Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope | 2018 |  |
| Effect of number and placement of EEG electrodes on measurement of neural tracking | 2020 |  |
| pmc-6756133-taskatt |  |  |
| pmc-8480853-envelopespeechmusic |  |  |
| avsp-tan19b-corttrack4yo |  |  |
| pmc-12956257-avcocktail |  |  |
| pmc-5938416-bayesatt |  |  |
| pmc-6636082-thetadelta |  |  |
| pmc-6657402-selatt |  |  |
| pmc-7083526-snhl |  |  |
| pmc-7147120-hearingent |  |  |
| pmc-7200998-highgamma |  |  |
| pmc-7828508-onlineaad |  |  |
| pmc-8032942-hanoisereduction |  |  |
| pmc-8304083-spatialatt |  |  |
| pmc-9305413-alpha |  |  |
| pmc-8333999-cmaatt |  |  |
| pmc-8365753-dualspk |  |  |
| pmc-9039340-sungtrack |  |  |
| pmc-9396306-cientrain |  |  |
| pmc-9874229-bimodal |  |  |

## eeg-speech-regression-network-test-subjects

- Table: [`eeg-speech-regression-network-test-subjects.csv`](eeg-speech-regression-network-test-subjects.csv) (7345 slot-filled, 31 pattern match, usual design in 10, 3 read in full)
- Inclusion rule: Neural networks that regress a continuous speech representation (envelope or mel spectrogram) from scalp EEG and are evaluated on the KU Leuven story corpus (SparrKULee) or the ICASSP auditory EEG challenge data derived from it, the benchmark the target names; this benchmark defines a held-out-subjects test set, so the boundary keeps the test-subject question comparable. Other corpora, classifiers, MEG, fMRI and intracranial recordings excluded; versions merged. prior = first public before 2025-08; [concurrent] 2025-08 to 2026-08; [later] after 2026-08 (target first public 2026-02).
- Used in: [DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG](../../reviews/decaf-dynamic-envelope-context-aware-fusion-for-speech-envelope-reconstruction-from-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2023 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG | 2024 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2022 |  |
| Contrastive representation learning with transformers for robust auditory EEG decoding | 2025 |  |

## eeg-to-text-noise-input-control

- Table: [`eeg-to-text-noise-input-control.csv`](eeg-to-text-noise-input-control.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Brain-signal language decoders (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical) with multi-word output, whether the language was read, heard, produced, attempted or imagined; versions merged by title. Excluded: isolated-unit decoders, acoustic reconstruction, selection-based spelling, studies without a language decoder, reviews, datasets, non-brain signals. Design compared: how test outputs are produced and controlled (teacher-forced versus free-running output, noise-input control, and both on one decoder); data-augmentation noise is not an input control. prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11 (target first public 2024-05, arXiv v1); [later] after 2024-11.
- Used in: [Evaluating EEG-to-text models through noise-based performance analysis](../../reviews/evaluating-eeg-to-text-models-through-noise-based-performance-analysis/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Improving EEG based Continuous Speech Recognition | 2019 |  |
| On Neural Phone Recognition of Mixed-Source ECoG Signals | 2019 |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| Improving EEG based continuous speech recognition using GAN | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems | 2020 |  |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| A dual-channel language decoding from brain activity with progressive transfer training | 2021 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| doi-10.1038-s41593-020-0608-8 |  |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Real-time classification of auditory sentences using evoked cortical activity in humans | 2018 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| Semantic reconstruction of continuous language from non-invasive brain recordings | 2022 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation |  |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |

## emg-command-evaluation-reporting

- Table: [`emg-command-evaluation-reporting.csv`](emg-command-evaluation-reporting.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Surface-EMG closed-set classifiers of isolated words, phrases, syllables, letters or commands, first public before 2025-11; the design compared is how test samples are separated from training samples (trials from the training recordings by random split or cross-validation, held-out session, electrode shift or held-out users). Boundary: same population as the M05 topic; a study whose separation is not stated in the source is not resolved.
- Used in: [A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient](../../reviews/a-novel-silent-speech-recognition-approach-based-on-parallel-inception-convolutional-neural-network/), [EMG Based Silent Speech Recognition](../../reviews/emg-based-silent-speech-recognition/), [Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities](../../reviews/silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities/)

## emg-decoder-speaker-and-session-count

- Table: [`emg-decoder-speaker-and-session-count.csv`](emg-decoder-speaker-and-session-count.csv) (6960 slot-filled, 126 pattern match, usual design in 80, 5 read in full)
- Inclusion rule: Surface-EMG speech decoders (recognition or synthesis), classified by how many speakers are tested and whether a re-attached recording session is held out. Boundary: reviews, non-decoders and acoustic-microphone studies excluded; versions of one study count once; pattern-match counts over the ledger population are upper bounds (a paper can name several counts); the verdict uses the dated sEMG population before 2006-03, classified by reading.
- Used in: [Can we decode phonetic features in inner speech using surface electromyography?](../../reviews/can-we-decode-phonetic-features-in-inner-speech-using-surface-electromyography/), [Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face](../../reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the/), [Speech Recognition Using EMG; Mime Speech Recognition](../../reviews/speech-recognition-using-emg-mime-speech-recognition/), [Towards a Practical Silent Speech Recognition System](../../reviews/towards-a-practical-silent-speech-recognition-system/), [Towards Continuous Speech Recognition Using Surface Electromyography](../../reviews/towards-continuous-speech-recognition-using-surface-electromyography/)

## emg-text-unseen-sentence-test

- Table: [`emg-text-unseen-sentence-test.csv`](emg-text-unseen-sentence-test.csv) (6960 slot-filled, 64 pattern match, usual design in 13, 3 read in full)
- Inclusion rule: Surface-EMG decoders whose output is scored with WER or CER (recognition, or ASR on synthesized speech); the design compared is whether the headline error is measured on sentences absent from all training data (sentence-disjoint, open vocabulary) or on repeats of training sentences (closed set). Boundary: a paper is counted under each protocol its text names; reviews count as pattern matches only; versions of one study count once.
- Used in: [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../../reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/), [Development of sEMG sensors and algorithms for silent speech recognition](../../reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition/), [emg2speech: Synthesizing speech from electromyography using self-supervised speech models](../../reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models/), [Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding](../../reviews/multi-subject-pretraining-enables-short-calibration-personalization-for-closed-corpus-surface-emg-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  | Abstract |
| Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding | 2026 | Sec. 3.2 |
| An Improved Model for Voicing Silent Speech |  | Sec. 1 |

## evaluation-of-3d-tongue-display-from-measured-data

- Table: [`evaluation-of-3d-tongue-display-from-measured-data.csv`](evaluation-of-3d-tongue-display-from-measured-data.csv) (7345 slot-filled, 145 pattern match, usual design in 5, 4 read in full)
- Inclusion rule: Include systems that animate a 3D tongue shape (model, mesh or surface) frame by frame from direct measurements of the tongue during speech (ultrasound, EMA, optopalatography, tagged MRI), any signal. Boundary: exclude 3D tongues driven by acoustics, text, face motion or muscle commands, static 3D anatomy or static reconstructions of sustained sounds, 2D-only displays, face-only talking heads, perception (listener) studies of an animation, decoders and reviews; count versions once by title and one system once across papers. Rule tightened in triage (2026-12-01) to apply the population rules; the earlier wording included reconstructions and did not exclude perception studies.
- Used in: [Contour-based 3D tongue motion visualization using ultrasound image sequences](../../reviews/contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Progress in Animation of an EMA-Controlled Tongue Model for Acoustic-Visual Speech Synthesis |  |  |
| Speech animation using electromagnetic articulography as motion capture data |  |  |
| Contour-based 3D tongue motion visualization using ultrasound image sequences |  |  |
| A real-time framework for visual feedback of articulatory data using statistical shape models |  |  |
| Automatic animation of an articulatory tongue model from ultrasound images of the vocal tract | 2018 |  |
| Automatic animation of an articulatory tongue model from ultrasound images using Gaussian mixture regression | 2014 |  |
| A real-time framework for visual feedback of articulatory data using statistical shape models | 2016 |  |
| Opti-speech: a real-time, 3d visual feedback system for speech training | 2014 |  |
| From experiments to articulatory motion—A three dimensional talking head model | 2009 |  |
| From experiments to articulatory motion — A three dimensional talking head model | 2009 |  |
| Speech animation using EMA as motion capture data | 2013 |  |
| Optopalatograph: real-time feedback of tongue movement in 3D | 1998 |  |
| 3d tongue motion visualization based on ultrasound image sequences | 2014 |  |

## fmri-language-decoder-brain-free-control

- Table: [`fmri-language-decoder-brain-free-control.csv`](fmri-language-decoder-brain-free-control.csv) (6960 slot-filled, 47 pattern match, usual design in 8, 10 read in full)
- Inclusion rule: fMRI decoders of language stimuli (heard, read or imagined words, sentences or stories) whose output is multi-word language: generated word sequences, language-model candidates selected by a brain model, or retrieval of sentences or captions, first public before 2026-01 (prior); 2026-01 to 2027-01 is [concurrent] (target first public 2026-07). Boundary: decoders of image- or video-evoked activity into captions are excluded (non-linguistic stimuli); EEG, MEG and intracranial decoders are excluded; encoding-only and neuroscience studies, commentaries, reviews, theses and datasets are excluded; versions and further reports of one study are merged; works the target cites are screened by the same rule.
- Used in: [How Many Bytes Can You Take Out Of Brain-To-Text Decoding?](../../reviews/how-many-bytes-can-you-take-out-of-brain-to-text-decoding/), [The Capacity of Thought: Benchmarking Llama 3.2 in Semantic fMRI Neural Language Decoding and Improving the Huth Encoding-Model Baseline](../../reviews/the-capacity-of-thought-benchmarking-llama-3-2-in-semantic-fmri-neural-language-decoding-and-improvi/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Language Reconstruction with Brain Predictive Coding from fMRI Data | 2026 |  |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| BrainLLM: Generative Language Decoding from Brain Recordings | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| Modality-Agnostic fMRI Decoding of Vision and Language | 2024 |  |
| MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities |  |  |
| Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM | 2024 |  |
| How Many Bytes Can You Take Out Of Brain-To-Text Decoding? |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Optimizing fMRI Data Acquisition for Decoding Natural Speech with Limited Participants | 2025 |  |
| Semantic reconstruction of continuous language from non-invasive brain recordings | 2023 |  |
| Semantic language decoding across participants and stimulus modalities | 2025 |  |
| Decoding concept representations in aphasia after stroke | 2025 |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |

## fnirs-language-decoder-test-vocabulary

- Table: [`fnirs-language-decoder-test-vocabulary.csv`](fnirs-language-decoder-test-vocabulary.csv) (7345 slot-filled, 45 pattern match, usual design in 8, 5 read in full)
- Inclusion rule: Same population and window as the M06 topic. Design compared: whether the reported test items were seen in training (closed class set, or retrieval over training words) or held out (leave-two-words-out, held-out categories or unseen sentences).
- Used in: [MindSpeech: Continuous imagined speech decoding using high-density fNIRS and prompt tuning for advanced human-AI interaction](../../reviews/mindspeech-continuous-imagined-speech-decoding-using-high-density-fnirs-and-prompt-tuning-for-advanc/), [Towards semantic reconstruction of individual words from fNIRS using CLIP loss](../../reviews/towards-semantic-reconstruction-of-individual-words-from-fnirs-using-clip-loss/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Online classification of imagined speech using functional near-infrared spectroscopy signals |  |  |
| MindGPT: Advancing Human-AI Interaction with Non-Invasive fNIRS-Based Imagined Speech Decoding |  |  |
| MindSpeech: Continuous Imagined Speech Decoding using High-Density fNIRS and Prompt Tuning for Advanced Human-AI Interaction |  |  |
| Towards Semantic Reconstruction of Individual Words from fNIRS Using CLIP Loss | 2026 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface | 2018 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Brain-Computer Interface-Based Communication in the Completely Locked-In State | 2017 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |
| Speech Recognition via fNIRS Based Brain Signals. | 2018 |  |
| Decoding semantic representations from functional near-infrared spectroscopy signals | 2018 |  |
| Brain decoding using fNIRS | 2021 |  |
| A bimodal deep learning architecture for EEG-fNIRS decoding of overt and imagined speech | 2021 |  |
| Decoding of semantic categories of imagined concepts of animals and tools in fNIRS | 2021 |  |
| Semantic reconstruction from fNIRS using recurrent neural networks | 2025 |  |

## grid-sentence-lipreading-protocol

- Table: [`grid-sentence-lipreading-protocol.csv`](grid-sentence-lipreading-protocol.csv) (6960 slot-filled, 93 pattern match, usual design in 54, 5 read in full)
- Inclusion rule: Lip-reading or VSR studies whose ledger names optical-camera input and the GRID corpus, classified by the evaluation partition their full text names: an unseen-speaker (speaker-independent or held-out speaker) split, an overlapped-speaker (seen-speaker or speaker-dependent) split, or explicit reuse of the held-out speakers 1, 2, 20 and 22. A separate regex counts studies that report a standard deviation, a confidence interval or a significance test. Boundary: audio-only GRID work and GRID studies without a recognition or synthesis decoder are excluded; a study counts under every partition its text names (upper bound); versions count once by key.
- Used in: [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../../reviews/a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/), [A Robust and Integrated Speech Recognition Tool for Dysarthria Patients Using Lip Movement Recognition](../../reviews/a-robust-and-integrated-speech-recognition-tool-for-dysarthria-patients-using-lip-movement-recog/), [DualLip: A System for Joint Lip Reading and Generation](../../reviews/duallip-a-system-for-joint-lip-reading-and-generation/), [Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments](../../reviews/hybrid-attention-mechanisms-in-3d-cnn-for-noise-resilient-lip-reading-in-complex-environments/), [Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization](../../reviews/landmark-guided-cross-speaker-lip-reading-with-mutual-information-regularization/), [LCANet: End-to-End Lipreading with Cascaded Attention-CTC](../../reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc/), [Lip Reading Model – Convert Silent Video to Text](../../reviews/lip-reading-model-convert-silent-video-to-text/), [Lip Reading Using Convolutional Neural Networks](../../reviews/lip-reading-using-convolutional-neural-networks/), [LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks](../../reviews/lipcoordnet-a-dual-stream-deep-learning-architecture-for-visual-speech-recognition-using-facial-landmarks/), [LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers](../../reviews/lipformer-learning-to-lipread-unseen-speakers-based-on-visual-landmark-transformers/), [LipNet: End-to-End Sentence-level Lipreading](../../reviews/lipnet-end-to-end-sentence-level-lipreading/), [Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition](../../reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks/), [Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading](../../reviews/pseudo-convolutional-policy-gradient-for-sequence-to-sequence-lip-reading/), [Two-stage visual speech recognition for intensive care patients](../../reviews/two-stage-visual-speech-recognition-for-intensive-care-patients/), [Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture](../../reviews/vision-based-silent-speech-recognition-using-hybrid-3d-cnn-and-bi-lstm-architecture/)

## head-worn-silent-command-remount-and-walking-test

- Table: [`head-worn-silent-command-remount-and-walking-test.csv`](head-worn-silent-command-remount-and-walking-test.csv) (6960 slot-filled, 76 pattern match, usual design in 30, 4 read in full)
- Inclusion rule: Same population as the M05 topic head-worn-silent-command-sensing-principle; the design compared is whether the evaluation includes a test after re-attaching the device or on a held-out recording session, and a test while walking. Boundary: a study counts under every test its text reports (keyword matches checked in context); studies known only from abstracts count by their abstracts.
- Used in: [Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors](../../reviews/silent-speech-eyewear-interface-silent-speech-recognition-method-using-eyewear-and-an-ear-mounted-mi/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency |  |  |
| Robust Dual-Modal Speech Keyword Spotting for XR Headsets | 2024 |  |
| Wearable intelligent throat enables natural speech in stroke patients with dysarthria |  |  |
| Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm |  |  |
| Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones |  |  |
| doi-10.1038-s41467-022-33457-9 |  |  |
| doi-10.1038-s41467-025-68228-9 |  |  |
| All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics |  |  |
| doi-10.1038-s41528-024-00315-1 |  |  |
| doi-10.1044-2021_jslhr-20-00257 | 2021 |  |
| doi-10.1109-tim.2025.3583386 |  |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| HPSpeech: Silent Speech Interface for Commodity Headphones |  |  |
| Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities | 2020 |  |
| Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor |  |  |
| Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments | 2024 |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| A user-friendly headset for radar-based silent speech recognition | 2022 |  |
| A User-Friendly Headset for Radar-Based Silent Speech Recognition |  |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on wearable | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on weara | 2024 |  |
| Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments | 2024 |  |
| Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments | 2024 |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| Wearable intelligent throat enables natural speech in stroke patients with dysarthria | 2026 |  |
| Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities | 2020 |  |
| Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor | 2021 |  |
| A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor | 2023 |  |
| EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing | 2023 |  |
| EarCommand: "Hearing" Your Silent Speech Commands In Ear | 2022 |  |
| MuteIt: Jaw Motion Based Unvoiced Command Recognition Using Earable | 2022 |  |
| Derma: Silent Speech Interaction Using Transcutaneous Motion Sensing | 2021 |  |
| Silent Speech Eyewear Interface: Silent Speech Recognition Method using Eyewear with Infrared Distance Sensors | 2022 |  |
| E-MASK: A Mask-Shaped Interface for Silent Speech Interaction with Flexible Strain Sensors | 2022 |  |
| Unvoiced: Designing an LLM-assisted Unvoiced User Interface using Earables | 2024 |  |
| dtic-ada410037 | 2001 |  |
| isca-manabe03_eurospeech | 2003 |  |
| doi-10.1109-asru.2005.1566521 | 2005 |  |
| isca-walliczek06_interspeech | 2006 |  |
| isca-meltzner08-subvocal | 2008 |  |
| isca-deng09-semgdisord | 2009 |  |
| isca-sridhar10_interspeech | 2010 |  |
| isca-raugas10 | 2010 |  |
| doi-10.5220-0003786100910100 | 2012 |  |
| isca-freitas14_interspeech | 2014 |  |
| doi-10.5772-60467 | 2016 |  |
| doi-10.1126-sciadv.1601185 | 2016 |  |
| doi-10.15439-2017f153 | 2017 |  |
| doi-10.1145-3172944.3172977 | 2018 |  |
| doi-10.1088-1742-6596-1438.1.012032 | 2020 |  |
| doi-10.1038-s41378-019-0127-5 | 2020 |  |
| doi-10.1109-jbhi.2020.3034158 | 2020 |  |
| doi-10.1088-1741-2552-abca14 | 2021 |  |
| doi-10.1088-1757-899x-1062-1-012055 | 2021 |  |
| SilentMask: Mask-type Silent Speech Interface with Measurement of Mouth Movement | 2021 |  |
| Feasibility Study on Vocal Command Recognition using a Face-Mask with Printed Strain Gauge toward Silent Speech Interaction | 2021 |  |

## heard-sound-category-decoder-class-order

- Table: [`heard-sound-category-decoder-class-order.csv`](heard-sound-category-decoder-class-order.csv) (3268 slot-filled, 111 pattern match, usual design in 6, 5 read in full)
- Inclusion rule: Decoders whose classes are categories of a heard sound (speech in different languages or intelligibility, music, silence or rest, or other sound categories), from brain or head signals with any sensor, reporting a classification result. Prior: first public before 2026-03-08 (six months before the target's first public date, 2026-09-08); 2026-03-08 to 2027-03-08 is [concurrent]. Versions and reports of the same study once. Boundary: produced, attempted or imagined speech, words, phonemes, tones or phonetic contrasts as classes, encoding or tracking analyses without a category classifier, animal recordings, reviews and datasets without their own decoder, and sensors on the face, mouth or tongue are excluded. Design compared: sensor family (contact, scanner, implanted, remote) and number of classes; for M12 also the order of classes within a run and the test session.
- Used in: [Non-contact optical decoding of multiple cortical language and auditory response states in Wernicke's area](../../reviews/non-contact-optical-decoding-of-multiple-cortical-language-and-auditory-response-states-in-werni/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| Contactless optical decoding of cortical language responses via region-transferable speckle dynamics | 2026 |  |
| Similar Hierarchical Representation of Speech and Other Complex Sounds In the Brain and Deep Residual Networks: An MEG Study | 2023 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Decoding Multiple Sound-Categories in the Auditory Cortex by Neural Networks: An fNIRS Study | 2021 |  |
| The Temporal Voice Areas are not | 2022 |  |
| Distinct functional levels of human voice processing in the auditory cortex | 2023 |  |

## heard-sound-reconstruction-speaker-identity-test

- Table: [`heard-sound-reconstruction-speaker-identity-test.csv`](heard-sound-reconstruction-speaker-identity-test.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Human studies that reconstruct an acoustic representation of heard speech or sound (spectrogram, modulation, acoustic features, vocoder parameters, or a pretrained latent decoded to audio) from neural recordings of any modality (ECoG, sEEG, intracortical, MEG, EEG, fMRI) and evaluate the reconstruction. Boundary: production, attempted, mimed or imagined speech, envelope-only tracking and attention decoding, segment or word classification and identification without an acoustic reconstruction, encoding-only studies, reviews, datasets and non-human recordings are excluded; versions of one study are merged by title; works the target cites are added.
- Used in: [Reconstructing voice identity from noninvasive auditory cortex recordings](../../reviews/reconstructing-voice-identity-from-noninvasive-auditory-cortex-recordings/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Kernel convolution model for decoding sounds from time-varying neural responses | 2015 |  |
| Towards Decoding Brain Activity During Passive Listening of Speech | 2024 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| arxiv-2501.04844 |  |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reco | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reco |  |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals w | 2026 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals w | 2026 |  |
| Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding | 2026 |  |
| doi-10.1038-nature11020 |  |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Natural speech re-synthesis from direct cortical recordings using a pre-trained |  |  |
| Towards naturalistic speech decoding from intracranial brain data | 2022 |  |
| doi-10.1371-journal.pbio.1001251 |  |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EE |  |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks | 2015 |  |
| Natural sounds can be reconstructed from human neuroimaging data using deep neur | 2025 |  |
| Natural sounds can be reconstructed from human neuroimaging data using deep neur | 2025 |  |
| High-fidelity neural speech reconstruction through an efficient acoustic-linguis | 2026 |  |
| Reconstructing Speech from Human Auditory Cortex | 2012 |  |
| Reconstructing speech from human auditory cortex | 2012 |  |
| Perceptual restoration of masked speech in human cortex | 2016 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddin | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddin | 2026 |  |

## heard-speech-eeg-decoder-absolute-score-reported

- Table: [`heard-speech-eeg-decoder-absolute-score-reported.csv`](heard-speech-eeg-decoder-absolute-score-reported.csv) (6960 slot-filled, 316 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Closed-set decoders that identify heard speech (phonemes, syllables, vowels, consonants, words, sentences or segments, including match-mismatch of heard segments) from scalp EEG or MEG, with trained classifiers or templates, first public before 2025-03-02. Boundary: imagined, produced, read or typed speech, intracranial or animal recordings, envelope or spectrogram reconstruction scored by correlation, text generation, attention decoding, neurophysiology or ERP studies without a decoder, datasets without a decoder and reviews are excluded; versions of one study count once; works the target cites are screened by the same rule. Prior = first public before 2024-03-02 (22 unique studies); [concurrent] 2024-03-02 to 2025-03-02. One population for M05 and M12. Design label: the study states an absolute decoding score (accuracy or AUC) for its decoder.
- Used in: [Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding](../../reviews/transcranial-magnetic-stimulation-facilitates-neural-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Discrimination of speech stimuli based on neuronal response phase patterns depends on acoustics but not comprehension | 2010 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Relating the Fundamental Frequency of Speech with EEG Using a Dilated Convolutional Network |  |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Phase patterns of neuronal responses reliably discriminate speech in human auditory cortex | 2007 |  |
| Auditory cortex tracks both auditory and visual stimulus dynamics using low-frequency neuronal phase modulation | 2010 |  |
| EEG phase patterns reflect the selectivity of neural firing | 2013 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding Speech Perception by Native and Non-Native Speakers Using | 2013 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach | 2017 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |
| Subject-independent classification of Japanese spoken sentences by multiple frequency bands phase pattern of EEG response during speech perception | 2017 |  |
| EEG-based classification of natural sounds reveals specialized responses to speech and music | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |
| Neural correlates of categorical perception of speech | 2021 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Data-driven machine learning models for decoding speech categorization from evoked brain responses | 2020 |  |
| Exploratory methods for high-performance EEG speech decoding | 2021 |  |

## heard-speech-unit-eeg-selection-and-test-data

- Table: [`heard-speech-unit-eeg-selection-and-test-data.csv`](heard-speech-unit-eeg-selection-and-test-data.csv) (6960 slot-filled, 316 pattern match, usual design in 3, 7 read in full)
- Inclusion rule: Closed-set decoders that identify heard speech (phonemes, syllables, vowels, consonants, words, sentences or segments) from scalp EEG or MEG, with trained classifiers or templates, first public before 2022-05-16. Boundary: imagined, produced, read or typed speech, intracranial or animal recordings, envelope or spectrogram reconstruction scored by correlation, text generation, attention decoding, neurophysiology or ERP studies without a decoder, datasets without a decoder and reviews are excluded; versions of one study count once; works the target cites are screened by the same rule, including those with no source text in the collection. Prior = first public before 2021-05-16 (14 unique studies); [concurrent] 2021-05-16 to 2022-05-16. One population for M05, M06 and M12.
- Used in: [Exploratory methods for high-performance EEG speech decoding](../../reviews/exploratory-methods-for-high-performance-eeg-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Discrimination of speech stimuli based on neuronal response phase patterns depends on acoustics but not comprehension | 2010 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Phase patterns of neuronal responses reliably discriminate speech in human auditory cortex | 2007 |  |
| Auditory cortex tracks both auditory and visual stimulus dynamics using low-frequency neuronal phase modulation | 2010 |  |
| EEG phase patterns reflect the selectivity of neural firing | 2013 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding Speech Perception by Native and Non-Native Speakers Using | 2013 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach | 2017 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |
| Subject-independent classification of Japanese spoken sentences by multiple frequency bands phase pattern of EEG response during speech perception | 2017 |  |
| EEG-based classification of natural sounds reveals specialized responses to speech and music | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |
| Neural correlates of categorical perception of speech | 2021 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Data-driven machine learning models for decoding speech categorization from evoked brain responses | 2020 |  |
| Exploratory methods for high-performance EEG speech decoding | 2021 |  |

## human-lipreader-baseline

- Table: [`human-lipreader-baseline.csv`](human-lipreader-baseline.csv) (6960 slot-filled, 64 pattern match, usual design in 40, 116 read in full)
- Inclusion rule: Include studies that place, on the same metric, the results of machine lipreading or silent speech recognition alongside the results of human lipreaders (experts, people with hearing impairment, or general participants) reading the same data (the same test set or a subset of it). Boundary: exclude intelligibility assessments in which people listen to reconstructed speech. Exclude those that only cite human performance as literature values. Exclude studies of lipreading ability among humans with no machine results. Count different versions of the same study as one item.
- Used in: [Comparison of human and machine-based lip-reading](../../reviews/comparison-of-human-and-machine-based-lip-reading/), [Large-Scale Visual Speech Recognition](../../reviews/large-scale-visual-speech-recognition/), [Lip Reading Sentences in the Wild](../../reviews/lip-reading-sentences-in-the-wild/), [LipNet: End-to-End Sentence-level Lipreading](../../reviews/lipnet-end-to-end-sentence-level-lipreading/), [The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders?](../../reviews/the-lipreading-gap-do-vsr-models-perceive-visual-speech-like-human-lipreaders/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LipNet: End-to-End Sentence-level Lipreading (2016) |  | §1, §4.4 Table |
| Lip Reading Sentences in the Wild | 2017 | §5.2, Table 5 |
| Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database (FG 2017) |  | Abstract |
| Large-Scale Visual Speech Recognition |  | Abstract |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? |  | §1 |
| isca-hilder09_avsp |  | Abstract, §3.3 Table 1 |
| Human Audio-Visual Consonant Recognition Analyzed with Three Bimodal Integration Models | 2009 | §4, Fig. 3 |

## imagined-speech-class-order-and-test-split

- Table: [`imagined-speech-class-order-and-test-split.csv`](imagined-speech-class-order-and-test-split.csv) (6960 slot-filled, 7 pattern match, usual design in 4, 5 read in full)
- Inclusion rule: Decoders of imagined or covert speech items from scalp EEG, fNIRS or both that the target cites (its Introduction and Sections 4.2-4.3), first public before 2025-08 (prior); versions once. Boundary: perception-only decoders (Kim et al. 2014; Moinnereau et al. 2018), intracranial (Martin et al. 2016), MEG (Orpella et al. 2022), fMRI and datasets cited only for a channel finding (Nieto et al. 2022) are excluded; cited decoders without source text in the collection are listed as unclassified. Design compared: whether all classes are interleaved within each block or run, or each block holds one class; and the unit that separates test from training trials (random trial split or k-fold; later blocks or sessions held out; held-out subjects).
- Used in: [Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface](../../reviews/classification-of-overt-and-covert-speech-for-near-infrared-spectroscopy-based-brain-computer-interf/), [Decoding covert speech for intuitive control of brain-computer interfaces based on single-trial EEG: a feasibility study](../../reviews/decoding-covert-speech-for-intuitive-control-of-brain-computer-interfaces-based-on-single-trial-eeg-/), [EEG-Based Multiword Imagined Speech Classification for Persian Words](../../reviews/eeg-based-multiword-imagined-speech-classification-for-persian-words/), [Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech](../../reviews/hybrid-eeg-fnirs-phoneme-classification-based-on-imagined-and-perceived-speech/), [Linguistic representation of vowels in speech imagery EEG](../../reviews/linguistic-representation-of-vowels-in-speech-imagery-eeg/), [Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods](../../reviews/recognition-of-eeg-signals-from-imagined-vowels-using-deep-learning-methods/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Online classification of imagined speech using functional near-infrared spectroscopy signals |  |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Decoding Imagined Speech From EEG Using Transfer Learning |  |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods |  |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages | 2018 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods | 2021 |  |
| Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features | 2018 |  |
| A Bimodal Deep Learning Architecture for EEG-fNIRS Decoding of Overt and Imagined Speech | 2022 |  |

## imagined-speech-eeg-chance-reference

- Table: [`imagined-speech-eeg-chance-reference.csv`](imagined-speech-eeg-chance-reference.csv) (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)
- Inclusion rule: Studies that classify imagined, covert or inner speech from scalp EEG (same ledger population as the M13 online-imagined-speech-eeg table); the design compared is whether reported accuracy is referenced against chance: a stated chance level or above-chance test, or an empirical permutation null. Boundary: full-text pattern counts are upper bounds (a chance mention in related work counts); a study whose full text never uses the word 'chance' is counted as giving no chance reference; versions count once.
- Used in: [A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech](../../reviews/a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech/), [A comparison of oscillatory characteristics in covert speech and speech perception](../../reviews/a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/), [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../../reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/), [Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts](../../reviews/deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts/), [EEG classification of imagined syllable rhythm using Hilbert spectrum methods](../../reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods/), [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../../reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/), [Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography](../../reviews/evaluation-of-an-english-language-phoneme-based-imagined-speech-brain-computer-interface-with-low-co/), [Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG](../../reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg/), [Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals](../../reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals/), [Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features](../../reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features/), [Lightweight Diffusion-based Framework for Online Imagined Speech Decoding in Aphasia](../../reviews/lightweight-diffusion-based-framework-for-online-imagined-speech-decoding-in-aphasia/), [Multiclass covert speech classification using extreme learning machine](../../reviews/multiclass-covert-speech-classification-using-extreme-learning-machine/), [Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification](../../reviews/silent-eeg-speech-recognition-using-convolutional-and-recurrent-neural-network/), [SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning](../../reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning/), [Towards Neural Decoding of Imagined Speech based on Spoken Speech](../../reviews/towards-neural-decoding-of-imagined-speech-based-on-spoken-speech/), [Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram](../../reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| Brain wave recognition of words | 1997 |  |
| doi-10.5220-0003769603700373 | 2012 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents | 2016 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2017 |  |

## imagined-speech-eeg-recording-and-test-unit

- Table: [`imagined-speech-eeg-recording-and-test-unit.csv`](imagined-speech-eeg-recording-and-test-unit.csv) (6960 slot-filled, 8 pattern match, usual design in 3, 7 read in full)
- Inclusion rule: Scalp-EEG decoders of imagined, covert or inner speech items (phonemes, vowels, words or commands, or imagined speech against rest) that the target cites (its Introduction, Methods and Results; refs. 9-12, 15, 16, 18, 20-22, 24-27, 32-34, 36), all first public before 2026-02-10 (prior; target first public 2026-08-10, window +-6 months); versions merged by title. Boundary: simulations on synthetic EEG (ref. 15), intracranial recordings (ref. 22), connectivity analyses without a decoder (ref. 13), reviews (refs. 2-8, 35) and non-speech EEG or non-EEG work (refs. 14, 17, 19, 23, 28-31, 37) are excluded; cited decoders absent from the collection are counted as unclassified. Design compared: the unit that separates test from training data (whole trials, blocks or recordings held out; overlapping windows or samples of one trial or recording on both sides; unit not stated). Boundary justification: the comparison is with the earlier decoders the target itself builds on and cites; counts describe that cited set, not the whole field, and are stated as such in the review.
- Used in: [Decoding imagined speech: role of electrode localization and subject-specific classification](../../reviews/decoding-imagined-speech-role-of-electrode-localization-and-subject-specific-classification/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Imagined Speech State Classification for Robust Brain-Computer Interface |  |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Ensemble-based feature engineering mechanism to decode imagined speech from brain signals |  |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning |  |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features |  |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning | 2024 |  |
| Decoding imagined speech from EEG data: a hybrid deep learning approach to capturing spatial and temporal features | 2024 |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features | 2024 |  |

## imagined-speech-eeg-split-repetition-and-selection

- Table: [`imagined-speech-eeg-split-repetition-and-selection.csv`](imagined-speech-eeg-split-repetition-and-selection.csv) (6960 slot-filled, 167 pattern match, usual design in 24, 6 read in full)
- Inclusion rule: Same population as the M02 topic. The design compared is how test data are reused: k-fold or leave-one-out cross-validation or repeated runs, against one fixed split; and whether selection data (validation set, early stopping) are named apart from the test data. Boundary: full-text pattern counts are upper bounds (cross-validation folds called validation sets count as validation); reviews, datasets without a decoder, intracranial recordings and neural analyses without a decoder are excluded; versions count once.
- Used in: [Decoding imagined speech with delay differential analysis](../../reviews/decoding-imagined-speech-with-delay-differential-analysis/), [Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG](../../reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg/), [Enhancing Zero-Shot Intention Decoding by Focusing on the Speech Planning Phase](../../reviews/enhancing-zero-shot-intention-decoding-by-focusing-on-the-speech-planning-phase/), [Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG](../../reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined/), [Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG](../../reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg/), [Imagined Speech Classification Using EEG and Deep Learning](../../reviews/imagined-speech-classification-using-eeg-and-deep-learning/), [Imagined Speech detection with EEG and Deep Learning Models](../../reviews/imagined-speech-detection-with-eeg-and-deep-learning-models/), [Inner speech recognition through electroencephalographic signals](../../reviews/inner-speech-recognition-through-electroencephalographic-signals/), [The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system](../../reviews/the-lightgbm-based-classification-algorithm-for-chinese-characters-speech-imagery-bci-system/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding |  |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder |  |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals | 2022 |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| Inner speech recognition through electroencephalographic signals |  |  |
| Towards Neural Decoding of Imagined Speech based on Spoken Speech |  |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system | 2022 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques |  |  |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| Decoding Imagined Speech From EEG Using Transfer Learning |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM) | 2022 |  |
| Electroencephalogram (EEG) Based Imagined Speech Decoding and Recognition | 2019 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making It Reproducible | 2022 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Preliminary study for intonation classification of imagined speech for brain-computer interface applications | 2022 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Linguistic representation of vowels in speech imagery EEG | 2022 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2021 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |
| Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication | 2021 |  |
| Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions | 2021 |  |

## imagined-speech-neural-test-partition-and-artifact-controls

- Table: [`imagined-speech-neural-test-partition-and-artifact-controls.csv`](imagined-speech-neural-test-partition-and-artifact-controls.csv) (6960 slot-filled, 309 pattern match, usual design in 14, 5 read in full)
- Inclusion rule: Same population as the M06 topic. Design compared: how test data are separated from training data (within-subject k-fold, leave-one-out or random trial split; held-out session or day; held-out subject) and whether imagery is separated from movement (EMG recorded during the covert condition). Boundary: a term used only in related work, or EMG mentioned only as an artifact-removal step or as another modality, does not count as the design; versions once.
- Used in: [DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark](../../reviews/darijaeeg-an-eeg-corpus-of-imagined-and-articulated-speech-in-moroccan-darija-with-a-reproducible-decoding-ben/), [Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals](../../reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals/), [Decoding Imagined Speech From EEG Using Transfer Learning](../../reviews/decoding-imagined-speech-from-eeg-using-transfer-learning/), [Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents](../../reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents/), [Neural Speech Decoding for Amyotrophic Lateral Sclerosis](../../reviews/neural-speech-decoding-for-amyotrophic-lateral-sclerosis/), [SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning](../../reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning/)

## imagined-speech-online-adaptive-vs-fixed-decoder-comparison

- Table: [`imagined-speech-online-adaptive-vs-fixed-decoder-comparison.csv`](imagined-speech-online-adaptive-vs-fixed-decoder-comparison.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Human closed-loop BCIs (online, real-time or closed-loop with feedback to the user) whose control action is imagined, covert, inner or internal speech, any signal type; same population as the closed-loop imagined-speech BCI table of the M09 topic, screened again for this target's window: prior = first public before 2023-06 (target bioRxiv v1, 2023-12); [concurrent] 2023-06 to 2024-06; [later] after. Excluded: offline decoders, reviews, perception or evoked-potential paradigms, attempted or overt speech control, limb motor imagery driving a speech synthesizer. Versions and repeated reports of one experiment counted once. Designs compared: (1) decoder fixed during closed-loop use; (2) decoder retrained or updated with labelled online trials between blocks, runs or sessions; (3) decoder parameters updated recursively within the online session after every new trial; and whether an adaptive and a fixed decoder were compared online in the same users.
- Used in: [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../../reviews/adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Online classification of imagined speech using functional near-infrared spectroscopy signals |  |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| Online decoding of covert speech based on the passive perception of speech | 2022 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Training a Covert Speech Brain-Computer Interface Through the Passive Perception of Speech | 2022 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| Using the Electrocorticographic Speech Network to Control a Brain-Computer Interface | 2014 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Brain-Computer Interface-Based Communication in the Completely Locked-In State | 2017 |  |

## implanted-communication-bci-chance-and-false-positives

- Table: [`implanted-communication-bci-chance-and-false-positives.csv`](implanted-communication-bci-chance-and-false-positives.csv) (6960 slot-filled, 382 pattern match, usual design in 169, 1 read in full)
- Inclusion rule: Same population as M13/wireless-implanted-speech-bci; the design compared is the floor reported for decoding or selection accuracy: a chance level or shuffled or permutation null, and a false-positive (unintended selection) rate. Boundary: full-text pattern counts with the reference list removed (upper bounds; offline classification studies count); a study counts under every design it names.
- Used in: [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../../reviews/fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/)

## indian-language-lip-reading-evaluation

- Table: [`indian-language-lip-reading-evaluation.csv`](indian-language-lip-reading-evaluation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: The M01 population (4 prior Indian-language lip-reading studies examined, first public before 2025-03, the three Kannada group reports counted once), each labelled from its data and evaluation passages by whether it states corpus size and test partition (split ratio or held-out speakers) together.
- Used in: [LIP DECODER: Converting Lip Movements to Text Using NLP and Deep Learning](../../reviews/lip-decoder-converting-lip-movements-to-text-using-nlp-and-deep-learning/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Harnessing GANs for Zero-shot Learning of New Classes in Visual Speech Recognition |  |  |
| LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures | 2025 |  |
| Visual Speech Recognition using VGG16 Convolutional Neural Network | 2021 |  |
| Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network | 2023 |  |
| LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures | 2024 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |

## inertial-glasses-commands

- Table: [`inertial-glasses-commands.csv`](inertial-glasses-commands.csv) (6960 slot-filled, 15 pattern match, usual design in 3, 2 read in full)
- Inclusion rule: Inertial sensing for silent or unvoiced command decoding. Broad ledger proximity matches are candidates, not confirmed studies. Compare single-frame sensing with jaw-proximal reference sensors.
- Used in: [Can your glasses “hear” your silently mouthed commands?](../../reviews/can-your-glasses-hear-your-silently-mouthed-commands/)

## inner-speech-versus-rest-epoch-order

- Table: [`inner-speech-versus-rest-epoch-order.csv`](inner-speech-versus-rest-epoch-order.csv) (7345 slot-filled, 5 pattern match, usual design in 4, 5 read in full)
- Inclusion rule: Same population as M06 inner-speech-versus-rest-eeg-detection. Design classified by where the non-speech epochs sit relative to the speech epochs: at a fixed place in every trial (immediately before or after the speech epoch); in separate trials presented in pseudorandom order; in separate blocks or recording periods; or as segments of continuous recordings. Boundary: studies without a stated order are unclassified.
- Used in: [Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations](../../reviews/inner-speech-marker-detection-with-eeg-and-possible-extension-to-auditory-verbal-hallucinations/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding Imagined Speech and Computer Control using Brain Waves |  |  |
| Interpreting Imagined Speech Waves with Machine Learning techniques |  |  |
| Toward asynchronous EEG-based BCI: Detecting imagined words segments in continuous EEG signals |  |  |
| Imagined Speech State Classification for Robust Brain-Computer Interface |  |  |
| Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration |  |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations | 2025 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| Single-trial classification of vowel speech imagery using common spatial patterns | 2009 |  |

## inner-speech-yes-no-class-order-and-control-site

- Table: [`inner-speech-yes-no-class-order-and-control-site.csv`](inner-speech-yes-no-class-order-and-control-site.csv) (6960 slot-filled, 7 pattern match, usual design in 3, 3 read in full)
- Inclusion rule: Decoders of inner, imagined or covert speech whose classes are the answers yes and no (thought, covertly rehearsed or repeated), any sensor, first public before 2025-07 (prior); 2025-07 to 2026-07 is [concurrent]. Versions once (a thesis chapter reproducing an article counts with the article); retracted articles are excluded. Boundary: studies whose own task is not yes or no and that only mention an earlier yes/no study, reviews, imagery tasks used as a code for yes or no (motor or spatial imagery) and datasets without a decoder are excluded. Design compared: whether the two classes are interleaved within a recording run or each recording holds one class; whether test data come from later blocks or sessions; whether a movement channel or a control recording is analysed.
- Used in: [Remote optical decoding of inner speech in Broca's area via AI-based speckle pattern analysis](../../reviews/remote-optical-decoding-of-inner-speech-in-broca-s-area-via-ai-based-speckle-pattern-analysis/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Online classification of imagined speech using functional near-infrared spectroscopy signals |  |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |

## intracortical-communication-rate-benchmark

- Table: [`intracortical-communication-rate-benchmark.csv`](intracortical-communication-rate-benchmark.csv) (6960 slot-filled, 33 pattern match, usual design in 5, 2 read in full)
- Inclusion rule: Same 33-study intracortical text-entry population as the M06 topic; the design compared is the rate metric reported for communication: achieved bitrate on a cued grid, information transfer rate (ITR), correct characters per minute (ccpm), words per minute, word error rate alongside the rate. Boundary: full-text pattern counts with the reference list removed (upper bound; definitions and related-work mentions count); a study counts under every metric it names; the target is included.
- Used in: [High performance communication by people with paralysis using an intracortical brain-computer interface](../../reviews/high-performance-communication-by-people-with-paralysis-using-an-intracortical-brain-computer-interf/)

## intracranial-electrode-wise-significance-correction

- Table: [`intracranial-electrode-wise-significance-correction.csv`](intracranial-electrode-wise-significance-correction.csv) (6960 slot-filled, 618 pattern match, usual design in 4, 4 read in full)
- Inclusion rule: Ledger pattern as for M04 (618 unique studies, all years). Population: the same 7 intracranial speech decoders first public before 2013-09. Design of interest: whether significance of decoding or tuning, tested across many electrodes, units or classes, is corrected for multiple comparisons (Bonferroni, false discovery rate) or tested per site at an uncorrected threshold. Boundary: a correction that is only discussed and then declined counts as uncorrected; versions count once.
- Used in: [Neural decoding of single vowels during covert articulation using electrocorticography](../../reviews/neural-decoding-of-single-vowels-during-covert-articulation-using-electrocorticography/)

## intracranial-imagined-speech-evaluation-and-leakage-control

- Table: [`intracranial-imagined-speech-evaluation-and-leakage-control.csv`](intracranial-imagined-speech-evaluation-and-leakage-control.csv) (6960 slot-filled, 89 pattern match, usual design in 5, 5 read in full)
- Inclusion rule: Setting (same for M04, M05, M12): human intracranial (surface ECoG, sEEG or depth, intracortical) decoders of imagined, covert, inner or internal speech. Term search of the study records: an intracranial signal term and an imagined-speech term (127 folders, 89 unique studies, all years). Every candidate has a decision: reviews, ethics papers, theses, scalp EEG, MEG and fNIRS, listening-only reconstruction, overt-only studies and analyses without a decoder excluded; attempted speech by paralysed users is not imagined speech; versions merged by title. Target first public 2022-11 (medRxiv preprint, participant 1); prior = first public before 2022-05; [concurrent] = 2022-05 to 2023-05; later after 2023-05; date-unresolved records none. Design compared: how test data are separated from training data (within-participant cross-validation over trials of one recording; overt-trained model on covert trials; online closed-loop test; held-out session or participant) and whether an articulator measurement (EMG) excludes overt leakage. Boundary: EMG counts are term counts over the included studies' text (mentions, upper bound).
- Used in: [Representation of internal speech by single neurons in human supramarginal gyrus](../../reviews/representation-of-internal-speech-by-single-neurons-in-human-supramarginal-gyrus/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| doi-10.1088-1741-2560-8-4-046028 |  |  |
| Imagined speech can be decoded from low- and cross-frequency features in perceptual space | 2021 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| doi-10.3389-fnhum.2014.00125 |  |  |
| Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic | 2013 |  |
| Neural decoding of single vowels during covert articulation using | 2014 |  |
| Neural decoding of single vowels during covert articulation using elec | 2014 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG | 2022 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Slow Firing Single Units Are Essential for Optimal Decoding of Silent Speech | 2022 |  |

## intracranial-imagined-speech-test-partition

- Table: [`intracranial-imagined-speech-test-partition.csv`](intracranial-imagined-speech-test-partition.csv) (6960 slot-filled, 89 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Same population as the M06 topic: human intracranial (ECoG, sEEG, depth, intracortical) studies that decode imagined, covert or inner speech with a trained decoder. Design of interest: how test data are separated from training data (within-participant k-fold, leave-one-out or random trial/block split; held-out session or day; held-out subject; online closed-loop test with features or decoder fixed beforehand). Boundary: attempted speech decoded from unit firing (e.g. Guenther 2009, Brumberg 2011), reviews, listening-only, scalp EEG/MEG and analyses without a decoder excluded; versions count once. Priors: first public before 2020-07 (no 2020 candidate matched).
- Used in: [Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech](../../reviews/feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech/), [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../../reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/), [Word pair classification during imagined speech using direct brain recordings](../../reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings/)

## intracranial-overt-speech-acoustic-contamination-control

- Table: [`intracranial-overt-speech-acoustic-contamination-control.csv`](intracranial-overt-speech-acoustic-contamination-control.csv) (6960 slot-filled, 618 pattern match, usual design in 20, 4 read in full)
- Inclusion rule: Same decoder population as M06 (plan setting, first public before 2020-01). Design of interest: an explicit control for overt-speech confounds in the evaluation: an audio-neural contamination test or artifact removal, decoding from a window before voice onset, or neural rather than acoustic onset alignment. Boundary: a confound named only in related work or in the reference list does not count; full-text pattern counts are mention counts; assessment studies without a decoder (Roussel et al.) are read as deciding priors but not counted as decoders; whole-wiki full-text pattern for contamination terms over any signal.
- Used in: [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../../reviews/decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/), [Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus](../../reviews/decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus/), [Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses](../../reviews/moving-beyond-the-motor-cortex-a-brain-wide-evaluation-of-target-locations-for-intracranial-speech-n/), [Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network](../../reviews/speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro/), [Speech decoding using cortical and subcortical electrophysiological signals](../../reviews/speech-decoding-using-cortical-and-subcortical-electrophysiological-signals/), [Speech Envelope Reconstruction From Stereo EEG in a Speech Production Task](../../reviews/speech-envelope-reconstruction-from-stereo-eeg-in-a-speech-production-task/), [Towards Closed-Loop Speech Synthesis From Stereotactic EEG: A Unit Selection Approach](../../reviews/towards-closed-loop-speech-synthesis-from-stereotactic-eeg-a-unit-selection-approach/)

## intracranial-sentence-test-unit-boundaries

- Table: [`intracranial-sentence-test-unit-boundaries.csv`](intracranial-sentence-test-unit-boundaries.csv) (6960 slot-filled, 618 pattern match, usual design in 7, 8 read in full)
- Inclusion rule: Human intracranial (ECoG, sEEG, depth or intracortical) decoders that output a multi-word or multi-character sequence (sentence or phrase, open or closed set) from produced or attempted speech, first public before 2023-05 (target first public 2023-11; [concurrent] 2023-05 to 2024-05). Boundary: isolated-unit or single-word classifiers (including word reconstruction from phoneme classifiers), synthesis-only and perception-only decoders, reviews, datasets and non-speech BCIs (handwriting, typing, cursor) are excluded; versions and repeated reports of one experiment count once; target versions excluded. Design compared: how the test-time sequence is delimited: unit-level (word or syllable) boundaries taken from audio or annotations, sentence-level start and end only, a neural speech or attempt detector, or continuous alignment-free decoding (CTC or Viterbi).
- Used in: [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../../reviews/acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Continuous Speech Recognition from ECoG |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2023 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Machine translation of cortical activity to text with an encoder-decoder framework | 2020 |  |
| Machine translation of cortical activity to text with an encoder-decoder framework | 2020 |  |

## intracranial-speech-test-partition

- Table: [`intracranial-speech-test-partition.csv`](intracranial-speech-test-partition.csv) (6960 slot-filled, 618 pattern match, usual design in 132, 2 read in full)
- Inclusion rule: Speech or language decoding studies from intracranial recordings (sEEG, ECoG, intracortical arrays) whose ledger text names the signal and a speech unit; the design of interest is how test data are separated from training data: random trial split, k-fold cross-validation, held-out session or day, or held-out subject. Boundary: the ledger pattern also admits reviews, listening studies and non-intracranial papers that mention intracranial work, so counts are upper bounds; versions of one study count once.
- Used in: [A neural speech decoding framework leveraging deep learning and speech synthesis](../../reviews/a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/), [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../../reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/), [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../../reviews/decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/), [Decoding spoken words using local field potentials recorded from the cortical surface](../../reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/), [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../../reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/), [Direct classification of all American English phonemes using signals from functional speech motor cortex](../../reviews/direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co/), [High-resolution neural recordings improve the accuracy of speech decoding](../../reviews/high-resolution-neural-recordings-improve-the-accuracy-of-speech-decoding/), [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../../reviews/neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/), [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../../reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/), [Structured neuronal encoding and decoding of human speech features](../../reviews/structured-neuronal-encoding-and-decoding-of-human-speech-features/), [Towards Unified Neural Decoding with Brain Functional Network Modeling](../../reviews/towards-unified-neural-decoding-with-brain-functional-network-modeling/), [Transformer-based neural speech decoding from surface and depth electrode signals](../../reviews/transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals/)

## kara-one-imagined-speech-cross-subject-test

- Table: [`kara-one-imagined-speech-cross-subject-test.csv`](kara-one-imagined-speech-cross-subject-test.csv) (6960 slot-filled, 16 pattern match, usual design in 6, 5 read in full)
- Inclusion rule: Decoders that report classification of imagined speech from the KARA ONE EEG corpus (Zhao and Rudzicz 2015), any class subset. Boundary: reviews, dataset papers, studies that only cite KARA ONE or decode other corpora, overt-only analyses and neurophysiology without a decoder are excluded; versions of one study are merged by title; the target reference list is screened by the same rule, also when the collection has no source text. Design compared: whether accuracy is reported on subjects absent from training, and whether that result covers all 11 prompts.
- Used in: [CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition](../../reviews/cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition/), [MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding](../../reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts |  |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| Decoding Imagined Speech using Wavelet Features and Deep Neural Networks |  |  |
| Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets | 2020 |  |
| Interpreting Imagined Speech Waves with Machine Learning techniques |  |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| MultiDiffNet: A Unified Diffusion Framework for Generalizable Brain Decoding | 2025 |  |
| Progressive transfer learning Unifies Multi-Corpus EEG for robust and scalable Imagined-Speech decoding |  |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition | 2025 |  |
| Researching The Viability of Speech Imagery as a BCI Paradigm | 2026 |  |
| EEG-based imagined speech analysis using functional connectivity | 2026 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition | 2025 |  |
| DiagPat: An Explainable Language Detection Model Using EEG Signals | 2026 |  |
| CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition | 2022 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |

## kumar-envisioned-speech-eeg-evaluation-protocol

- Table: [`kumar-envisioned-speech-eeg-evaluation-protocol.csv`](kumar-envisioned-speech-eeg-evaluation-protocol.csv) (6960 slot-filled, 4 pattern match, usual design in 2, 5 read in full)
- Inclusion rule: Decoders evaluated on the Kumar et al. envisioned-speech EEG recordings (23 participants, 14-channel Emotiv EPOC+, ten characters, ten digits and ten everyday objects), at any class granularity; design compared: test data from subjects held out of training (leave-one-subject-out, subject-wise folds, fixed held-out subjects) versus a pooled split; calibration on the test subject recorded separately. Boundary: reviews, papers that only cite the dataset, and other envisioned-speech corpora (Arabic characters and words) excluded; versions merged by title; works the target cites that are absent from the collection listed by name with no design count.
- Used in: [Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG](../../reviews/decoding-imagined-speech-a-strictly-subject-independent-approach-using-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Analysis of EEG frequency bands for Envisioned Speech Recognition | 2022 |  |
| A Transparent Baseline for Subject-Independent Imagined Speech EEG Decoding | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG |  |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| Speech Decoding from EEG Signals | 2025 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2025 |  |

## kumar-envisioned-speech-eeg-test-partition

- Table: [`kumar-envisioned-speech-eeg-test-partition.csv`](kumar-envisioned-speech-eeg-test-partition.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Same population as the M06 topic (decoders on the Kumar et al. 2018 envisioned-speech EEG recordings, prior before 2025-10). Design compared: the unit that separates test from training data: windows of the same 10 s recording on both sides; whole recordings held out; or held-out subjects with no data of the test subject in training or calibration. Boundary: a split stated only as a percentage of "the data" after windowing, with no unit, is counted as unit not stated.
- Used in: [Analysis of EEG frequency bands for Envisioned Speech Recognition](../../reviews/analysis-of-eeg-frequency-bands-for-envisioned-speech-recognition/), [EEG imagined speech neuro-signal preprocessing and deep learning classification](../../reviews/eeg-imagined-speech-neuro-signal-preprocessing-and-deep-learning-classification/), [Speech decoding from EEG signals](../../reviews/speech-decoding-from-eeg-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Analysis of EEG frequency bands for Envisioned Speech Recognition | 2022 |  |
| A Transparent Baseline for Subject-Independent Imagined Speech EEG Decoding | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG |  |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| Speech Decoding from EEG Signals | 2025 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2025 |  |
| Envisioned speech recognition using EEG sensors (Kumar et al., Pers. Ubiquit. Comput. 2018) | 2018 |  |
| ThoughtViz (Tirupattur et al., ACM Multimedia 2018) | 2018 |  |
| Deep spatio-temporal model for EEG-based imagined speech recognition (Kumar and Scheme, ICASSP 2021) | 2021 |  |
| Thinking is like processing a sequence of spatial and temporal words (Gallo and Corchs, IJCNN 2024; NetTraST) | 2024 |  |
| Universal EEG encoder for learning diverse intelligent tasks (Jolly et al., BigMM 2019) | 2019 |  |

## laryngectomy-participant-silent-speech-evaluation

- Table: [`laryngectomy-participant-silent-speech-evaluation.csv`](laryngectomy-participant-silent-speech-evaluation.csv) (6960 slot-filled, 49 pattern match, usual design in 35, 38 read in full)
- Inclusion rule: Non-acoustic speech decoders (recognition, classification or synthesis) whose full text names laryngectomy as an intended user, classified by whether people with a laryngectomy are tested; every wiki source text containing "laryngect" is dispositioned; acoustic aids (electrolarynx, NAM or body-conducted microphones), lip-video-only systems, sEMG pitch control of an electrolarynx, text-to-speech, reviews and measurement-only studies excluded.
- Used in: [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../../reviews/a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/), [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../../reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/), [Investigating Speech Reconstruction for Laryngectomees for Silent Speech Interfaces](../../reviews/investigating-speech-reconstruction-for-laryngectomees-for-silent-speech-interfaces/), [Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy](../../reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy/), [Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network](../../reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm/)

## letter-lipreading-test-split

- Table: [`letter-lipreading-test-split.csv`](letter-lipreading-test-split.csv) (6960 slot-filled, 53 pattern match, usual design in 17, 4 read in full)
- Inclusion rule: Isolated-letter lip-reading decoders (video input, visual-only or audio-visual, one letter class per clip) reporting a letter-recognition result, merged by real title; candidates are records whose title, component text or main text (reference list removed) names AVLetters / AVLetters2, alphabet or letter lip reading, plus every letter decoder the target cites. Excluded: surveys, corpora without a letter result, related-work mentions, sentence-level systems with character targets, non-video sensors. Dates: target first public 2026-06-14; prior before 2025-12-14, [concurrent] to 2026-12-14.
- Used in: [Lip reading systems for Urdu alphabets in diverse environments](../../reviews/lip-reading-systems-for-urdu-alphabets-in-diverse-environments/), [Lip Reading Using Convolutional Neural Networks with and without Pre-Trained Models](../../reviews/lip-reading-using-convolutional-neural-networks-with-and-without-data-augmentation/), [Unsupervised Clustering and Ensemble Learning for Classifying Lip Articulation in Fingerspelling](../../reviews/unsupervised-clustering-and-ensemble-learning-for-classifying-lip-articulation-in-fingerspelling/)

| Paper | Year | Evidence |
| --- | --- | --- |
| isca-matthews96_icslp |  |  |
| isca-matthews98_avsp |  |  |
| isca-lucey01_eurospeech |  |  |
| isca-cox08_avsp |  |  |
| w2076462394-ngiamavsr |  |  |
| isca-bear15b_avsp |  |  |
| doi-10.1109-icassp.2016.7472088 |  |  |
| arxiv-1601.05861 |  |  |
| arxiv-1710.01288 |  |  |
| arxiv-1710.01093 |  |  |
| arxiv-1709.00572 |  |  |
| arxiv-1805.02934 |  |  |
| arxiv-1805.02948 |  |  |
| arxiv-1810.03414 |  |  |
| w2812118123-iasiss |  |  |
| arxiv-1904.01954 |  |  |
| w2944749979-turkishcnn |  |  |
| w3082193865-hahncnn |  |  |
| w3197091557-microcontent |  |  |
| doi-10.23939-mmc2025.01.090 |  |  |
| pmc-12196818-lipfinger |  |  |
| t:george2014lipmotion |  |  |
| t:cruz2018filipino |  |  |
| t:aljohani2023aqand |  |  |
| bguir-2026-makarvsr |  |  |

## lip-command-recognition-test-split

- Table: [`lip-command-recognition-test-split.csv`](lip-command-recognition-test-split.csv) (6960 slot-filled, 402 pattern match, usual design in 163, 2 read in full)
- Inclusion rule: Camera-based lip-reading or silent-speech studies whose ledger names word, phrase or command classification (closed lexicon); the design compared is how test data are separated from enrollment or training data (speaker-disjoint, within-speaker, session- or condition-disjoint) and whether chance level is reported. Boundary: a study counts under every split its full text (reference list removed) names (upper bound); human lipreading perception studies are pattern hits only; versions count once.
- Used in: [LipLearner: Customizable Silent Speech Interactions on Mobile Devices](../../reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices/)

## lip-motion-authentication-impostor-test

- Table: [`lip-motion-authentication-impostor-test.csv`](lip-motion-authentication-impostor-test.csv) (6960 slot-filled, 26 pattern match, usual design in 4, 5 read in full)
- Inclusion rule: Systems that authenticate a person from lip or mouth motion (camera, ultrasonic or acoustic sensing; silent or voiced), first public before 2019-09 (prior to the target, first public 2020-03; [concurrent] 2019-09 to 2020-09), from the collection and from the decoders the target cites; each labelled by whether it reports an impostor or attack trial (false acceptance, equal error rate, or verification accuracy over impostors) or only recognition of the password content. Boundary: audio-visual voice biometrics and synchrony liveness checks where the voice carries the decision, murmur, articulograph or EEG speaker identification, mouth-motion stability analyses without an accept or reject decision, separation and recognition systems without authentication, and datasets without a decoder are excluded.
- Used in: [A Silent Password Recognition Framework Based on Lip Analysis](../../reviews/a-silent-password-recognition-framework-based-on-lip-analysis/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Visual Passwords Using Automatic Lip Reading (IJSBAR 2014) |  |  |
| Three-Dimensional Lip Motion Network for Text-Independent Speaker Recognition | 2021 |  |
| AuthNet: A Deep Learning based Authentication Mechanism using Temporal Facial Feature Movements |  |  |
| Deep Learning-based Spatio Temporal Facial Feature Visual Speech Recognition |  |  |
| NeuroLip: An Event-driven Spatiotemporal Learning Framework for Cross-Scene Lip-Motion-based Visual Speaker Recognition | 2026 |  |
| isca-dean08_interspeech |  |  |
| Static and dynamic lip feature analysis for speaker verification | 2008 |  |
| ext:liu2014lippassword |  |  |
| ext:tan2018silentkey |  |  |
| ext:lu2019lippass |  |  |
| ext:rabaneda2018 |  |  |
| ext:shubhangi2017 |  |  |

## lipreading-feature-comparison-protocol

- Table: [`lipreading-feature-comparison-protocol.csv`](lipreading-feature-comparison-protocol.csv) (7345 slot-filled, 975 pattern match, usual design in 3, 0 read in full)
- Inclusion rule: The same population of 138 earlier lip-reading decoders, labelled by whether the study's own experiment compares two or more visual feature types inside one recognizer on one training and test split. Boundary: comparisons that set the study's numbers beside other papers' results do not count; comparisons only cited in related work do not count. Keyword matches for a feature comparison (33 of 138) are an upper bound; the three studies named are checked.
- Used in: [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../../reviews/a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/), [Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition](../../reviews/recognition-of-isolated-words-using-zernike-and-mfcc-features-for-audio-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip Localization and Viseme Classification for Visual Speech Recognition (ALiFE) |  |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Visual Passwords Using Automatic Lip Reading (IJSBAR 2014) |  |  |
| Visual Words for Automatic Lip-Reading (PhD thesis, 204pp) |  |  |
| Definition of Visual Speech Element and Research on a Method of Extracting Feature Vector for Korean Lip-Reading |  |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition |  |  |
| Video-Based Action Recognition Using Rate-Invariant Analysis of Covariance Trajectories |  |  |
| Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition |  |  |
| Lipreading with Long Short-Term Memory (ICASSP 2016) |  |  |
| Resolution limits on visual speech recognition (Bear ISVC 2015) |  |  |
| Some observations on computer lip-reading: moving from the dream to the reality (Bear SPIE) |  |  |
| Which phoneme-to-viseme maps best improve visual-only computer lip-reading? (Bear 2014) |  |  |
| Speaker-independent machine lip-reading with speaker-dependent viseme classifiers (FAAVSP 2015) |  |  |
| Finding phonemes: improving machine lip-reading (FAAVSP) |  |  |
| A Diffusion Network Approach to Visual Speech Recognition | 1999 |  |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface | 2011 |  |
| An Investigation Into Features For Multi-View Lipreading | 2010 |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition | 2009 |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions | 2014 |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition | 2009 |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing | 2011 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Phoneme-to-Viseme Mapping for Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Automatic Visual Speech Recognition | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines | 2015 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition | 2013 |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| Viseme Comparison Based on Phonetic Cues for Varying Speech Accents |  |  |
| isca-chaloupka04-interspeech |  |  |
| A multiple deformable template approach for visual speech recognition |  |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| Development and Testing of New Combined Visual Speech Parameterization | 2007 |  |
| isca-cox08_avsp |  |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Lip-reading based on a fully automatic statistical model |  |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| See me, hear me: integrating automatic speech recognition and lip-reading |  |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| Towards robust lipreading |  |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| isca-hilder09_avsp |  |  |
| isca-howell13_avsp |  |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| isca-hueber08_interspeech |  |  |
| isca-hueber08b_interspeech |  |  |
| Visual front-end wars: Viola-Jones vs Fourier Lucas-Kanade | 2013 |  |
| Cross database training of audio-visual hidden Markov models for phone recognition | 2015 |  |
| Incorporating visual information for spoken term detection | 2015 |  |
| isca-karpov10 |  |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment | 2014 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Problems associated with current area-based visual speech feature extraction techniques | 2005 |  |
| Improved speech reading through a free-parts representation | 2005 |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| Continuous Pose-Invariant Lipreading | 2008 |  |
| Patch-based analysis of visual speech from multiple views | 2008 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Speech recognition using motion based lipreading | 2004 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| isca-matthews98_avsp |  |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| isca-newman10_avsp |  |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| Lipreading using Convolutional Neural Network | 2014 |  |
| isca-pachoud09_avsp |  |  |
| Detection of specific mispronunciations using audiovisual features | 2010 |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| isca-saitoh10_avsp |  |  |
| Development of communication support system using lip reading | 2011 |  |
| Mutual information based visual feature selection for lipreading | 2004 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech | 2014 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Lip-reading of Japanese Vowels Using Neural Networks |  |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| Using Aerial and Geometric Features in Automatic Lip-reading |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| Consonant confusion structure based on machine classification of visual features in continuous speech | 2005 |  |
| Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition | 2010 |  |
| Automatic Lipreading in the Dutch Language | 2003 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Visual Speech Recognition using Histogram of Oriented Displacements | 2015 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| Multistream Articulatory Feature-Based Models for Visual Speech Recognition | 2009 |  |
| Dictionary-Based Lip Reading Classification | 2006 |  |
| Lip Location Normalized Training for Visual Speech Recognition | 2000 |  |
| Multimodal Deep Learning | 2011 |  |
| Audio-visual speech recognition using deep learning |  |  |
| Automatic Computer Lip-Reading using Fuzzy Set Theory |  |  |
| Audio-Visual Speech Fragment Decoding |  |  |
| Voicing classification of visual speech using convolutional neural networks |  |  |
| Is color information really useful for lip-reading? (or what is lost when color is not used) |  |  |
| Effects of Image Distortions on Audio-Visual Speech Recognition |  |  |
| Correcting Korean Vowel Speech Recognition Errors with Limited Lip Features |  |  |
| Improving Audio-Visual Speech Recognition with an Infrared Headset |  |  |
| Discriminatively Trained Features Using fMPE for Multi-Stream Audio-Visual Speech Recognition |  |  |
| Improving Visual Features for Lip-reading |  |  |
| Speechreading using shape and intensity information |  |  |
| Scattering vs. Discrete Cosine Transform Features in Visual Speech Processing |  |  |
| Feature Based Representation for Audio-Visual Speech Recognition |  |  |
| Automatic speechreading of impaired speech |  |  |
| Exploiting lower face symmetry in appearance-based automatic speechreading |  |  |
| Efficient Face Model for Lip Reading |  |  |
| Visual Feature Analysis for Automatic Speechreading |  |  |
| Improvement of Lipreading Performance Using Discriminative Feature and Speaker Adaptation |  |  |
| Audio-Visual Speech Recognition in the Presence of a Competing Speaker |  |  |
| A System for Automatic Lip Reading |  |  |
| A System for Audio-Visual Speech Recognition |  |  |
| Evaluation of Real-time Audio-Visual Speech Recognition |  |  |
| Audio-visual interaction in sparse representation features for noise robust audio-visual speech recognition |  |  |
| Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs |  |  |
| Audio-Visual Speech Recognition System for a Robot |  |  |
| Lipreading with local spatiotemporal descriptors |  |  |
| A lip reading method based on 3-D DCT and 3-D HMM |  |  |
| Learning sequential patterns for lipreading |  |  |
| A segment-based audio-visual speech recognizer: data collection, development, and initial experiments |  |  |
| Disproving visemes as the basic visual unit of speech (PhD thesis) |  |  |
| Comparison of low- and high-level visual features for audio-visual continuous automatic speech recognition |  |  |
| Comparing visual features for lipreading |  |  |
| Visual speech recognition using motion features and hidden markov models |  |  |
| Multi-pose lipreading and audio-visual speech recognition |  |  |
| Articulatory feature-based methods for acoustic and audio-visual speech recognition (JHU workshop) |  |  |

## lipreading-speaker-dependence-protocol

- Table: [`lipreading-speaker-dependence-protocol.csv`](lipreading-speaker-dependence-protocol.csv) (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)
- Inclusion rule: Same lip-reading population as M06, classified by the evaluation partition the full text names (speaker-dependent / same or seen speakers, versus speaker-independent / unseen or held-out speakers) and by whether it reports a standard deviation, confidence interval or significance test. Boundary: a study counts under every partition its text names, related-work mentions included (upper bound); versions count once; dated against 2016-01.
- Used in: [A Diffusion Network Approach to Visual Speech Recognition](../../reviews/a-diffusion-network-approach-to-visual-speech-recognition/), [Comparing Phonemes and Visemes with DNN-based Lipreading](../../reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading/), [Deep Complementary Bottleneck Features for Visual Speech Recognition](../../reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition/), [Exploring ROI size in deep learning based lipreading](../../reviews/exploring-roi-size-in-deep-learning-based-lipreading/), [Improving Speaker-Independent Lipreading with Domain-Adversarial Training](../../reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training/), [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../../reviews/lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/), [Lipreading using Convolutional Neural Network](../../reviews/lipreading-using-convolutional-neural-network/), [Lipreading with Long Short-Term Memory](../../reviews/lipreading-with-long-short-term-memory/), [Phoneme-to-Viseme Mapping for Visual Speech Recognition](../../reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition/), [Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition](../../reviews/prompt-tuning-of-deep-neural-networks-for-speaker-adaptive-visual-speech-recognition/), [Resolution limits on visual speech recognition](../../reviews/resolution-limits-on-visual-speech-recognition/), [Speaker-adaptive Lip Reading with User-dependent Padding](../../reviews/speaker-adaptive-lip-reading-with-user-dependent-padding/), [Speaker-independent machine lip-reading with speaker-dependent viseme classifiers](../../reviews/speaker-independent-machine-lip-reading-with-speaker-dependent-viseme-classifiers/), [The challenge of multispeaker lip-reading](../../reviews/the-challenge-of-multispeaker-lip-reading/)

## listened-speech-noninvasive-decoder-test-controls

- Table: [`listened-speech-noninvasive-decoder-test-controls.csv`](listened-speech-noninvasive-decoder-test-controls.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders of listened (heard) speech from non-invasive recordings (scalp EEG or MEG) whose output is generated language (a word, character or phoneme sequence, including sentence text) or acoustic speech (mel spectrogram, MFCC, waveform). Boundary: closed-set classification or retrieval of heard items, envelope-only reconstruction, auditory attention and match-mismatch tasks, reading, production or imagery tasks, intracranial and fMRI recordings, datasets without a decoder, reviews and neurophysiology studies are excluded; versions and further reports of one study are merged; works the target cites are screened by the same rule, including those with no source text in the collection. One population for M02, M08 and M12. Design compared: how test outputs are produced (with or without reference tokens) and whether an input null or noise control is reported.
- Used in: [Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction](../../reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction/), [Toward Fully-End-to-End Listened Speech Decoding from EEG Signals](../../reviews/toward-fully-end-to-end-listened-speech-decoding-from-eeg-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| EEG-to-words/sentences decoding: AugVAE-EEG pipeline with EMG-adapted transformer | 2025 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals | 2025 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors | 2026 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors | 2026 |  |
| Beyond Parallel Tracking: Interactive Multi-Feature Fusion Drives Semantic Reconstruction from Non-invasive Brain Recordings |  |  |
| Beyond Parallel Tracking: Interactive Multi-Feature Fusion Drives Semantic Reconstruction from Non-invasive Brain Recordings | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding |  |  |
| Integrating Language Models into Listened and Imagined Speech Decoding from MEG | 2026 |  |
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG | 2026 |  |
| HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction | 2026 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| ConvConcatNet: a deep convolutional neural network to reconstruct mel spectrogram from the EEG | 2024 |  |
| Cross-attention-guided WaveNet for mel spectrogram reconstruction in the ICASSP 2024 auditory EEG challenge | 2024 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |

## listened-speech-noninvasive-text-decoding-brain-free-control

- Table: [`listened-speech-noninvasive-text-decoding-brain-free-control.csv`](listened-speech-noninvasive-text-decoding-brain-free-control.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders of listened (heard) speech from non-invasive recordings (scalp EEG or MEG) whose output is generated language (a word, character or phoneme sequence, including sentence text) or acoustic speech. Boundary: closed-set classification or retrieval of heard items, envelope-only reconstruction, auditory attention and match-mismatch tasks, reading, production, silent or imagined speech, intracranial and fMRI recordings, datasets without a decoder, reviews and neurophysiology studies are excluded; versions and further reports of one study are merged; works the target cites are screened by the same rule; candidates with an empty index year are dated from their first public version. Design compared: whether a brain-free control (noise or shuffled input through the trained system, or the language model alone) is reported for the language output. prior = first public before 2025-12; [concurrent] 2025-12 to 2026-12 (target first public 2026-06, Research Square v1, 11 June 2026); [later] after 2026-12
- Used in: [Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG](../../reviews/non-invasive-brain-to-text-bcis-phoneme-level-sentence-reconstruction-from-meg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| EEG-to-words/sentences decoding: AugVAE-EEG pipeline with EMG-adapted transformer | 2025 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| arxiv-2501.04844 |  |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals | 2025 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors | 2026 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors | 2026 |  |
| Beyond Parallel Tracking: Interactive Multi-Feature Fusion Drives Semantic Reconstruction from Non-invasive Brain Recordings |  |  |
| Beyond Parallel Tracking: Interactive Multi-Feature Fusion Drives Semantic Reconstruction from Non-invasive Brain Recordings | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding |  |  |
| Integrating Language Models into Listened and Imagined Speech Decoding from MEG | 2026 |  |
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction | 2026 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| ConvConcatNet: a deep convolutional neural network to reconstruct mel spectrogram from the EEG | 2024 |  |
| Cross-attention-guided WaveNet for mel spectrogram reconstruction in the ICASSP 2024 auditory EEG challenge | 2024 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |

## listened-speech-text-generation-test-controls

- Table: [`listened-speech-text-generation-test-controls.csv`](listened-speech-text-generation-test-controls.csv) (7345 slot-filled, 95 pattern match, usual design in 2, 7 read in full)
- Inclusion rule: Decoders of listened (heard) speech from non-invasive recordings (scalp EEG or MEG) whose output is generated language (a word, character or phoneme sequence, including sentence text) or acoustic speech. Boundary: closed-set classification or retrieval of heard items, envelope-only reconstruction, auditory attention and match-mismatch tasks, reading, production, silent or imagined speech, intracranial and fMRI recordings, datasets without a decoder, re-evaluations without a new decoder, reviews and neurophysiology studies are excluded; versions and further reports of one study are merged by title; works the target cites are screened by the same rule, also without source text; candidates with an empty catalogue year are dated from their first public version. prior = first public before 2023-12; [concurrent] 2023-12 to 2024-12 (target arXiv v1, 3 Jun 2024); [later] after 2024-12.
- Used in: [MAD: Multi-Alignment MEG-to-Text Decoding](../../reviews/mad-multi-alignment-meg-to-text-decoding/), [Semantic reconstruction of continuous language from MEG signals](../../reviews/semantic-reconstruction-of-continuous-language-from-meg-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| EEG-to-words/sentences decoding: AugVAE-EEG pipeline with EMG-adapted transformer | 2025 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| arxiv-2501.04844 |  |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals | 2025 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors | 2026 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors | 2026 |  |
| Beyond Parallel Tracking: Interactive Multi-Feature Fusion Drives Semantic Reconstruction from Non-invasive Brain Recordings |  |  |
| Beyond Parallel Tracking: Interactive Multi-Feature Fusion Drives Semantic Reconstruction from Non-invasive Brain Recordings | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding |  |  |
| Integrating Language Models into Listened and Imagined Speech Decoding from MEG | 2026 |  |
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG | 2026 |  |
| HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction | 2026 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| ConvConcatNet: a deep convolutional neural network to reconstruct mel spectrogram from the EEG | 2024 |  |
| Cross-attention-guided WaveNet for mel spectrogram reconstruction in the ICASSP 2024 auditory EEG challenge | 2024 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |

## listener-intelligibility-test

- Table: [`listener-intelligibility-test.csv`](listener-intelligibility-test.csv) (6960 slot-filled, 37 pattern match, usual design in 15, 5 read in full)
- Inclusion rule: Include studies that evaluate speech synthesized from non-acoustic signals (neural activity, EMG, articulatory measurements such as EMA or PMA, ultrasound, mouth video) with an intelligibility test in which human listeners transcribe it or identify words or sentences from a set of choices, and report accuracy, WER or similar. Boundary: exclude those with only naturalness, preference or MOS ratings. Exclude conversion from acoustic input (whisper, NAM microphone, esophageal speech, etc.). Exclude synthesis from text and stimulus sounds for perception experiments. Exclude those that evaluate synthesized speech only with automatic speech recognition. Exclude matches in reviews or citations only. Count different versions of the same study as one item.
- Used in: [A high-performance neuroprosthesis for speech decoding and avatar control](../../reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/), [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../../reviews/a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/), [An instantaneous voice-synthesis neuroprosthesis](../../reviews/an-instantaneous-voice-synthesis-neuroprosthesis/), [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../../reviews/brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/), [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../../reviews/brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/), [Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips](../../reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l/), [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../../reviews/ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/), [EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals](../../reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals/), [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../../reviews/generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/), [Online speech synthesis using a chronically implanted brain–computer interface in an individual with ALS](../../reviews/online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with/), [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../../reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/), [Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language](../../reviews/sequence-to-sequence-voice-reconstruction-for-silent-speech-in-a-tonal-language/), [Speech synthesis from neural decoding of spoken sentences](../../reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences/), [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../../reviews/ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/), [Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder](../../reviews/ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Vid2speech: Speech Reconstruction from Silent Video (CVPR 2017) |  | § (Human listening study) |
| Lip2AudSpec: Speech reconstruction from silent lip movements video |  | §4.3.4 |
| Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis |  | Abstract |
| Digital Voicing of Silent Speech |  | §1 |
| An Improved Model for Voicing Silent Speech |  | § (matched passage) |
| Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework | 2022 | § (matched passage) |
| FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis | 2022 | § (matched passage) |
| Deep Speech Synthesis from Articulatory Representations |  | § (matched passage) |
| emg2speech: synthesizing speech from electromyography using self-supervised speech models | 2026 | § (matched passage) |
| Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis | 2020 | Abstract |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 | Methods (matched passage) |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 | § (Perceptual evaluation) |
| A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy | 2018 | § (matched passage) |
| doi-10.1038-s41586-019-1119-1 |  | Results「Synthesis performance」, Methods「Intelligibility Assessment」 |
| doi-10.1038-s41586-025-09127-3 |  | Methods (matched passage) |
| A neural architecture for imagined and overt speech motor dynamics | 2026 | Methods (matched passage) |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 | Caption of the subjective-evaluation figure |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 | Ledger |
| doi-10.1109-taslp-2017-2757263 | 2017 | Abstract |
| Generating Intelligible Audio Speech from Visual Speech | 2017 | §VI |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 | Ledger |
| Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces | 2016 | Abstract |
| Digital Voicing of Silent Speech |  | §1 |
| An Improved Model for Voicing Silent Speech |  | § (matched passage) |
| Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications | 2014 | Ledger |
| Reconstructing intelligible audio speech from visual speech features | 2015 | §1 |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 | Methods「Listening Tests」 |
| Robust articulatory speech synthesis using deep neural networks for BCI applications | 2014 | Ledger |
| Reconstructing intelligible audio speech from visual speech features | 2015 | §1 |
| Reconstructing intelligible audio speech from visual speech features | 2015 | §1 |
| isca-taguchi18_interspeech |  | Ledger |
| Hush-Hush Speak: Speech Reconstruction Using Silent Videos | 2019 | § (Human evaluation) |
| Hush-Hush Speak: Speech Reconstruction Using Silent Videos |  | § (Human evaluation) |
| A neural architecture for imagined and overt speech motor dynamics | 2026 | Methods (matched passage) |
| A neural architecture for imagined and overt speech motor dynamics | 2026 | Methods (matched passage) |
| Decoding and synthesizing tonal language speech from brain activity | 2023 | Ledger |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 | Ledger |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 | Methods (matched passage) |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 | Methods (matched passage) |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 | Methods (matched passage) |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2025 | Methods (matched passage) |
| High-Resolution, Non-Invasive Imaging of Upper Vocal Tract Articulators Compatible | 2016 | Abstract (matched passage) |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 | Methods「Listening Tests」 |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 | Methods「Listening Tests」 |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 | Ledger |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 | Ledger |
| Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips | 2010 |  |

## lrs2-visual-only-sentence-evaluation

- Table: [`lrs2-visual-only-sentence-evaluation.csv`](lrs2-visual-only-sentence-evaluation.csv) (6960 slot-filled, 127 pattern match, usual design in 4, 7 read in full)
- Inclusion rule: Studies that report visual-only (lip-reading) CER or WER on the LRS2 test set, any training regime. Boundary: audio-only and audio-visual rows, keyword spotting and corpus papers are excluded on reading; versions count once. For this review: target-time counts (prior before 2019-05, [concurrent] 2019-05 to 2020-05) of run-to-run spread reporting (seeds, repeated runs, standard deviation, intervals), hits read.
- Used in: [AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition](../../reviews/alignvsr-audio-visual-cross-modal-alignment-for-visual-speech-recognition/), [An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading](../../reviews/an-effective-conversion-of-visemes-to-words-for-high-performance-automatic-lipreading/), [Deep Lip Reading: a comparison of models and an online application](../../reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application/), [GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition](../../reviews/glip-a-global-local-integrated-progressive-framework-for-robust-visual-speech-recognition/), [Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers](../../reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers/), [Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading](../../reviews/learning-from-the-master-distilling-cross-modal-advanced-knowledge-for-lip-reading/), [Lip Reading Sentences Using Deep Learning With Only Visual Cues](../../reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues/), [Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction](../../reviews/phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction/), [Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading](../../reviews/spatio-temporal-fusion-based-convolutional-sequence-learning-for-lip-reading/)

## lrs3-visual-only-wer

- Table: [`lrs3-visual-only-wer.csv`](lrs3-visual-only-wer.csv) (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)
- Inclusion rule: Include studies that report word error rate of visual-only (lip-reading) recognition on the LRS3 test set, any training regime. Boundary: exclude audio-only and audio-visual WER rows, LRS2/LRW/GRID-only results, and numbers quoted from other papers without new training; count versions of one study once.
- Used in: [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../../reviews/akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/), [ASR is all you need: cross-modal distillation for lip reading](../../reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading/), [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../../reviews/audio-visual-speech-recognition-is-worth-32x32x8-voxels/), [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../../reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels/), [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../../reviews/av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/), [Conformers are All You Need for Visual Speech Recognition](../../reviews/conformers-are-all-you-need-for-visual-speech-recognition/), [E-commerce video & content understanding via vision: a comprehensive study on lip reading and visual speech recognition for enhanced shopping experience](../../reviews/e-commerce-video-content-understanding-via-vision-a-comprehensive-study-on-lip-reading-and-visual-sp/), [Jointly Learning Visual and Auditory Speech Representations from Raw Data](../../reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data/), [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../../reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/), [MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition](../../reviews/mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation/), [MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning](../../reviews/multiavsr-robust-speech-recognition-via-supervised-multi-task-audio-visual-learning/), [Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition](../../reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition/), [Speech Recognition Models are Strong Lip-readers](../../reviews/speech-recognition-models-are-strong-lip-readers/), [SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization](../../reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat/), [SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision](../../reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision/), [Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video](../../reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video/), [Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs](../../reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs/), [VALLR: Visual ASR Language Model for Lip Reading](../../reviews/vallr-visual-asr-language-model-for-lip-reading/), [Visual Speech Recognition for Multiple Languages in the Wild](../../reviews/visual-speech-recognition-for-multiple-languages-in-the-wild/)

## lrw-word-accuracy

- Table: [`lrw-word-accuracy.csv`](lrw-word-accuracy.csv) (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)
- Inclusion rule: Visual-only word-level lip reading evaluated on the English LRW benchmark (500 words, BBC clips) with top-1 accuracy on its test set. Boundary: LRW-1000 / CAS-VSR-W1k and other-language LRW variants are excluded; audio-visual results count only when a visual-only figure is also reported; results that feed word-boundary indicators to the model are kept but labelled; versions of one study count once.
- Used in: [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../../reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/), [Combining Residual Networks with LSTMs for Lipreading](../../reviews/combining-residual-networks-with-lstms-for-lipreading/), [Deformation Flow Based Two-Stream Network for Lip Reading](../../reviews/deformation-flow-based-two-stream-network-for-lip-reading/), [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../../reviews/distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/), [Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource](../../reviews/landmark-guided-visual-feature-extractor-for-visual-speech-recognition-with-limited-resource/), [Learn an Effective Lip Reading Model without Pains](../../reviews/learn-an-effective-lip-reading-model-without-pains/), [Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition](../../reviews/learning-contextually-fused-audio-visual-representations-for-audio-visual-speech-recognition/), [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../../reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/), [Lip-reading with Densely Connected Temporal Convolutional Networks](../../reviews/lip-reading-with-densely-connected-temporal-convolutional-networks/), [Lip Reading with Hahn Convolutional Neural Networks](../../reviews/lip-reading-with-hahn-convolutional-neural-networks/), [Lipreading using Temporal Convolutional Networks](../../reviews/lipreading-using-temporal-convolutional-networks/), [LiRA: Learning Visual Speech Representations from Audio through Self-supervision](../../reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision/), [Multi-Grained Spatio-temporal Modeling for Lip-reading](../../reviews/multi-grained-spatio-temporal-modeling-for-lip-reading/), [Mutual Information Maximization for Effective Lip Reading](../../reviews/mutual-information-maximization-for-effective-lip-reading/), [MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling](../../reviews/mvib-lip-multi-view-information-bottleneck-for-visual-speech-recognition-via-time-series-modeling/), [On the Importance of Video Action Recognition for Visual Lipreading](../../reviews/on-the-importance-of-video-action-recognition-for-visual-lipreading/), [Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading](../../reviews/pseudo-convolutional-policy-gradient-for-sequence-to-sequence-lip-reading/), [Towards Practical Lipreading with Distilled and Efficient Models](../../reviews/towards-practical-lipreading-with-distilled-and-efficient-models/), [Training Strategies for Improved Lip-reading](../../reviews/training-strategies-for-improved-lip-reading/)

## luleaa-inner-speech-word-set-class-set-and-chance

- Table: [`luleaa-inner-speech-word-set-class-set-and-chance.csv`](luleaa-inner-speech-word-set-class-set-and-chance.csv) (6960 slot-filled, 16 pattern match, usual design in 3, 5 read in full)
- Inclusion rule: Word-level decoders evaluated on the Lulea eight-word social/numerical inner-speech recordings (OpenNeuro ds004196, separately recorded EEG and fMRI; ds006033, simultaneous EEG-fMRI), any modality and class subset; versions merged; dataset descriptors without a decoding result, reviews and analyses without a decoder excluded. Design compared: class set scored (eight words; four words of one category; two categories; word pairs; words plus non-word events) and whether chance is stated. prior = first public before 2025-04; [concurrent] 2025-04 to 2026-04 (target first public 2025-10, version of record); [later] after 2026-04.
- Used in: [Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data](../../reviews/deep-learning-for-inner-speech-recognition-a-pilot-comparative-study-of-eegnet-and-a-spectro-tempora/), [Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models](../../reviews/performance-of-data-driven-inner-speech-decoding-with-same-task-eeg-fmri-data-fusion-and-bimodal-mod/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI | 2024 |  |
| Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models |  |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| Bimodal electroencephalography-functional magnetic resonance imaging dataset for inner-speech recognition | 2023 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2025 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data | 2025 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI |  |  |
| Researching The Viability of Speech Imagery as a BCI Paradigm | 2026 |  |
| Deep learning for inner speech recognition: EEGNet vs spectro-temporal Transformer on bimodal EEG-fMRI | 2025 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model (v3; 2 approved with reservations) | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| Bimodal electroencephalography-functional magnetic resonance imaging dataset | 2023 |  |
| Bimodal electroencephalography-functional magnetic resonance imaging dataset for inner-speech recognition | 2023 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data | 2025 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer | 2025 |  |

## magnetic-articulator-recognizer-speaker-count

- Table: [`magnetic-articulator-recognizer-speaker-count.csv`](magnetic-articulator-recognizer-speaker-count.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Speech recognizers (text output: phones, phonetic segments or words) whose test-time input is articulator movement sensed magnetically, by EMA coils or by permanent magnets and magnetometers (PMA), classified by the number of speakers tested. Same candidate set and include decisions as the magnetometer speech-sensing topic table (magnetic decoders); synthesis decoders, recognizers with acoustic input at test (including articulatory features added to MFCCs or articulatory knowledge held in a memory), articulatory analysis and phonetic-feature prediction without a recognizer are excluded from the count; versions merged by title; the group's own earlier recognizers counted as separate prior designs. Prior = first public before 2013-02 (target 2013-08, Interspeech 2013, Lyon); [concurrent] 2013-02 to 2014-02; [later] after 2014-02.
- Used in: [Performance of the MVOCA Silent Speech Interface Across Multiple Speakers](../../reviews/performance-of-the-mvoca-silent-speech-interface-across-multiple-speakers/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis | 2020 |  |
| EMA2S: An End-to-End Multimodal Articulatory-to-Speech System |  |  |
| Deep Speech Synthesis from Articulatory Representations |  |  |
| Style Modeling for Multi-Speaker Articulation-to-Speech |  |  |
| Fast, High-Quality and Parameter-Efficient Articulatory Synthesis using Differentiable DSP |  |  |
| Deep Speech Synthesis from Multimodal Articulatory Representations | 2024 |  |
| Towards an Intraoral-based Silent Speech Restoration System for Post-Laryngectomy Voice Replacement | 2017 |  |
| Data driven articulatory synthesis with deep neural networks | 2016 |  |
| A silent speech system based on permanent magnet articulography and direct synthesis |  |  |
| A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy | 2018 |  |
| An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification | 2016 |  |
| MagTrack: A Wearable Tongue Motion Tracking System for Silent Speech Interfaces |  |  |
| Silent Speech Recognition with Wearable Magnetometers | 2025 |  |
| doi-10.1109-taslp-2017-2757263 | 2017 |  |
| Speaker-Independent Silent Speech Recognition from Flesh-Point Articulatory Movements Using an LSTM Neural Network | 2017 |  |
| Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics | 2017 |  |
| Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces | 2016 |  |
| Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition |  |  |
| Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface |  |  |
| Silent Speech: Restoring the Power of Speech to People whose Larynx has been Removed | 2018 |  |
| Direct Speech Synthesis from Non-audible Speech Biosignals: A Comparative Study | 2024 |  |
| Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications | 2014 |  |
| Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph |  |  |
| doi-10.3390-app12031167 | 2022 |  |
| doi-10.3390-s22166056 | 2022 |  |
| Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography | 2016 |  |
| Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing | 2016 |  |
| Direct Speech Synthesis from Non-audible Speech Biosignals: A Comparative Study | 2024 |  |
| Articulatory-based conversion of foreign accents with deep neural networks | 2015 |  |
| Robust articulatory speech synthesis using deep neural networks for BCI applications | 2014 |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a Pilot Study | 2015 |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study |  |  |
| isca-cao21_interspeech |  |  |
| Data Augmentation for End-to-End Silent Speech Recognition for Laryngectomees |  |  |
| An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces | 2000 |  |
| Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography | 2014 |  |
| Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography |  |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Corpus | 2017 |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary |  |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary | 2017 |  |
| isca-hofe10 |  |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing | 2010 |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing | 2010 |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA | 2011 |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA |  |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers | 2013 |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers |  |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks |  |  |
| isca-taguchi18_interspeech |  |  |
| Articulatory VCV Synthesis from EMA Data | 2012 |  |
| Articulatory Synthesis of French Connected Speech from EMA Data | 2013 |  |
| Automatic Speech Recognition Experiments with Articulatory Data | 2006 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces | 2012 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces |  |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition | 2014 |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition |  |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training | 2015 |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training |  |  |
| Continuous Speech Recognition Using Articulatory Data | 2000 |  |

## mandarin-lipreading-speaker-split-and-variability

- Table: [`mandarin-lipreading-speaker-split-and-variability.csv`](mandarin-lipreading-speaker-split-and-variability.csv) (6960 slot-filled, 62 pattern match, usual design in 2, 5 read in full)
- Inclusion rule: The same Mandarin lip-reading decoder population, classified from the full text (reference list removed) by whether an unseen-speaker (speaker-independent) evaluation is named and whether run-to-run variability (standard deviation, confidence interval, repeated runs, significance test) is reported. Boundary: mention counts (pattern match, upper bound); versions once. Population: Mandarin lip-reading decoders: text-output lip-reading, VSR or AVSR systems that take lip or face video at test and report a result on a Mandarin corpus (LRW-1000, CMLR, CAS-VSR, CN-CVS, CNVSRC, MAVD, own corpora). Excluded: perception, neuroimaging and education studies, surveys, dataset or challenge description papers that report no decoder (dataset papers with baseline decoders such as LRW-1000 are included), enhancement, separation, synthesis and talking-face generation, cued speech, keyword spotting, non-visual modalities, non-Mandarin decoders. Versions merged by title (titles filled from manifests). Dated by first public version against 2019-08 (window 2019-02 to 2020-02 = concurrent).
- Used in: [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../../reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/), [CIF-Query Bridging for Audio-Native ASR Transfer to Visual Speech Recognition](../../reviews/cif-query-bridging-for-audio-native-asr-transfer-to-visual-speech-recognition/)

## meg-speech-production-movement-contamination-control

- Table: [`meg-speech-production-movement-contamination-control.csv`](meg-speech-production-movement-contamination-control.csv) (6960 slot-filled, 157 pattern match, usual design in 16, 7 read in full)
- Inclusion rule: Decoders of produced, attempted, intended, imagined or covert speech (speech units, words, phrases, speech activity, articulator kinematics or speech audio) from MEG, alone or with EEG, first public before 2026-03 (target first public 2026-09; [concurrent] 2026-03 to 2027-03). Boundary: perception-only decoding (listening, reading, lip reading), typing, mental-task classification in which speech is one task class among non-speech tasks, analyses without a decoder, reviews and non-speech tasks are excluded; versions of one study are merged by real title; works the target cites are decided too, and those without source text are kept as unclassified. Design compared: whether the study tests that decoding is not explained by articulatory movement (EMG or kinematics analysed against decoding, or a decoding test for movement artefact).
- Used in: [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../../reviews/optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding Phone Pairs from MEG Signals Across Speech Modalities | 2025 |  |
| Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech |  |  |
| Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech | 2026 |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| Determining the Optimal Number of MEG Trials: A Machine Learning and Speech Decoding Perspective | 2018 |  |
| Neural Decoding of Spontaneous Overt and Intended Speech | 2025 |  |
| Neural representations of the content and production of human vocalization | 2023 |  |
| Temporally structured motor and auditory representations in covert syllable production | 2026 |  |
| Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding | 2025 |  |
| Speech imagery decoding as a window to speech planning and production | 2022 |  |
| Neural representations of the content and production of human vocalization | 2022 |  |
| Towards decoding inner speech from EEG and MEG | 2025 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals | 2020 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| Phone Pair Classification During Speech Production Using MEG Recordings | 2024 |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation |  |  |
| Neural Speech Decoding for Amyotrophic Lateral Sclerosis |  |  |
| Direct Speech Synthesis from Non-Invasive, Neuromagnetic Signals | 2024 |  |
| Neural representations of the content and production of human vocalization | 2023 |  |
| Neural Decoding of Spontaneous Overt and Intended Speech | 2024 |  |
| Neural Decoding of Spontaneous Overt and Intended Speech | 2024 |  |
| Temporally structured motor and auditory representations in covert syllable production | 2026 |  |
| Temporally structured motor and auditory representations in covert syllable production | 2026 |  |
| Temporally structured motor and auditory representations in covert syllable production | 2026 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| Temporally structured motor and auditory representations in covert syllable production | 2026 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding kinematic information from beta-band motor rhythms of speech motor cortex: a methodological/analytic approach using concurrent speech movement tracking and magnetoencephalography | 2024 |  |
| The Time Course of Language Production as Revealed by Pattern Classification | 2020 |  |
| Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding | 2025 |  |
| Determining the Optimal Number of MEG Trials: A Machine Learning and | 2019 |  |

## multilingual-avsr-run-spread-and-zero-shot-baselines

- Table: [`multilingual-avsr-run-spread-and-zero-shot-baselines.csv`](multilingual-avsr-run-spread-and-zero-shot-baselines.csv) (7345 slot-filled, 95 pattern match, usual design in 18, 6 read in full)
- Inclusion rule: Setting: VSR and AVSR decoders with text output that share or transfer a model across two or more languages (one model over several languages, a model pretrained or initialised in one language and used in another, or a design for user-chosen languages); separate models trained per benchmark in two languages (e.g., LRW and LRW-1000; SyncVSR, first public as arXiv:2406.12233, prior) are excluded because they test no cross-language step. Translation-only, speech-output and language-label-output systems (VSP-LLM, Whisper-Flamingo, AV2AV, Afouras 2020), reviews, perception and neural studies, datasets without a decoder, cued speech and non-lip sensors are excluded. Sources: the 95 unique studies matching the multilingual lip-reading search terms, the published multilingual lip-reading and output-language tables, and whole-collection term searches; versions merged by real title; one experiment reported twice counts once. Dated against 2025-03: prior before 2024-09 (24 included), [concurrent] 2024-09 to 2025-09 (5 included), [later] after 2025-09 (1 included); 142 excluded, 0 unclassified. It contains every prior of the published multilingual lip-reading run-spread table (9 studies). Each prior is classified by the uncertainty it reports on test error: spread over training runs, bootstrap confidence intervals, spread over participants, or none. Boundary: spread over test subsets is not counted.
- Used in: [Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations](../../reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r/)

| Paper | Year | Evidence |
| --- | --- | --- |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| Harnessing GANs for Zero-shot Learning of New Classes in Visual Speech Recognition |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| LRWR: Large-Scale Benchmark for Lip Reading in Russian language |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition | 2023 |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| doi-10.3390-app13116521 | 2023 |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish | 2022 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning | 2022 |  |
| Perception Point: Identifying Critical Learning Periods in Speech for Bilingual Networks |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| Speech Recognition Models are Strong Lip-readers | 2024 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |

## multilingual-lipreading-run-spread-and-baselines

- Table: [`multilingual-lipreading-run-spread-and-baselines.csv`](multilingual-lipreading-run-spread-and-baselines.csv) (6960 slot-filled, 9 pattern match, usual design in 5, 1 read in full)
- Inclusion rule: Video-input lip-reading decoders with text output whose own experiments use two or more languages or transfer across languages: the 7 prior studies of this review's M03 population, the two [concurrent] mTEDx studies read, and the target (excluded from counts). Each is classified from its full text by the uncertainty it reports: run-to-run spread (mean and standard deviation over runs or seeds) or a confidence interval on the test WER. Boundary: a spread across test subsets is not counted; versions counted once.
- Used in: [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../../reviews/a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/), [Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge](../../reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua/), [MotionLeak: Assessing Motion-Based Privacy Leakage in the Age of Multimodal Large Language Models](../../reviews/motionleak-assessing-motion-based-privacy-leakage-in-the-age-of-multimodal-large-language-models/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| Perception Point: Identifying Critical Learning Periods in Speech for Bilingual Networks |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish | 2022 |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning | 2022 |  |

## neural-semantic-decoding

- Table: [`neural-semantic-decoding.csv`](neural-semantic-decoding.csv) (6960 slot-filled, 172 pattern match, usual design in 28, 2 read in full)
- Inclusion rule: Broad ledger screen for neural semantic or language decoding and brain-to-text. Count distinct studies once. Includes heard speech and motor decoders as possible matches; these are not confirmed intended-meaning evaluations. Exclude surveys and non-decoding analyses on full-text review.
- Used in: [A high-performance language neuroprosthesis using precentral gyrus activity](../../reviews/a-high-performance-language-neuroprosthesis-using-precentral-gyrus-activity/), [Neuro-Composer: Bridging Intention and Articulation via Dual-Stream Predictive Coding and Metacognitive Feedback](../../reviews/neuro-composer-bridging-intention-and-articulation-via-dual-stream-predictive-coding-and-metacognitive-feedback/), [Spatio-Spectral Domain-Adversarial Learning for Cross-Session Semantic EEG Decoding](../../reviews/spatio-spectral-domain-adversarial-learning-for-cross-session-semantic-eeg-decoding/)

## neural-speech-channel-selection-validation

- Table: [`neural-speech-channel-selection-validation.csv`](neural-speech-channel-selection-validation.csv) (6960 slot-filled, 37 pattern match, usual design in 5, 7 read in full)
- Inclusion rule: Decoders of produced, attempted, imagined or covert speech (including speech articulator movements) from EEG, MEG, ECoG or intracortical recordings that decode from a channel subset smaller than the recorded array or rank channels by decoding accuracy. Boundary: perception-only decoding, reviews, analyses with no decoder run on the subset, channel removal for artifacts only, and non-neural sensors (surface EMG, EMA) are excluded; a montage fixed by the hardware is not a subset; versions count once. Design compared: whether channel selection is kept off the data that score the decoder (inside training folds, nested or inner cross-validation, a separate screening run, or no preselection), or the paper does not state it.
- Used in: [Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity](../../reviews/classification-of-articulator-movements-and-movement-direction-from-se/), [Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization](../../reviews/decoding-chinese-speech-across-multiple-neural-conditions-via-eeg/), [Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex](../../reviews/decoding-speech-with-integrated-hybrid-signals-recorded-from-the-human/), [Ensemble-based feature engineering mechanism to decode imagined speech from brain signals](../../reviews/ensemble-based-feature-engineering-mechanism-to-decode-imagined-speech-from-brain-signals/), [Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals](../../reviews/joint-spatial-spectral-feature-space-clustering-for-speech-activity-detection-from-ecog-signals/), [MEG Sensor Selection for Neural Speech Decoding](../../reviews/meg-sensor-selection-for-neural-speech-decoding/), [Toward Robust EEG-Based Speech Detection Using Vowel-Specific Temporal and Spectral Features](../../reviews/toward-robust-eeg-based-speech-detection-using-vowel-specific-temporal-and-spectral-features/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production | 2019 |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Using the Electrocorticographic Speech Network to Control a Brain-Computer Interface | 2014 |  |
| Human Sensorimotor Cortex Control of Directly Measured Vocal Tract Movements during Vowel Production | 2018 |  |
| The influence of prior pronunciations on sensorimotor cortex activity patterns during vowel production | 2018 |  |
| The influence of prior pronunciations on sensorimotor cortex activity | 2018 |  |
| Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production. | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Deep learning as a tool for neural data analysis: Speech classification | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Se | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Using Coherence-based spectro-spatial filters for stimulus features prediction | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG | 2018 |  |
| Decoding Imagined Speech using Wavelet Features and Deep Neural Networks |  |  |
| Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals | 2014 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding spoken words using local field potentials recorded from the cortical | 2011 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| doi-10.5220-0003769603700373 | 2012 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Decoding vowels and consonants in spoken and imagined words using electrocorticographic signals in humans | 2011 |  |

## neural-speech-reconstruction-identification-test

- Table: [`neural-speech-reconstruction-identification-test.csv`](neural-speech-reconstruction-identification-test.csv) (6960 slot-filled, 173 pattern match, usual design in 122, 4 read in full)
- Inclusion rule: Studies that reconstruct a continuous acoustic speech representation (spectrogram, mel features, envelope or waveform) from neural recordings (EEG, MEG, ECoG, sEEG or intracortical) during perceived, produced, mimed or imagined speech and evaluate the reconstruction. Boundary: classification-only and text-only decoders are excluded; auditory attention decoding that only tracks an envelope to select a talker is counted by the ledger pattern but is not a reconstruction study; versions of one study count once. Design categories are full-text pattern matches and overlap: correlation, identification among candidates, mel-cepstral distortion, human listening test, STOI.
- Used in: [Decoding spectrotemporal features of overt and covert speech from the human cortex](../../reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex/), [Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates](../../reviews/decoding-speech-from-spike-based-neural-population-recordings-in-secondary-auditory-cortex-of-no/), [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../../reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/), [Reconstructing Speech from Human Auditory Cortex](../../reviews/reconstructing-speech-from-human-auditory-cortex/), [Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech](../../reviews/relating-the-neural-representations-of-vocalized-mimed-and-imagined-speech/), [Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks](../../reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks/), [Towards Closed-Loop Speech Synthesis From Stereotactic EEG: A Unit Selection Approach](../../reviews/towards-closed-loop-speech-synthesis-from-stereotactic-eeg-a-unit-selection-approach/), [Towards reconstructing intelligible speech from the human auditory cortex](../../reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex/)

## neural-speech-synthesis-null-reference

- Table: [`neural-speech-synthesis-null-reference.csv`](neural-speech-synthesis-null-reference.csv) (6960 slot-filled, 179 pattern match, usual design in 9, 5 read in full)
- Inclusion rule: Same population as the M06 topic (acoustic reconstruction from neural recordings during speech production). Design compared: whether the reconstruction is scored against a null (chance level, randomized or shuffled baseline, non-speech or resting data passed through the same decoder and alignment). Boundary: pattern counts include mentions; versions count once; prior = first public before 2022-07.
- Used in: [Decoding and synthesizing tonal language speech from brain activity](../../reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity/), [Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models](../../reviews/direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning/), [MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction](../../reviews/mistr-multi-modal-ieeg-to-speech-synthesis-with-transformer-based-prosody-prediction-and-neural-phas/), [Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach](../../reviews/speech-synthesis-from-stereotactic-eeg-using-an-electrode-shaft-dependent-multi-input-convolutional/), [Synthesizing intelligible utterances from EEG of imagined speech](../../reviews/synthesizing-intelligible-utterances-from-eeg-of-imagined-speech/), [Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework](../../reviews/synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework/), [Towards Voice Reconstruction from EEG during Imagined Speech](../../reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech/), [VocalMind: a Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language](../../reviews/vocalmind-a-stereotactic-eeg-dataset-for-vocalized-mimed-and-imagined-speech-in-tonal-language/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework | 2022 |  |
| doi-10.1038-s41586-019-1119-1 |  |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus | 2021 |  |
| Speech Production in Intracranial Electroencephalography: iBIDS Dataset | 2022 |  |
| Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks |  |  |
| Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach | 2021 |  |
| Towards Closed-Loop Speech Synthesis From Stereotactic EEG: A Unit Selection Approach | 2022 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |

## neural-spelling-sentence-evaluation-source

- Table: [`neural-spelling-sentence-evaluation-source.csv`](neural-spelling-sentence-evaluation-source.csv) (119 slot-filled, 159 pattern match, usual design in 6, 6 read in full)
- Inclusion rule: Neural decoders (intracortical, ECoG, sEEG, scalp EEG, MEG) that decode a sequence of letters, characters or syllables and turn it into sentences with a language model, first public before 2024-07 (target first public 2025-01: prior before 2024-07, [concurrent] 2024-07 to 2025-07, [later] after 2025-07). Boundary: selection interfaces with word completion only (cursor typing, switch scanning), word- or phoneme-level speech decoders, non-neural signals, reviews and data sets are excluded; versions and reports of one experiment count once. Design compared: where the sentence-level error rates come from (letter sequences decoded from neural recordings of the sentences, versus letter strings simulated from aggregated confusion statistics).
- Used in: [Neural Spelling: A Spell-Based BCI System for Language Neural Decoding](../../reviews/neural-spelling-a-spell-based-bci-system-for-language-neural-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication |  |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| Acoustic inspired brain-to-sentence decoder for logosyllabic language | 2024 |  |
| Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome | 2014 |  |

## neural-text-unseen-sentence-test

- Table: [`neural-text-unseen-sentence-test.csv`](neural-text-unseen-sentence-test.csv) (6960 slot-filled, 145 pattern match, usual design in 21, 4 read in full)
- Inclusion rule: Same population as neural-text-output-unit. The design compared is whether the reported WER is measured on sentences absent from training (sentence-disjoint) or on repeats of training sentences. Boundary: a paper is counted under each protocol its text names; reviews count as pattern matches only.
- Used in: [A cross-species neural foundation model for end-to-end speech decoding](../../reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/), [Brain-to-text: decoding spoken phrases from phone representations in the brain](../../reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain/), [Brain2Char: a deep architecture for decoding text from brain recordings](../../reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/), [Continuous Silent Speech Recognition using EEG](../../reviews/continuous-silent-speech-recognition-using-eeg/), [EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG](../../reviews/eeg-to-voice-decoding-of-spoken-and-imagined-speech-using-non-invasive-eeg/), [High-performance brain-to-text communication via handwriting](../../reviews/high-performance-brain-to-text-communication-via-handwriting/), [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../../reviews/iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/), [Machine translation of cortical activity to text with an encoder-decoder framework](../../reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework/), [Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication](../../reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun/), [State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG](../../reviews/state-of-the-art-speech-recognition-using-eeg-and-towards-decoding-of-speech-spectrum-from-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication | 2025 | Sec. II-A; Table II |

## non-acoustic-speech-activity-evaluation-protocol

- Table: [`non-acoustic-speech-activity-evaluation-protocol.csv`](non-acoustic-speech-activity-evaluation-protocol.csv) (6960 slot-filled, 119 pattern match, usual design in 46, 5 read in full)
- Inclusion rule: Same population as M06/non-acoustic-speech-activity-detection; classify the evaluation protocol of the detector: held-out speakers (speaker-independent, leave-one-subject-out), held-out sessions, or a single speaker. Boundary: a pattern hit in a paper that uses VAD only as preprocessing counts toward the upper bound.
- Used in: [Real-time audio-visual voice activity detection for speech recognition in noisy environments](../../reviews/real-time-audio-visual-voice-activity-detection-for-speech-recognition-in-noisy-environments/), [Voice activity detection based on fusion of audio and visual information](../../reviews/voice-activity-detection-based-on-fusion-of-audio-and-visual-information/), [Voice Activity Detection for Ultrasound-based Silent Speech Interfaces using Convolutional Neural Networks](../../reviews/voice-activity-detection-for-ultrasound-based-silent-speech-interfaces-using-convolutional-neural-networks/)

## noninvasive-perceived-word-evaluation

- Table: [`noninvasive-perceived-word-evaluation.csv`](noninvasive-perceived-word-evaluation.csv) (6960 slot-filled, 503 pattern match, usual design in 11, 7 read in full)
- Inclusion rule: Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening to or reading words, sentences or stories), any decoder type. Boundary: a study that also decodes imagined or spoken items counts when it decodes a perception condition; excluded are production-only tasks (imagined, covert, mimed, spoken, typed), reviews, datasets without a decoder, neurophysiology or clinical studies without a language decoder, acoustic or envelope reconstruction, attention decoding, sub-word units only (phonemes, vowels, letters), selection spellers and other signals (fMRI, fNIRS, intracranial). Versions and further reports of one study are merged. Novelty checks use a whole-wiki full-text scan across all signals. prior = first public before 2024-06; [concurrent] 2024-06 to 2025-06 (target first public 2024-12, arXiv:2412.17829); [later] after 2025-06.
- Used in: [Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation](../../reviews/decoding-eeg-speech-perception-with-transformers-and-vae-based-data-augmentation/), [LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale](../../reviews/libribrain-over-50-hours-of-within-subject-meg-to-improve-speech-decoding-methods-at-scale/), [LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale](../../reviews/libribrain100-one-hundred-hours-of-broad-and-deep-meg-data-for-neural-speech-decoding-at-scale/), [MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training](../../reviews/meg-xl-data-efficient-brain-to-text-via-long-context-pre-training/), [Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text](../../reviews/removing-timing-shortcuts-improves-non-invasive-brain-to-text/), [Technical Report on RUNE: Beyond Alignment in MEG-to-Text Decoding](../../reviews/technical-report-meg2text-beyond-alignment-in-non-invasive-brain-to-text/), [Towards decoding individual words from non-invasive brain recordings](../../reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings/), [Unlocking Non-Invasive Brain-to-Text](../../reviews/unlocking-non-invasive-brain-to-text/), [What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval](../../reviews/what-are-we-actually-decoding-source-attribution-for-non-invasive-brain-to-language-retrieval/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |

## null-model-construction-neural-decoding

- Table: [`null-model-construction-neural-decoding.csv`](null-model-construction-neural-decoding.csv) (6960 slot-filled, 132 pattern match, usual design in 45, 2 read in full)
- Inclusion rule: Neural decoding or neural-response prediction studies that test significance against an empirical null built by shuffling or permuting the data (labels, trials, time, channels) rather than only against a theoretical chance level. Boundary: studies that report only theoretical chance are excluded; a null that is mentioned but not described still counts; versions of one study count once.
- Used in: [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../../reviews/a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/), [Brain-to-text: decoding spoken phrases from phone representations in the brain](../../reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain/), [Mechanistic Interpretability of Brain-to-Speech Models Across Speech Modes](../../reviews/mechanistic-interpretability-of-brain-to-speech-models-across-speech-modes/), [Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech](../../reviews/relating-the-neural-representations-of-vocalized-mimed-and-imagined-speech/), [Semantic reconstruction of continuous language from non-invasive brain recordings](../../reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings/), [Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech](../../reviews/transfer-learning-from-imagenet-for-meg-based-decoding-of-imagined-speech/), [Zero-Shot Imagined Speech Decoding via Imagined-to-Listened MEG Mapping](../../reviews/zero-shot-imagined-speech-decoding-via-imagined-to-listened-meg-mapping/)

## online-later-day-test-without-test-day-data

- Table: [`online-later-day-test-without-test-day-data.csv`](online-later-day-test-without-test-day-data.csv) (6960 slot-filled, 56 pattern match, usual design in 16, 6 read in full)
- Inclusion rule: Speech or language decoders (any signal, invasive or not) that evaluate on a session or day later than all training data with no labeled data from the test day, classified by whether that evaluation is online (live, per-trial feedback) or offline. Boundary: reviews, non-speech BCIs (cursor, motor, P300 or SSVEP spellers), datasets without a decoder, same-session tests and studies that only call for such tests are excluded; versions count once; works first public within six months of 2026-09 are concurrent, not prior.
- Used in: [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../../reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication |  |  |
| AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| An accurate and rapidly calibrating speech neuroprosthesis | 2024 |  |
| doi-10.1101-2025.04.24.25326368 |  |  |
| Restoring brain-to-text communication in a person with dysarthria from pontine stroke using an intracortical brain-computer interface | 2026 |  |
| SilentSpeller: Towards mobile, hands-free, silent speech text entry using electropalatography | 2022 |  |

## online-speech-task-chance-and-confound-controls

- Table: [`online-speech-task-chance-and-confound-controls.csv`](online-speech-task-chance-and-confound-controls.csv) (6960 slot-filled, 171 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Setting (one definition for M04, M09 and M12): human closed-loop BCIs (online, real-time or closed-loop, with feedback to the user) whose control task is a speech task, any signal; imagined or covert speech is the task compared, attempted or overt speech is counted in the setting but outside that subset. Target first public 2018-09 (arXiv 1809.00395); prior = first public before 2018-03; [concurrent] 2018-03 to 2019-03; [later] after 2019-03. Candidates: the study-record term search of this table and a term search of each paper's text (imagined, covert or inner speech terms at least 3 times and online, real-time, closed-loop or feedback terms at least twice, reference lists removed; 361 folders, all years), plus the target's citations; every candidate first public up to 2019 has a decision; reviews, offline decoders, perception, non-speech control tasks and later work excluded; versions and repeated reports of one experiment counted once. Design compared: a chance reference on the study's own online accuracies (simulation, binomial or trial-count limits), and a physiological or motor confound control (EMG, EOG, motor channels, cue period).
- Used in: [Online classification of imagined speech using functional near-infrared spectroscopy signals](../../reviews/online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Brain-Machine Interfaces for Real-time Speech Synthesis | 2011 |  |
| Using the Electrocorticographic Speech Network to Control a Brain-Computer Interface | 2014 |  |
| Brain-Computer Interface-Based Communication in the Completely Locked-In State | 2017 |  |

## perceived-speech-noninvasive-class-definition-and-test-partition

- Table: [`perceived-speech-noninvasive-class-definition-and-test-partition.csv`](perceived-speech-noninvasive-class-definition-and-test-partition.csv) (6960 slot-filled, 581 pattern match, usual design in 9, 5 read in full)
- Inclusion rule: Decoders that classify or identify heard speech (spoken words, syllables, sentences, stories, speech categories, time segments of a heard narrative, or the attended talker or stream) from non-invasive recordings (scalp EEG, MEG, fMRI, fNIRS), scored on single trials, segments or trial averages. Boundary: production, imagery, reading and lip-reading tasks; activation, ERP, encoding or connectivity studies without a decoder; envelope tracking used only to predict intelligibility; non-speech sounds only; and reviews are excluded. Versions of one study count once. The same population is used for M03, M05, M08 and M12.
- Used in: [Speech Recognition via fNIRS Based Brain Signals](../../reviews/speech-recognition-via-fnirs-based-brain-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| What Was I Thinking? Using Multi-Voxel Pattern Analysis to Identify Shared Neural Representations Between External and Internal Speech | 2017 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding Speech Perception by Native and Non-Native Speakers Using | 2013 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| Robust decoding of selective auditory attention from MEG in a competin | 2015 |  |
| Target speaker detection with concealed EEG around the ear | 2016 |  |
| Functional and spatial segregation within the inferior frontal and superior temporal cortices during listening, articulation imagery, and production of vowels | 2017 |  |
| Decoding four different sound-categories in the auditory cortex using functional near-infrared spectroscopy | 2016 |  |
| Attentional selection in a cocktail party environment can be decoded from single-trial EEG | 2015 |  |
| Decoding spatial attention with EEG and virtual acoustic space | 2017 |  |
| A Graphical Model for Online Auditory Scene Modulation Using EEG Evidence for Attention. | 2017 |  |
| A Reduced-Dimension fMRI Shared Response Model | 2015 |  |
| Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach | 2017 |  |
| Sensorimotor Representation of Speech Perception. Cross-Decoding of Place | 2018 |  |

## public-dutch-seeg-word-dataset-evaluation

- Table: [`public-dutch-seeg-word-dataset-evaluation.csv`](public-dutch-seeg-word-dataset-evaluation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders that reconstruct acoustic speech features (spectrogram or waveform) from the public Dutch sEEG word-production dataset (10 participants reading 100 words; Verwoert et al. 2022), classified by evaluation design (split, null reference, listener test) and, for M08, by whether audio is produced. Boundary: other Dutch sEEG recordings, metric-only studies, envelope reconstruction, classification and reviews are excluded; versions merged; prior = first public before 2026-03, concurrent 2026-03 to 2027-03.
- Used in: [Exploiting EEG-based Gamma-Band Time Frequency Feature in WaveNet Decoder Framework for High-Fidelity Speech Reconstruction](../../reviews/exploiting-eeg-based-gamma-band-time-frequency-feature-in-wavenet-decoder-framework-for-high-fidelit/)

| Paper | Year | Evidence |
| --- | --- | --- |
| MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction |  |  |
| Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction | 2026 |  |
| Dataset of Speech Production in intracranial Electroencephalography | 2022 |  |
| Speech Production in Intracranial Electroencephalography: iBIDS Dataset | 2022 |  |
| Speech synthesis from intracranial stereotactic Electroencephalography using a neural vocoder | 2024 |  |
| MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction | 2025 |  |
| Exploiting EEG-based Gamma-Band Time Frequency Feature in WaveNet Decoder Framework for High-Fidelity Speech Reconstruction | 2026 |  |

## quiet-speech-recognition-test-sentence-overlap

- Table: [`quiet-speech-recognition-test-sentence-overlap.csv`](quiet-speech-recognition-test-sentence-overlap.csv) (6960 slot-filled, 177 pattern match, usual design in 4, 5 read in full)
- Inclusion rule: Speech recognizers with text output whose test input is an acoustic recording of unvoiced or quiet speech: whisper at any loudness, soft or faint whisper, non-audible murmur, ingressive or subvocal speech, from an air, throat, in-ear or body-conducted microphone; versions and reports of one experiment merged by real title; every recognizer the target cites decided. Candidates: records whose title or component text names whisper, murmur, NAM, low volume, soft whisper or ingressive speech, plus the target reference list. Boundary: conversion, enhancement or synthesis without a recognizer, speaker recognition, mode detection, analysis and perception studies, corpora without a recognizer, reviews, neural recordings and non-acoustic silent-speech decoders (EMG, ultrasound, video, capacitive, active acoustic sensing) are excluded; works with no record in the collection are decided on the citing papers' description. Classified by whether the test sentences also occur in the training or adaptation data, among the prior recognizers whose split was read.
- Used in: [SilentWhisper: Enabling User-Independent Ultra-Low Volume Whispered Speech Recognition](../../reviews/silentwhisper-enabling-user-independent-ultra-low-volume-whispered-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Analysis and recognition of whispered speech (Ito, Takeda, Itakura, Speech Communication 2005; ASRU 2001 version) |  |  |
| Experiments on recognition of lavalier microphone speech and whispered speech in real world environments |  |  |
| Non-audible murmur recognition input interface using stethoscopic microphone attached to the skin |  |  |
| Accurate hidden Markov models for non-audible murmur (NAM) recognition based on iterative supervised adaptation |  |  |
| Audible (normal) speech and inaudible murmur recognition using NAM microphone |  |  |
| Non-audible murmur recognition (IEICE 2004; English version 2006) |  |  |
| Non-audible murmur (NAM) speech recognition using a stethoscopic NAM microphone |  |  |
| Adaptation for soft whisper recognition using a throat microphone |  |  |
| Non-audible murmur (NAM) recognition in noisy environments (master thesis) |  |  |
| Whispery speech recognition using adapted articulatory features |  |  |
| Remodeling of the sensor for non-audible murmur (NAM) |  |  |
| Investigating the role of the Lombard reflex in non-audible murmur (NAM) recognition |  |  |
| Applications of NAM microphones in speech recognition for privacy in human-machine communication / A tissue-conductive acoustic sensor applied in speech recognition for privacy / Tissue-conductive unvoiced speech recognition in clean and noisy environments |  |  |
| Development of soft silicone conduction type NAM microphones |  |  |
| Unvoiced speech recognition using tissue-conductive acoustic sensor |  |  |
| Mandarin connected digits recognition for whispered speech |  |  |
| Exploiting visual information for NAM recognition |  |  |
| Accuracy improvement of acoustic models for non-audible murmur recognition (master thesis) |  |  |
| Techniques for supporting users to learn how to utter in non-audible murmur recognition (master thesis) |  |  |
| Non-audible murmur recognition based on fusion of audio and visual streams |  |  |
| Acoustic model training for non-audible murmur recognition using transformed normal speech data |  |  |
| Noise-robust whispered speech recognition using a non-audible-murmur microphone with VTS compensation |  |  |
| Model and feature based compensation for whispered speech recognition |  |  |
| A whispered Mandarin corpus for speech technology applications |  |  |
| Enhancing the efficiency of voice controlled wheelchairs using NAM for recognizing partial speech in Tamil |  |  |
| Transfer learning with bottleneck feature networks for whispered speech recognition |  |  |
| Recognizing whispered speech produced by an individual with surgically reconstructed larynx using articulatory movement data |  |  |
| Subvocal speech recognition via close-talk microphone and surface electromyogram using deep learning |  |  |
| Whispered speech recognition using deep denoising autoencoder and inverse filtering (IEEE/ACM TASLP 2017) |  |  |
| SilentVoice: unnoticeable voice input by ingressive speech (UIST 2018) |  |  |
| End-to-end whispered speech recognition with frequency-weighted approaches and pseudo whisper pre-training |  |  |
| Whisper augmented end-to-end/hybrid speech recognition system: CycleGAN approach |  |  |
| Whisper speech enhancement using joint variational autoencoder for improved speech recognition |  |  |
| DualVoice: speech interaction that discriminates between normal and whispered voice input |  |  |
| Improving whispered speech recognition performance using pseudo-whispered based data augmentation |  |  |
| WhisperMask: a noise suppressive mask-type microphone for whisper speech |  |  |
| Leveraging self-supervised models for automatic whispered speech recognition |  |  |
| Whisphone: whispering input earbuds |  |  |
| State-space models in efficient whispered and multi-dialect speech recognition |  |  |
| AISHELL6-Whisper: a Chinese Mandarin audio-visual whisper speech dataset with speech recognition baselines |  |  |
| NasoVoce: a nose-mounted low-audibility speech interface for always-available speech interaction |  |  |
| Whisper-Aware LLM: self-supervised uncertainty learning for robust whispered speech recognition |  |  |

## radar-ssr-speaker-split

- Table: [`radar-ssr-speaker-split.csv`](radar-ssr-speaker-split.csv) (6960 slot-filled, 32 pattern match, usual design in 22, 3 read in full)
- Inclusion rule: Speech or silent-speech recognition studies on radar or RF sensing of the articulators (same population as radar-ssr-input-representation); the design compared is whether test speakers are held out from training (speaker-independent, cross-user or new-user test) or every model is trained and tested within one speaker (speaker-dependent, per-participant cross-validation). Boundary: a paper counts under every split it reports; pooling several speakers' data without holding any speaker out counts as speaker-dependent; full-text pattern hits include mentions in related-work sections, so counts are upper bounds.
- Used in: [IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases](../../reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases/), [Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter](../../reviews/lip-siri-contactless-open-sentence-silent-speech-with-wi-fi-backscatter/), [Movement Detection of Tongue and Related Body Parts Using IR-UWB Radar](../../reviews/movement-detection-of-tongue-and-related-body-parts-using-ir-uwb-radar/)

## radar-word-recognition-test-protocol

- Table: [`radar-word-recognition-test-protocol.csv`](radar-word-recognition-test-protocol.csv) (6960 slot-filled, 35 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: Recognition (classification or decoding) of speech items from radar or other RF sensing of the face or articulators (impulse, FMCW, SFCW or CW radar, microwave antennas, Wi-Fi channel sensing, RFID or backscatter), first public at any date, versions merged by title. Excluded: acoustic sonar and ultrasonic sensing, throat microphones, neural telemetry, articulator characterization or movement detection without speech items, voiced-speech audio recovery without recognition, datasets without a recognizer, reviews, and works the target cites that use other signals. Chronology from the first-public month: prior before 2021-02, concurrent 2021-02 to 2022-02, later after.
- Used in: [A user-friendly headset for radar-based silent speech recognition](../../reviews/a-user-friendly-headset-for-radar-based-silent-speech-recognition/), [RaSSpeR: Radar-based Silent Speech Recognition](../../reviews/rassper-radar-based-silent-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases |  |  |
| arxiv-2509.26409 |  |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar |  |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| doi-10.1109-access.2023.3344177 | 2023 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar |  |  |
| A user-friendly headset for radar-based silent speech recognition | 2022 |  |
| A User-Friendly Headset for Radar-Based Silent Speech Recognition |  |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interface | 2025 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces |  |  |
| Evaluation of different antenna types and positions in a stepped frequency continuous-wave radar for silent speech recognition | 2022 |  |
| Evaluation of Different Antenna Types and Positions in a Stepped Frequency Continuous-Wave Radar-Based Silent Speech Interface |  |  |
| Microwave Speech Recognizer Empowered by a Programmable Metasurface | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| A large-scale Wi-Fi channel state information dataset for contactless human speech recognition | 2026 |  |
| Towards contactless silent speech recognition based on detection of active and visible articulators using IR-UWB radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar | 2022 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar | 2022 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar |  |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask |  |  |
| Ultrawideband Speech Sensing | 2009 |  |
| Non-Invasive Silent Phoneme Recognition Using Microwave Signals | 2018 |  |
| We Can Hear You with Wi-Fi! | 2016 |  |

## real-time-intracranial-speech-online-evaluation

- Table: [`real-time-intracranial-speech-online-evaluation.csv`](real-time-intracranial-speech-online-evaluation.csv) (6960 slot-filled, 134 pattern match, usual design in 18, 3 read in full)
- Inclusion rule: Intracranial (ECoG, sEEG, intracortical) speech decoding studies whose ledger text mentions real-time, online or closed-loop operation; the design of interest is what the evaluation reports for that operation: an online accuracy or error-rate figure, an offline simulation or replay of the real-time pipeline, and a numeric latency. Boundary: listening-only and review papers enter through the pattern, so counts are upper bounds; versions once.
- Used in: [Real-time classification of auditory sentences using evoked cortical activity in humans](../../reviews/real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/), [Real-time decoding of question-and-answer speech dialogue using human cortical activity](../../reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity/), [Using the electrocorticographic speech network to control a brain-computer interface in humans](../../reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |

## rtmri-decoding-test-split

- Table: [`rtmri-decoding-test-split.csv`](rtmri-decoding-test-split.csv) (6960 slot-filled, 88 pattern match, usual design in 11, 5 read in full)
- Inclusion rule: Same population as M08 rtmri-decoder-output (88 unique ledger studies whose ledger text names rtMRI, real-time or dynamic MRI, MRI-TIMIT, USC-TIMIT or the Vocal Tract Morphology MRI database). The design compared is the test protocol of studies that train a decoder or classifier on vocal-tract MRI: held-out (unseen) test speakers, sentence-disjoint test material, and repeated splits, folds or seeds. Boundary: a study counts under every protocol its full text names (upper bound, related-work mentions included); analysis-only studies without a trained model fall outside the comparison even when matched.
- Used in: [Deep Speech Synthesis from MRI-Based Articulatory Representations](../../reviews/deep-speech-synthesis-from-mri-based-articulatory-representations/), [Silent Speech and Emotion Recognition from Vocal Tract Shape Dynamics in Real-Time MRI](../../reviews/silent-speech-and-emotion-recognition-from-vocal-tract-shape-dynamics-in-real-time-mri/), [Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data](../../reviews/speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data/)

## self-paced-speech-bci-detection-errors

- Table: [`self-paced-speech-bci-detection-errors.csv`](self-paced-speech-bci-detection-errors.csv) (6960 slot-filled, 223 pattern match, usual design in 7, 3 read in full)
- Inclusion rule: Setting above; classified by what the evaluation reports for a detect-then-decode loop: a chance level, and a false-detection (false-positive) rate for attempts the user did not make. Boundary: full-text pattern counts with the reference list removed, read where they decide; a study counts under every design it names.
- Used in: [Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months](../../reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als/)

## self-recorded-word-lipreading-test-separation

- Table: [`self-recorded-word-lipreading-test-separation.csv`](self-recorded-word-lipreading-test-separation.csv) (6960 slot-filled, 407 pattern match, usual design in 7, 4 read in full)
- Inclusion rule: Deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors (not public benchmarks such as LRW, GRID, OuluVS, AVLetters, CUAVE or MIRACL-VC1), first public 2016-01 to 2024-10; each labelled from the passage describing its data division: test set kept apart from training and tuning data / training and validation division only, or train/test with no tuning set / not stated. Boundary: sentence or character transcription, letters and isolated single sounds, few-shot enrolment on encoders pretrained on public corpora, non-camera sensors, dataset papers without a classifier of their own, and studies first public from 2024-10 on are excluded; versions merged.
- Used in: [Analysis of Lip Reading of Assamese Digits using Deep Learning](../../reviews/analysis-of-lip-reading-of-assamese-digits-using-deep-learning/), [Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits](../../reviews/deep-learning-based-audio-visual-speech-recognition-for-bosnian-digits/), [Dual-Stream Former: A Dual-Branch Transformer Architecture for Visual Speech Recognition](../../reviews/dual-stream-former-a-dual-branch-transformer-architecture-for-visual-speech-recognition/), [Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network](../../reviews/indonesian-lip-reading-detection-and-recognition-based-on-lip-shape-using-face-mesh-and-long-term-re/), [Lip reading using deep learning in Turkish language](../../reviews/lip-reading-using-deep-learning-in-turkish-language/), [Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures](../../reviews/lip-reading-with-deep-learning-a-comprehensive-analysis-of-model-architectures/), [Using Lip Reading Recognition to Predict Daily Mandarin Conversation](../../reviews/using-lip-reading-recognition-to-predict-daily-mandarin-conversation/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network | 2024 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Visual Speech Recognition using VGG16 Convolutional Neural Network | 2021 |  |
| Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network | 2023 |  |
| Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory | 2019 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Architecture | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Lip reading using deep learning in Turkish language | 2024 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Neural network-based method for visual recognition of driver's voice commands using attention mechanism | 2023 |  |
| Lip reading using deep learning in Turkish language | 2024 |  |

## silent-emg-voicing-benchmark

- Table: [`silent-emg-voicing-benchmark.csv`](silent-emg-voicing-benchmark.csv) (6960 slot-filled, 16 pattern match, usual design in 9, 4 read in full)
- Inclusion rule: Include studies that synthesize audible speech from silently articulated surface EMG on the Gaddy open-vocabulary corpus and score it by ASR or listener transcription. Boundary: exclude recognition-only (text output) studies, other corpora, and voiced-EMG-only results; count versions once.
- Used in: [An Improved Model for Voicing Silent Speech](../../reviews/an-improved-model-for-voicing-silent-speech/), [Digital Voicing of Silent Speech](../../reviews/digital-voicing-of-silent-speech/), [From Silent Signals to Natural Language: A Dual-Stage Transformer-LLM Approach](../../reviews/from-silent-signals-to-natural-language-a-dual-stage-transformer-llm-approach/), [Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only](../../reviews/speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only/)

## silent-speech-challenge-benchmark

- Table: [`silent-speech-challenge-benchmark.csv`](silent-speech-challenge-benchmark.csv) (6960 slot-filled, 8 pattern match, usual design in 3, 4 read in full)
- Inclusion rule: Include studies that report recognition or reconstruction results on the Silent Speech Challenge archive (single speaker, silent TIMIT training, 100 WSJ0 5k test sentences) or that test on the same 100 SSC sentences with a new recording. Boundary: exclude studies that only cite the SSC, surveys that restate its numbers (kept in the pattern match), and studies on other ultrasound corpora; count versions once.
- Used in: [Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction](../../reviews/denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction/), [Updating the Silent Speech Challenge benchmark with deep learning](../../reviews/updating-the-silent-speech-challenge-benchmark-with-deep-learning/)

## silent-strain-classification-evaluation

- Table: [`silent-strain-classification-evaluation.csv`](silent-strain-classification-evaluation.csv) (6960 slot-filled, 298 pattern match, usual design in 91, 2 read in full)
- Inclusion rule: Silent articulation classification from skin strain sensors with explicit accuracy evaluation; exclude voiced-only tasks and sensing without decoding. Pattern matches are candidates only.
- Used in: [Spider Web‐Inspired Strain Sensor for Subtle Deformation Monitoring](../../reviews/spider-web-inspired-strain-sensor-for-subtle-deformation-monitoring/)

## spanish-avsr-benchmark-uncertainty-reporting

- Table: [`spanish-avsr-benchmark-uncertainty-reporting.csv`](spanish-avsr-benchmark-uncertainty-reporting.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Visual or audio-visual speech recognisers first public before 2026-03 that report WER on the Spanish test sets of LIP-RTVE, CMU-MOSEAS or MuAViC (mTEDx-ES), merged by real title, plus every decoder the target cites; each is classified by whether its WER carries a 95% interval or a run spread. Boundary: translation-only systems, VLRF-only studies, own-test-set studies, datasets, toolkits, surveys and [concurrent] work are excluded.
- Used in: [Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation](../../reviews/improving-audiovisual-speech-recognition-through-synthetic-visual-data-augmentation/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild |  |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish |  |  |
| Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish |  |  |
| Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition |  |  |
| Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses |  |  |

## speaker-independent

- Table: [`speaker-independent.csv`](speaker-independent.csv) (6960 slot-filled, 232 pattern match, usual design in 82, 2 read in full)
- Inclusion rule: Ledger mention of speaker-independent or held-out speaker evaluation; includes other speech modalities. Not confirmed use.
- Used in: [Automated Classification of Phonetic Segments in Child Speech Using Raw Ultrasound Imaging](../../reviews/automated-classification-of-phonetic-segments-in-child-speech-using-raw-ultrasound-imaging/)

## speech-decoding-information-and-coverage-measure

- Table: [`speech-decoding-information-and-coverage-measure.csv`](speech-decoding-information-and-coverage-measure.csv) (6960 slot-filled, 36 pattern match, usual design in 7, 4 read in full)
- Inclusion rule: Studies that decode speech content (phonemes, syllables, words, sentences, text or speech audio) from any recorded signal during attempted, imagined, overt or perceived speech and report, for their own decoder, an information-theoretic score (transfer rate, bits per trial, word or second, mutual information, channel capacity) or a lexical-coverage measure of the decoder vocabulary. Boundary: transfer rates quoted only for earlier systems, attention decoding, selection spellers, typing, handwriting, cursor and motor BCIs, reviews and datasets without a decoder are excluded; versions count once; candidates are main-text keyword matches for transfer rate, bits per unit, lexical or vocabulary coverage and out-of-vocabulary, plus the information-based measures the target cites.
- Used in: [A Common Measure of Communication for Speech Brain-Computer Interfaces](../../reviews/a-common-measure-of-communication-for-speech-brain-computer-interfaces/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding Imagined Speech and Computer Control using Brain Waves |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| Researching The Viability of Speech Imagery as a BCI Paradigm | 2026 |  |
| A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Evaluation of an English language phoneme-based imagined speech brain | 2024 |  |
| Direct classification of all American English phonemes using signals from functional speech motor cortex | 2014 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Deep learning as a tool for neural data analysis: Speech classification | 2019 |  |
| How Many Bytes Can You Take Out Of Brain-To-Text Decoding? |  |  |

## speech-intent-detection-production-controls

- Table: [`speech-intent-detection-production-controls.csv`](speech-intent-detection-production-controls.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Same population as M06 neural-speech-event-detection. Design classified by the non-speech epochs a detector is scored against: rest or silence only; perceived speech; other speech modes; or a task epoch that shares the cue and memory load without production (instructed delay, working memory). Boundary: mode comparisons (overt, mouthed, imagined) are not production controls; studies without source text are unclassified.
- Used in: [Decoding speech intent from non-frontal cortical areas](../../reviews/decoding-speech-intent-from-non-frontal-cortical-areas/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| Imagined Speech State Classification for Robust Brain-Computer Interface |  |  |
| SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding |  |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration |  |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| doi-10.1016-j.celrep.2024.114924 |  |  |
| Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses | 2024 |  |
| Key considerations in designing a speech brain-computer interface | 2017 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings | 2022 |  |
| doi-10.1101-2024.03.16.585337 |  |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| doi-10.1101-2025.04.24.25326368 |  |  |
| doi-10.1109-tnsre.2022.3207624 | 2022 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| doi-10.21437-interspeech.2024-1289 |  |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings | 2019 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech | 2012 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| The “Sound of Silence” in EEG — Cognitive voice activity detection |  |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| Consistent spectro-spatial features of human ECoG successfully decode naturalistic behavioral states | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2023 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: A pilot study with an ALS participant | 2024 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal language | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Minimally invasive implantation of scalable high-density cortical microelectrode arrays for multimodal neural decoding and stimulation | 2025 |  |
| Minimally invasive implantation of scalable high-density cortical microelectrode arrays for multimodal neural decoding and stimulation | 2025 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals | 2014 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Unsupervised Decoding of Long-Term, Naturalistic Human Neural Recordings | 2016 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings. | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages | 2024 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |
| Decoding speech intent from non-frontal cortical areas | 2025 |  |

## spelled-letter-avsr-test-protocol

- Table: [`spelled-letter-avsr-test-protocol.csv`](spelled-letter-avsr-test-protocol.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Visual and audio-visual speech decoders (lip or face video in, speech units, letters or words out) first public before 1995-03, from collection records whose title or component text names lip, lipreading, speechreading, visual or audio-visual speech, face or mouth, plus every decoder the target cites; merged by real title; perception, memory, clinical and production studies without a decoder excluded; target excluded. Dates against the target (1994-09): prior before 1994-03, [concurrent] 1994-03 to 1995-03, [later] after. Classified by the test protocol: number of test speakers, held-out material (repetitions, sequences, speakers) and test size. Boundary: a study counts as speaker-independent only when a test speaker is absent from training.
- Used in: [See me, hear me: integrating automatic speech recognition and lip-reading](../../reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip-reading of Japanese Vowels Using Neural Networks | 1990 |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| doi-10.1109-icassp.1993.319179 | 1993 |  |
| cited:goldschen-1993-thesis | 1993 |  |
| cited:mase-pentland-1991 | 1991 |  |
| cited:petajan-1984 | 1984 |  |
| cited:silsbee-bovik-1993 | 1993 |  |
| doi-10.1109-ijcnn.1992.226994 | 1992 |  |
| cited:yuhas-1989 | 1989 |  |
| doi-10.1109-icassp.1996.543250 | 1996 |  |
| doi-10.1109-icassp.1994.389567 | 1994 |  |

## spelling-language-model-contribution-test

- Table: [`spelling-language-model-contribution-test.csv`](spelling-language-model-contribution-test.csv) (6960 slot-filled, 19 pattern match, usual design in 12, 8 read in full)
- Inclusion rule: Setting (one definition for both topics, the same as the published spelling-language-assistance table): text entry by spelling, any signal type, systems built or tested (reviews and corpora excluded), versions merged by title and reports of one experiment merged; LIS as the target defines it, by function, with LIS or ALS users counted together. Target first public 2013-12 (online 2013-12-26); prior = first public before 2013-06-26; [concurrent] 2013-06-26 to 2014-06-26; [later] after. Design compared here: whether a language-assisted speller measures the language model's contribution against a condition without it (a uniform prior, a 0-gram model or a non-predictive speller), online or offline, and whether people with LIS or ALS used it. Boundary: studies known only from Table 1 of the later review (Speier 2016) are classified by that table, where a missing improvement value means no comparison with a method without a language model or no numerical data.
- Used in: [Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome](../../reviews/brain-computer-interface-with-language-model-electroencephalography-fusion-for-locked-in-syndrome/)

## spelling-rate-and-error-metrics

- Table: [`spelling-rate-and-error-metrics.csv`](spelling-rate-and-error-metrics.csv) (6960 slot-filled, 0 pattern match, usual design in 7, 2 read in full)
- Inclusion rule: Setting (one definition for all four topics): text entry by spelling, in any signal type in the wiki (neural, EMG, EOG, EPG, video, ultrasound and others): studies whose full text, reference list removed, names a speller, letter-by-letter entry, or spelling out words, letters or sentences. Boundary: acoustic-only systems are out of scope; mentions in related work, reviews and unrelated uses of 'spelling' enter, so every count is an upper bound (pattern match); versions are counted once; the target's three versions are excluded; the usual approach is counted at the target's time (ledger year 2022 or earlier, target first public 2022-11). Design compared: the metric reported for the speller: information transfer rate or bits per minute, characters per minute, words per minute, character error rate, word error rate. A study counts under every metric its text names.
- Used in: [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../../reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/)

## text-and-video-to-speech-evaluation

- Table: [`text-and-video-to-speech-evaluation.csv`](text-and-video-to-speech-evaluation.csv) (6960 slot-filled, 9 pattern match, usual design in 6, 4 read in full)
- Inclusion rule: Same population as M06 text-and-video-to-speech-decoder; classify from the full text how synthesized speech is evaluated: SyncNet lip-sync scores (LSE-C/LSE-D), length-weighted mel-cepstral distortion (MCD-DTW-SL), listener or opinion tests, ASR WER and speaker similarity. Boundary: a study counts under every protocol its text names (upper bound); versions once.
- Used in: [LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech](../../reviews/lipadapter-text-to-video-alignment-is-all-you-need-for-lip-to-speech/), [Read My Lips: Context-aware Lip Reading Using Language and Audio-Visual Models](../../reviews/read-my-lips-context-aware-lip-reading-using-language-and-audio-visual-models/), [VSpeechLM: A Visual Speech Language Model for Visual Text-to-Speech Task](../../reviews/vspeechlm-a-visual-speech-language-model-for-visual-text-to-speech-task/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading |  |  |
| Towards Accurate Lip-to-Speech Synthesis in-the-Wild | 2023 |  |
| VSpeechLM: A Visual Speech Language Model for Visual Text-to-Speech Task | 2025 |  |
| FunCineForge: A Unified Dataset Toolkit and Model for Zero-Shot Movie Dubbing in Diverse Cinematic Scenes | 2026 |  |
| DiFlowDubber: Discrete Flow Matching for Automated Video Dubbing via Cross-Modal Alignment and Synchronization | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech | 2026 |  |
| LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech | 2026 |  |

## thinking-out-loud-inner-speech-partition-unit

- Table: [`thinking-out-loud-inner-speech-partition-unit.csv`](thinking-out-loud-inner-speech-partition-unit.csv) (6960 slot-filled, 23 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Decoders evaluated on the Thinking Out Loud four-word inner-speech recordings (Nieto et al., OpenNeuro ds003626), any decoder and any condition subset; versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded. prior = first public before 2025-10-07; [concurrent] 2025-10-07 to 2026-10-07 (target first public 2026-04-07, Research Square v1); [later] after 2026-10-07. van den Berg et al. 2021 (EEGNet, cited by the target) has no source text and is counted as prior, unclassified for partition. Design compared: the stated unit of the train/test partition: trials within each participant (k-fold on trials), held-out participants, or no stated unit (segments or samples may share a trial across train and test). Boundary: a study that states both a trial-level and a held-out-subject protocol counts under its first-reported headline.
- Used in: [A hybrid neural network based on the small-world network for inner speech recognition](../../reviews/a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/), [Constructing differential entropy feature graphs with prior knowledge for inner-speech EEG analysis using a pyramid GCN model](../../reviews/constructing-differential-entropy-feature-graphs-with-prior-knowledge-for-inner-speech-eeg-analysis/), [EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model](../../reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea/), [Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation](../../reviews/ensemble-machine-learning-model-for-inner-speech-recognition-a-subject-specific-investigation/), [Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface](../../reviews/exploring-inter-trial-coherence-for-inner-speech-classification-in-eeg-based-brain-computer-interfac/), [Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM)](../../reviews/inner-speech-classification-based-on-electroencephalography-eeg-signals-and-support-vector-machine-s/), [Inner Speech Classification Using Deep Learning Techniques for EEG-Based Brain-Computer Interfaces](../../reviews/inner-speech-classification-using-deep-learning-techniques-for-eeg-based-brain-computer-interfaces/), [Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects](../../reviews/stochasticity-as-a-solution-for-overfitting-a-new-model-and-comparative-study-on-non-invasive-eeg-pr/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Inner speech recognition through electroencephalographic signals |  |  |
| Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation |  |  |
| BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding | 2026 |  |
| Constructing differential entropy feature graphs with prior knowledge for inner-speech EEG analysis using a pyramid GCN model | 2026 |  |
| Exploring inter-trial coherence for inner speech classification in EEG-based brain-computer interface |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM) | 2022 |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach | 2026 |  |
| Stochasticity as a solution for overfitting-A new model and comparative study on non-invasive EEG prospects | 2025 |  |
| STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition | 2025 |  |
| A hybrid neural network based on the small-world network for inner speech recognition | 2024 |  |
| Researching The Viability of Speech Imagery as a BCI Paradigm | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model (v3; 2 approved with reservations) | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition | 2025 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |
| Does spoken speech teach imagined speech? Leakage-controlled linear baselines on three public datasets (sEMG + EEG) |  |  |
| Does spoken speech teach imagined speech? Leakage-controlled linear baselines on three public datasets (sEMG + EEG) | 2026 |  |
| Constructing differential entropy feature graphs with prior knowledge for inner-speech EEG analysis using a pyramid GCN model | 2026 |  |
| Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects | 2025 |  |
| Stochasticity as a solution for overfitting: non-invasive EEG imagined speech | 2025 |  |

## ultrasound-recognition-test-condition

- Table: [`ultrasound-recognition-test-condition.csv`](ultrasound-recognition-test-condition.csv) (6960 slot-filled, 38 pattern match, usual design in 7, 8 read in full)
- Inclusion rule: Ultrasound tongue recognizers (with or without lip video) that output phones, words or sentences as text and report a recognition score; reviews, synthesis studies without a scored recognition or phonetic-decoding step, phonetics or clinical studies, place-of-articulation classifiers without text output and non-ultrasound studies excluded; versions merged by title; dated against the target's first public date 2017-03 (prior before 2016-09, [concurrent] 2016-09 to 2017-09). Classified by the articulation of the test data (vocalized, silent or both), the number of speakers a model is trained and tested on, and the image features.
- Used in: [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../../reviews/feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/), [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../../reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/), [Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface](../../reviews/visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Updating the silent speech challenge benchmark with deep learning |  |  |
| Denoising convolutional autoencoder based B-mode ultrasound tongue image feature extraction |  |  |
| Silent versus modal multi-speaker speech recognition from ultrasound and video |  |  |
| Exploiting Cross-domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech Recognition |  |  |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Updating the Silent Speech Challenge benchmark with deep learning | 2018 |  |
| doi-10.1109-ojemb.2024.3374966 | 2024 |  |
| Silent speech recognition using visual cascading fusion of tongue-lip movements based on pre-trained and fine-tuned model | 2025 |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video |  |  |
| SSR7000: A Synchronized Corpus of Ultrasound Tongue Imaging for End-to-End Silent Speech Recognition |  |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video |  |  |
| Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface | 2011 |  |
| isca-florescu10 |  |  |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 |  |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 |  |
| Exploiting Cross-Domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech | 2023 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition   from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| isca-hueber08b_interspeech |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| isca-hueber09_interspeech |  |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| End-to-End Deep Learning Speech Recognition Model for Silent Speech Challenge |  |  |
| Silent versus modal multi-speaker speech recognition from ultrasound and video | 2021 |  |
| isca-ribeiro21_interspeech |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks | 2023 |  |
| Towards Robust Ultrasound-based Silent Speech Recognition: Learning Physics-Aware and Context-Rich Representations | 2026 |  |
| Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging | 2011 |  |
| Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |

## ultrasound-to-speech-output-evaluation

- Table: [`ultrasound-to-speech-output-evaluation.csv`](ultrasound-to-speech-output-evaluation.csv) (6960 slot-filled, 51 pattern match, usual design in 21, 3 read in full)
- Inclusion rule: Include studies that synthesize speech or acoustic features from ultrasound tongue images (with or without lip video) and evaluate the output; classify the output measures used (MCD or other spectral distance, MUSHRA or MOS ratings, listener transcription or identification, ASR on the synthesized speech). Boundary: exclude recognition-only studies, contour tracking and reviews (they inflate the pattern match, an upper bound); count versions once by key.
- Used in: [3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces](../../reviews/3d-convolutional-neural-networks-for-ultrasound-based-silent-speech-interfaces/), [Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks](../../reviews/adaptation-of-tongue-ultrasound-based-silent-speech-interfaces-using-spatial-transformer-networks/), [Conformer-based Ultrasound-to-Speech Conversion](../../reviews/conformer-based-ultrasound-to-speech-conversion/), [DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface](../../reviews/dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface/), [Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface](../../reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface/), [Exploring Language Dependency in Ultrasound-to-Speech Synthesis](../../reviews/exploring-language-dependency-in-ultrasound-to-speech-synthesis/), [Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks](../../reviews/improved-processing-of-ultrasound-tongue-videos-by-combining-convlstm-and-3d-convolutional-networks/), [Improving Neural Silent Speech Interface Models by Adversarial Training](../../reviews/improving-neural-silent-speech-interface-models-by-adversarial-training/), [Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training](../../reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training/), [Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input](../../reviews/speech-synthesis-from-text-and-ultrasound-tongue-image-based-articulatory-input/), [Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM](../../reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm/), [Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface](../../reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int/), [Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers](../../reviews/tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers/), [Ultra2Speech - A Deep Learning Framework for Formant Frequency Estimation and Tracking from Ultrasound Tongue Images](../../reviews/ultra2speech-a-deep-learning-framework-for-formant-frequency-estimation-and-tracking-from-ultrasound-tongue-images/), [Voice Activity Detection for Ultrasound-based Silent Speech Interfaces using Convolutional Neural Networks](../../reviews/voice-activity-detection-for-ultrasound-based-silent-speech-interfaces-using-convolutional-neural-networks/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis |  |  |
| TaL: a synchronised multi-speaker corpus of ultrasound tongue imaging, audio, and lip videos |  |  |
| 3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces |  |  |
| Improving Neural Silent Speech Interface Models by Adversarial Training |  |  |
| Voice Activity Detection for Ultrasound-based Silent Speech Interfaces using Convolutional Neural Networks |  |  |
| Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input |  |  |
| Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging |  |  |
| Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound-Based Silent Speech Interfaces | 2020 |  |
| doi-10.1609-aaai.v35i16.17693 | 2021 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| doi-10.21437-ssw-2023-36 | 2023 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface | 2007 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis | 2020 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces |  |  |
| Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers | 2026 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Ultra2Speech -- A Deep Learning Framework for Formant Frequency Estimation and Tracking from Ultrasound Tongue Images |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Exploring Language Dependency in Ultrasound-to-Speech Synthesis | 2025 |  |
| On the Role of the Tongue Region in Ultrasound-to-Acoustic Mapping | 2026 |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |

## ultrasound-to-speech-test-partition

- Table: [`ultrasound-to-speech-test-partition.csv`](ultrasound-to-speech-test-partition.csv) (6960 slot-filled, 51 pattern match, usual design in 10, 6 read in full)
- Inclusion rule: Ultrasound-to-acoustic mapping studies (same population as the M05 topic); design compared: results reported on utterances held out from training (a stated test, held-out or listening-test set disjoint from training). Boundary: a study counts only when its own experiments state the partition; related-work mentions do not count; versions count once.
- Used in: [SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks](../../reviews/sottovoce/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis |  |  |
| TaL: a synchronised multi-speaker corpus of ultrasound tongue imaging, audio, and lip videos |  |  |
| 3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces |  |  |
| Improving Neural Silent Speech Interface Models by Adversarial Training |  |  |
| Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input |  |  |
| Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging |  |  |
| Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound-Based Silent Speech Interfaces | 2020 |  |
| doi-10.1587-transinf.2021edp7090 | 2021 |  |
| doi-10.1609-aaai.v35i16.17693 | 2021 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| doi-10.21437-ssw-2023-36 | 2023 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface | 2007 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis | 2020 |  |
| isca-csapo20b_interspeech |  |  |
| isca-hueber08_interspeech |  |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces |  |  |
| Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers | 2026 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |

## ultrasound-tongue-speaker-split

- Table: [`ultrasound-tongue-speaker-split.csv`](ultrasound-tongue-speaker-split.csv) (6960 slot-filled, 148 pattern match, usual design in 48, 4 read in full)
- Inclusion rule: Include studies whose ledger lists ultrasound imaging as an input modality and classify by full-text pattern (reference list removed where the script detects it) whether evaluation holds out speakers (speaker-independent, unseen or held-out speakers, leave-one-speaker-out, cross-speaker) or trains and tests within the same speakers (speaker-dependent, single-speaker). Boundary: mentions in related work and reviews count as pattern matches (upper bound); a study counts under every split it reports; versions count once by key.
- Used in: [Convolutional Neural Network-Based Age Estimation Using B-Mode Ultrasound Tongue Image](../../reviews/convolutional-neural-network-based-age-estimation-using-b-mode-ultrasound-tongue-image/), [Speaker-independent Classification of Phonetic Segments from Raw Ultrasound in Child Speech](../../reviews/speaker-independent-classification-of-phonetic-segments-from-raw-ultrasound-in-child-speech/)

## ultrasound-tongue-tracker-cross-corpus-test

- Table: [`ultrasound-tongue-tracker-cross-corpus-test.csv`](ultrasound-tongue-tracker-cross-corpus-test.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Include methods or tool evaluations that extract or track the tongue surface (contour, segmentation mask, keypoints or speckle-tracked surface points) from ultrasound tongue images, any year, classified by whether the test data come from a corpus or device not used in training. Boundary: exclude phonetic studies that only use traced contours as measurements, decoders that consume contours or images, reviews and datasets, MRI or camera segmentation, and contour prediction from non-ultrasound inputs; count versions once by title.
- Used in: [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../../reviews/ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Contour-based 3D tongue motion visualization using ultrasound image sequences |  |  |
| BowNet: Dilated Convolution Neural Network for Ultrasound Tongue Contour Extraction |  |  |
| Transfer Learning for Ultrasound Tongue Contour Extraction with Different Domains |  |  |
| A CNN-based tool for automatic tongue contour tracking in ultrasound images |  |  |
| IrisNet: Deep Learning for Automatic and Real-time Tongue Contour Tracking in Ultrasound Video Data using Peripheral Vision |  |  |
| Deep Learning for Automatic Tracking of Tongue Surface in Real-time Ultrasound Videos, Landmarks instead of Contours |  |  |
| UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions | 2025 |  |
| DUALCO-TRAIN: CROSS-DATASET ULTRASOUND TONGUE SEGMENTATION UNDER EXTREME DATA SCARCITY | 2026 |  |
| Tongue Tracking in Ultrasound Images using EigenTongue Decomposition and Artificial Neural Networks |  |  |
| Beyond the Edge: Markerless Pose Estimation of Speech Articulators from Ultrasound and Camera Images Using DeepLabCut | 2022 |  |
| Error analysis of extracted tongue contours from 2D ultrasound images | 2015 |  |
| Tongue Tracking in Ultrasound Images using EigenTongue Decomposition and Artificial Neural Networks |  |  |
| Robust tongue tracking in ultrasound images: a multi-hypothesis approach | 2015 |  |
| 3d tongue motion visualization based on ultrasound image sequences | 2014 |  |
| Improving ultrasound pose estimation accuracy by training on co-registered EMA data | 2024 |  |

## unl-conicet-model-selection-and-split

- Table: [`unl-conicet-model-selection-and-split.csv`](unl-conicet-model-selection-and-split.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders evaluated on the UNL-CONICET imagined-speech EEG recordings (Pressel Coretto et al. 2017; five Spanish vowels, six Spanish words, 15 participants, six electrodes), any class set; versions merged by title; reviews, dataset descriptions without a decoder, subject identification and decoders on other recordings excluded; every decoder on these recordings that the target cites is checked against the same rule. Design compared: how the test data are separated from the data used to choose hyperparameters and architecture (nested cross-validation; held-out selection split stated; selection data not stated) and the test protocol (per-subject k-fold; repeated random split; leave-one-subject-out). Boundary: early stopping on a validation split alone does not count as stated selection data for the architecture. prior = first public before 2021-09; [concurrent] 2021-09 to 2022-09 (target first public 2022-03); [later] after 2022-09.
- Used in: [Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible](../../reviews/rethinking-the-methods-and-algorithms-for-inner-speech-decoding-and-making-them-reproducible/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Classification of Imagined Speech Using Siamese Neural Network |  |  |
| Interpreting Imagined Speech Waves with Machine Learning techniques |  |  |
| Inner speech recognition through electroencephalographic signals |  |  |
| Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication |  |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| doi-10.21437-interspeech.2024-1289 |  |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Imagined Speech Classification Using Six Phonetically Distributed Words | 2022 |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making It Reproducible | 2022 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods |  |  |
| Researching The Viability of Speech Imagery as a BCI Paradigm | 2026 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible | 2022 |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Ma | 2024 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods | 2021 |  |

## video-to-speech-output-evaluation

- Table: [`video-to-speech-output-evaluation.csv`](video-to-speech-output-evaluation.csv) (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)
- Inclusion rule: Include studies that synthesize a speech waveform from talking-face or lip video (the population of the M06 video-to-speech-synthesis table) and compare how the synthesized speech is evaluated: human listener or opinion tests, ASR word error on the synthesized speech, and tests on speakers unseen in training. Boundary: audio-visual enhancement with noisy audio at test, talking-head generation, text-only lip reading and video-to-text-to-TTS pipelines excluded; a study counts under every protocol its full text names (upper bound, related-work mentions included); versions counted once.
- Used in: [Audio-visual video-to-speech synthesis with synthesized input audio](../../reviews/audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/), [Beyond Intelligibility: Minute-Long Lip-to-Speech](../../reviews/beyond-intelligibility-minute-long-lip-to-speech/), [End-to-End Video-to-Speech Synthesis Using Generative Adversarial Networks](../../reviews/end-to-end-video-to-speech-synthesis-using-generative-adversarial-networks/), [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../../reviews/fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/), [Generating Intelligible Audio Speech From Visual Speech](../../reviews/generating-intelligible-audio-speech-from-visual-speech/), [Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed](../../reviews/harnessing-ai-for-speech-reconstruction-using-multi-view-silent-video-feed/), [Hierarchical Codec Diffusion for Video-to-Speech Generation](../../reviews/hierarchical-codec-diffusion-for-video-to-speech-generation/), [Improved Speech Reconstruction from Silent Video](../../reviews/improved-speech-reconstruction-from-silent-video/), [Large-scale unsupervised audio pre-training for video-to-speech synthesis](../../reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis/), [Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis](../../reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis/), [Lip-to-Speech Synthesis in the Wild with Multi-task Learning](../../reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning/), [Lip to Speech Synthesis with Visual Context Attentional GAN](../../reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan/), [LipDiffuser: Lip-to-Speech Generation with Conditional Diffusion Models](../../reviews/lipdiffuser-lip-to-speech-generation-with-conditional-diffusion-models/), [Lipper: Synthesizing Thy Speech using Multi-View Lipreading](../../reviews/lipper-synthesizing-thy-speech-using-multi-view-lipreading/), [LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading](../../reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading/), [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../../reviews/lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/), [NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing](../../reviews/naturall2s-end-to-end-high-quality-multispeaker-lip-to-speech-synthesis-with-differential-digita/), [On the Audio-visual Synchronization for Lip-to-Speech Synthesis](../../reviews/on-the-audio-visual-synchronization-for-lip-to-speech-synthesis/), [Reconstructing intelligible audio speech from visual speech features](../../reviews/reconstructing-intelligible-audio-speech-from-visual-speech-features/), [RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling](../../reviews/resound-speech-reconstruction-from-silent-videos-via-acoustic-semantic-decomposed-modeling/), [RobustL2S: Speaker-Specific Lip-to-Speech Synthesis exploiting Self-Supervised Representations](../../reviews/robustl2s-speaker-specific-lip-to-speech-synthesis-exploiting-self-supervised-representations/), [SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis](../../reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis/), [SVTS: Scalable Video-to-Speech Synthesis](../../reviews/svts-scalable-video-to-speech-synthesis/), [Towards Accurate Lip-to-Speech Synthesis in-the-Wild](../../reviews/towards-accurate-lip-to-speech-synthesis-in-the-wild/), [V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow](../../reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow/), [VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion](../../reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion/), [Vid2speech: Speech Reconstruction from Silent Video](../../reviews/vid2speech-speech-reconstruction-from-silent-video/), [Video-Driven Speech Reconstruction using Generative Adversarial Networks](../../reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks/), [Zero-Shot Personalized Lip-to-Speech Synthesis with Face Image Based Voice Control](../../reviews/zero-shot-personalized-lip-to-speech-synthesis-with-face-image-based-voice-control/)

## video-to-speech-speaker-held-out-test

- Table: [`video-to-speech-speaker-held-out-test.csv`](video-to-speech-speaker-held-out-test.csv) (6960 slot-filled, 165 pattern match, usual design in 78, 5 read in full)
- Inclusion rule: Include the video-to-speech population of components/M06/video-to-speech-synthesis (speech waveform synthesized from talking-face or lip video, audio muted at test) and count, from the full text with the reference list removed, the evaluation protocols named: a test on speakers held out of training (unseen, speaker-independent, speaker-disjoint, out-of-domain speakers), listener or opinion-score tests, ASR WER on the output, and repeated runs over seeds. Boundary: a study counts under every protocol its text names (upper bound; related-work mentions included); enhancement with noisy audio at test, talking-head generation and video-to-text-to-speech pipelines excluded; versions counted once.
- Used in: [Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading](../../reviews/cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading/), [Let There Be Sound: Reconstructing High Quality Speech from Silent Videos](../../reviews/let-there-be-sound-reconstructing-high-quality-speech-from-silent-videos/), [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../../reviews/lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/), [LipSody: Lip-to-Speech Synthesis with Enhanced Prosody Consistency](../../reviews/lipsody-lip-to-speech-synthesis-with-enhanced-prosody-consistency/), [Speaker disentanglement in video-to-speech conversion](../../reviews/speaker-disentanglement-in-video-to-speech-conversion/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild | 2022 | Table 3 caption; Supplement A.1.1 |

## voiced-emg-to-speech-benchmark

- Table: [`voiced-emg-to-speech-benchmark.csv`](voiced-emg-to-speech-benchmark.csv) (6960 slot-filled, 23 pattern match, usual design in 11, 3 read in full)
- Inclusion rule: Include studies that synthesize speech from vocalized (audible) surface EMG and report a word error rate of the synthesized speech, by ASR or listener transcription. Boundary: silent-EMG-only results belong to silent-emg-voicing-benchmark; recognition-only (EMG-to-text) studies are excluded; tests on synthetic EMG are recorded as a design value, not as a benchmark result; versions once.
- Used in: [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../../reviews/confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/)

## wearable-sensor-word-test-split

- Table: [`wearable-sensor-word-test-split.csv`](wearable-sensor-word-test-split.csv) (6960 slot-filled, 143 pattern match, usual design in 65, 3 read in full)
- Inclusion rule: Word or command classification studies whose ledger names a wearable non-acoustic sensor on the face or neck (strain, piezo or triboelectric sensor, surface EMG, accelerometer); the design compared is how test samples are separated from training samples: speaker-disjoint, session- or day-disjoint, or a random or per-class sample split. Boundary: a paper counts under every split it reports; reviews and acoustic-only studies are excluded when read.
- Used in: [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../../reviews/a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/), [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../../reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/), [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../../reviews/an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/), [Decoding lip language using triboelectric sensors with deep learning](../../reviews/decoding-lip-language-using-triboelectric-sensors-with-deep-learning/), [Knowledge Distilled Ensemble Model for sEMG-based Silent Speech Interface](../../reviews/knowledge-distilled-ensemble-model-for-semg-based-silent-speech-interface/), [Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor](../../reviews/machine-learning-methods-for-automatic-silent-speech-recognition-using-a-wearable-graphene-strain-ga/), [Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm](../../reviews/silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith/), [SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition](../../reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition/), [Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition](../../reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition/), [Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography](../../reviews/towards-optimizing-electrode-configurations-for-silent-speech-recognition-based-on-high-density-surf/), [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../../reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/), [Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces](../../reviews/ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in/), [Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones](../../reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho/)

## whisper-conversion-evaluation

- Table: [`whisper-conversion-evaluation.csv`](whisper-conversion-evaluation.csv) (6960 slot-filled, 60 pattern match, usual design in 26, 4 read in full)
- Inclusion rule: Same population as M02/whisper-to-normal-training-pairing (whispered, murmured or alaryngeal speech converted to voiced speech audio); classify how the converted speech is evaluated: listener quality ratings (MOS, CMOS, MUSHRA), spectral distance to a paired reference (MCD), ASR word or character error rate, or listener transcription. Boundary: a study counts under every measure it reports; measures named only in related work do not count; versions counted once.
- Used in: [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../../reviews/advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/), [NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models](../../reviews/nam-to-speech-conversion-with-multitask-enhanced-autoregressive-models/), [WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions](../../reviews/wesper-zero-shot-and-realtime-whisper-to-normal-voice-conversion-for-whisper-based-speech-interactions/)

## within-session-evaluation

- Table: [`within-session-evaluation.csv`](within-session-evaluation.csv) (6960 slot-filled, 27 pattern match, usual design in 8, 3 read in full)
- Inclusion rule: Broad ledger matches for EEG speech alignment or session evaluation. Match counts are discovery candidates, not full-text confirmed prevalence.
- Used in: [Distilling articulatory EMG for EEG-only recognition of spoken and silently articulated words](../../reviews/distilling-articulatory-emg-for-eeg-only-recognition-of-spoken-and-silently-articulated-words/), [Recovering Intention from Distorted Speech in Patients Using EEG](../../reviews/recovering-intention-from-distorted-speech-in-patients-using-eeg/)

## word-lipreading-baseline-and-run-spread

- Table: [`word-lipreading-baseline-and-run-spread.csv`](word-lipreading-baseline-and-run-spread.csv) (6960 slot-filled, 249 pattern match, usual design in 50, 5 read in full)
- Inclusion rule: Word-level lip-reading decoders (visual-only or audio-visual) reporting top-1 accuracy on English LRW or on Mandarin LRW-1000 (CAS-VSR-W1K), merged by real title, plus every decoder the target cites; candidates are the records whose title or component text names LRW, lip reading in the wild, LRW-1000 or CAS-VSR-W1K, the main-text LRW matches of the earlier word-level population, and the target reference list. Boundary: sentence-level systems that use LRW only for pre-training, keyword spotting, synthesis, enhancement, forgery detection, other-language corpora, datasets without a decoder and surveys are excluded; works with no source text are decided on the citing paper's description. Classified by whether the reported LRW or LRW-1000 accuracy carries a spread over training runs or seeds. Boundary: plus-minus signs, standard deviations and averages used for normalisation, augmentation ranges or synchronisation offsets are not a run spread.
- Used in: [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../../reviews/a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/), [SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer](../../reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries |  |  |
| Lip Reading in the Wild |  |  |
| Lip Reading Sentences in the Wild |  |  |
| Deep word embeddings for visual speech recognition |  |  |
| End-to-End Audiovisual Speech Recognition |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild |  |  |
| Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading |  |  |
| Lip Reading with Hahn Convolutional Neural Networks |  |  |
| On the Importance of Video Action Recognition for Visual Lipreading |  |  |
| Learning from Videos with Deep Convolutional LSTM Networks |  |  |
| Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading |  |  |
| MobiVSR: A Visual Speech Recognition Solution for Mobile Devices |  |  |
| Multi-Grained Spatio-temporal Modeling for Lip-reading |  |  |
| Towards Pose-invariant Lip-Reading |  |  |
| Discriminative Multi-modality Speech Recognition |  |  |
| Lipreading using Temporal Convolutional Networks |  |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition |  |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| Deformation Flow Based Two-Stream Network for Lip Reading |  |  |
| Mutual Information Maximization for Effective Lip Reading |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading |  |  |
| Towards Practical Lipreading with Distilled and Efficient Models |  |  |
| Lip-reading with Densely Connected Temporal Convolutional Networks |  |  |
| Learn an Effective Lip Reading Model without Pains |  |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision |  |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading |  |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions |  |  |
| Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  |  |
| Lip-Listening: Mixing Senses to Understand Lips using Cross Modality Knowledge Distillation for Word-Based Models |  |  |
| Training Strategies for Improved Lip-reading |  |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition |  |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices |  |  |
| Another Point of View on Visual Speech Recognition |  |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms |  |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy |  |  |
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| Multi-Temporal Lip-Audio Memory for Visual Speech Recognition |  |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization |  |  |
| Text Extraction and Translation Through Lip Reading using Deep Learning |  |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| RAL: Redundancy-Aware Lipreading Model Based on Differential Learning with Symmetric Views |  |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks |  |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling |  |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model |  |  |
| Lightweight Operations for Visual Speech Recognition |  |  |
| TD3Net: A temporal densely connected multi-dilated convolutional network for lipreading |  |  |
| Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction |  |  |
| InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition |  |  |
| Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource |  |  |
| End-to-End Audio-Visual Learning for Cochlear Implant Sound Coding Simulations in Noisy Environments |  |  |
| Designing Practical Models for Isolated Word Visual Speech Recognition |  |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations |  |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition |  |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results |  |  |
| DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CTC Loss |  |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading |  |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation |  |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers |  |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading |  |  |
| Combining Residual Networks with LSTMs for Lipreading |  |  |
| Learning to lip read words by watching videos (Chung and Zisserman, CVIU 2018) |  |  |
| Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features |  |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion |  |  |
| Lip reading in profile (Chung and Zisserman, BMVC 2017), cited [27] |  |  |
| How to use time information effectively? Combining with time shift module for lipreading (Hao et al., ICASSP 2021), cited [29] |  |  |
| The collaboration of 3D convolutions and CRO-TSM in lipreading (Xiang et al., ICASSP 2024), cited [31] |  |  |
| LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition |  |  |
| Accurate and resource-efficient lipreading with EfficientNetV2 and Transformers (Koumparoulis and Potamianos, ICASSP 2022) |  |  |
| A lip reading method based on 3D convolutional vision transformer (Wang, Pu and Chen, IEEE Access 2022) |  |  |
| Lipreading model based on whole-part collaborative learning (Tian et al., ICASSP 2022) |  |  |
| CroMM-VSR: Cross-modal memory augmented visual speech recognition (Kim et al., IEEE TMM 2021) |  |  |
