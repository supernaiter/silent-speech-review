# M05 Sensing

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## active-acoustic-sensor-placement-and-audio-stream

- Table: [`active-acoustic-sensor-placement-and-audio-stream.csv`](active-acoustic-sensor-placement-and-audio-stream.csv) (7329 slot-filled, 22 pattern match, usual design in 12, 3 read in full)
- Inclusion rule: Same population as active-acoustic-speech-sensing (emitted near-ultrasonic or ultrasonic signal, reflection decoded for speech or mouth state); the design compared is where the transducers sit (in-ear, earphone or headphone; glasses or headset; smartphone or loudspeaker) and whether a voiced or whispered audio stream is fused with the echo. Boundary: a study counts under every design its full text names (upper bound); surveys and datasets count as pattern matches only.
- Used in: [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../../reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/)

## active-acoustic-speech-sensing

- Table: [`active-acoustic-speech-sensing.csv`](active-acoustic-speech-sensing.csv) (7329 slot-filled, 22 pattern match, usual design in 16, 3 read in full)
- Inclusion rule: Studies that emit an acoustic signal (near-ultrasonic or ultrasonic, from a loudspeaker, earphone or transducer) and decode speech, silent speech or mouth state from its reflection or Doppler shift off the lips, face, jaw or vocal tract, captured by a microphone. Boundary: B-mode ultrasound tongue imaging, RF radar, Wi-Fi and laser sensing are excluded when read; reviews and datasets without a decoding result count as pattern matches only; versions of one study count once.
- Used in: [End-to-End Silent Speech Recognition with Acoustic Sensing](../../reviews/end-to-end-silent-speech-recognition-with-acoustic-sensing/), [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../../reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/), [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../../reviews/sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/)

| Paper | Year | Evidence |
| --- | --- | --- |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  | Sec. 4.2 |
| M2SILENT: Enabling Multi-user Silent Speech Interactions via Multi-directional Speakers in Shared Spaces |  | Sec. 5 |
| SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces | 2026 | Abstract, Table 3 |
| Multimodal Speech Recognition with Ultrasonic Sensors |  | Sec. 5.1, Table 1 |

## articulator-point-sensor-subset

- Table: [`articulator-point-sensor-subset.csv`](articulator-point-sensor-subset.csv) (7329 slot-filled, 328 pattern match, usual design in 12, 8 read in full)
- Inclusion rule: Decoders that recognise or classify speech units (phonemes, words, phrases, sentences) from measured articulator point tracking (electromagnetic articulography coils, X-ray microbeam pellets, or magnets on the articulators sensed by magnetometers), alone or with audio, classified by whether they compare subsets of their articulator sensors by decoding accuracy. Boundary: acoustic input at test with articulation used only in training, acoustic-to-articulatory inversion, synthesis or animation from articulation, phonetic and motor analyses without a decoder, corpora, tools, reviews, and non-point-tracking signals (surface EMG, video, radar, neural recordings) are excluded; surface-EMG subset studies are named only as cross-signal comparisons. Versions merged by title and counted once. Decoders the target cites are added when absent from the collection. Prior = first public before 2015-05 (target first public 2015-11, journal online-first); [concurrent] 2015-05 to 2016-05; [later] after 2016-05.
- Used in: [An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification](../../reviews/an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification/), [Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition](../../reviews/determining-an-optimal-set-of-flesh-points-on-tongue-lips-and-jaw-for-continuous-silent-speech-r/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Towards an Intraoral-based Silent Speech Restoration System for Post-Laryngectomy Voice Replacement | 2017 |  |
| doi-10.1044-1092-4388-2013-12-0030 | 2013 |  |
| An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification | 2016 |  |
| MagTrack: A Wearable Tongue Motion Tracking System for Silent Speech Interfaces |  |  |
| Speaker-Independent Silent Speech Recognition from Flesh-Point Articulatory Movements Using an LSTM Neural Network | 2017 |  |
| Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition |  |  |
| Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph |  |  |
| Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing | 2016 |  |
| Data Augmentation for End-to-End Silent Speech Recognition for Laryngectomees |  |  |
| Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography | 2014 |  |
| Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography |  |  |
| isca-hofe10 |  |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing | 2010 |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing | 2010 |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers | 2013 |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| A study of the effectiveness of articulatory strokes for phonemic recognition | 2011 |  |
| isca-newman10_avsp |  |  |
| Cross-Speaker Articulatory Position Data for Phonetic Feature Prediction | 2005 |  |
| Automatic Speech Recognition Experiments with Articulatory Data | 2006 |  |
| Quantifying Articulatory Distinctiveness of Vowels | 2011 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces | 2012 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces |  |  |
| Contribution of tongue lateral to consonant production | 2014 |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition | 2014 |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition |  |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training | 2015 |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training |  |  |
| Continuous Speech Recognition Using Articulatory Data | 2000 |  |
| Vowel recognition from articulatory position time-series data | 2009 |  |
| Sentence recognition from articulatory movements for silent speech interfaces | 2012 |  |
| Word recognition from continuous articulatory movement time-series data using symbolic representations | 2013 |  |
| Development of a (silent) speech recognition system for patients following laryngectomy | 2008 |  |
| Small-vocabulary speech recognition using a silent speech interface based on magnetic sensing | 2013 |  |
| Vocal tract representation in the recognition of cerebral palsied speech | 2012 |  |
| Silent speech recognition from articulatory movements using deep neural network | 2015 |  |
| Recognizing dysarthric speech due to amyotrophic lateral sclerosis with across-speaker articulatory normalization | 2015 |  |

## articulography-recognizer-sensing

- Table: [`articulography-recognizer-sensing.csv`](articulography-recognizer-sensing.csv) (7329 slot-filled, 88 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Recognizers that output phones or words as text from measured articulator point tracking (EMA coils, or magnets sensed by magnetometers as in PMA); acoustic input at test, acoustic-to-articulatory inversion, synthesis, talking heads, displays, corpora, tools and reviews excluded; versions merged by title. Prior = first public before 2010-03 (target first public 2010-09, Interspeech 2010); [concurrent] 2010-03 to 2011-03; [later] after 2011-03. Classified by how articulator movement is sensed: EMA coil tracking with reconstructed positions, or magnets on the articulators sensed by external magnetometers without position recovery (PMA).
- Used in: [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../../reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/), [Silent-Speech Command Word Recognition using Electro-Optical Stomatography](../../reviews/silent-speech-command-word-recognition-using-electro-optical-stomatography/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Speaker-Independent Silent Speech Recognition from Flesh-Point Articulatory Movements Using an LSTM Neural Network | 2017 |  |
| Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition |  |  |
| Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph |  |  |
| Data Augmentation for End-to-End Silent Speech Recognition for Laryngectomees |  |  |
| An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces | 2000 |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Automatic Speech Recognition Experiments with Articulatory Data | 2006 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces | 2012 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces |  |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition | 2014 |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition |  |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training | 2015 |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training |  |  |
| Continuous Speech Recognition Using Articulatory Data | 2000 |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary | 2017 |  |
| Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing | 2016 |  |
| doi-10.1145-3491102.3502015 |  |  |
| Advances in combined electro-optical palatography |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interface | 2025 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces |  |  |

## articulography-synthesis-sensing-comparison

- Table: [`articulography-synthesis-sensing-comparison.csv`](articulography-synthesis-sensing-comparison.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders that synthesize speech audio or acoustic synthesis parameters from measured point-tracking articulography (EMA coils, or magnets sensed by magnetometers as in PMA), classified by how the articulatory input is sensed and represented: one tracking device with its native output, two devices compared through one synthesizer, or input representations of one device compared (raw magnetometer field vs localized positions, position vs sensor orientation). Boundary: recognizers, acoustic-to-articulatory inversion, talking heads, model-only articulatory synthesizers, reviews and corpora excluded; versions merged by title; decoders the target cites are added when absent from the collection. Prior = first public before 2018-12 (target first public 2019-06, SLPAT 2019); [concurrent] 2018-12 to 2019-12; [later] after 2019-12.
- Used in: [Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface](../../reviews/permanent-magnetic-articulograph-pma-vs-electromagnetic-articulograph-ema-in-articulation-to-speech/)

## attention-weight-eeg-channel-subset

- Table: [`attention-weight-eeg-channel-subset.csv`](attention-weight-eeg-channel-subset.csv) (7329 slot-filled, 34 pattern match, usual design in 6, 2 read in full)
- Inclusion rule: Neural signal speech or tone decoding studies that shrink the recording set for the main experiment by ranking channels with trained-model attention weights (or similar attribution) and keeping a top subset, and that report a full-versus-reduced accuracy comparison. Boundary: hardware-only channel counts, exhaustive or greedy selection without attention, EMG-only electrode subsets and papers with no full-versus-reduced comparison are excluded; selecting channels with data spanning test folds or subjects is included but flagged; versions of one study count once.
- Used in: [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../../reviews/cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/), [Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization](../../reviews/decoding-chinese-speech-across-multiple-neural-conditions-via-eeg/)

## av-recognition-recording-environment

- Table: [`av-recognition-recording-environment.csv`](av-recognition-recording-environment.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Automatic speech recognizers that take video of the speaker's face or mouth (audio-visual or visual-only), output speech units and report a recognition result, first public up to 2004 and dated against the target; one label per study for where the evaluated video was recorded: controlled studio or laboratory recording; uncontrolled lighting or head movement within one indoor setting; real-use environments (office webcam, moving vehicle) compared with a studio baseline by one system; not determined. Boundary: perception studies, synthesis, corpora without a recognition result, lip tracking or analysis without recognition, speaker identification and systems without face video are excluded; artificial distortion of laboratory video counts as controlled recording.
- Used in: [Audio-Visual Speech Recognition in Challenging Environments](../../reviews/audio-visual-speech-recognition-in-challenging-environments/), [Improving Audio-Visual Speech Recognition with an Infrared Headset](../../reviews/improving-audio-visual-speech-recognition-with-an-infrared-headset/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Improvement of Three Simultaneous Speech Recognition By Using AV Integration and Scattering Theory for Humanoid |  |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| Automatic lips reading for audio-visual speech processing and recognition |  |  |
| A multiple deformable template approach for visual speech recognition |  |  |
| Lip representation by image ellipse |  |  |
| Lip-reading based on a fully automatic statistical model |  |  |
| Audio-visual speech enhancement with AVCDCN (audio-visual codebook dependent cepstral normalization) |  |  |
| See me, hear me: integrating automatic speech recognition and lip-reading |  |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database |  |  |
| Towards robust lipreading |  |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system |  |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| isca-heckmann03_avsp |  |  |
| Correcting Korean Vowel Speech Recognition Errors with Limited Lip Features |  |  |
| isca-huang03_avsp |  |  |
| Word-dependent acoustic-labial weights in HMM-based speech recognition |  |  |
| Neural Architectures for Sensor Fusion in Speech Recognition |  |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| AVICAR: audio-visual speech corpus in a car environment |  |  |
| Audio-visual continuous speech recognition using a coupled hidden Markov model |  |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Speechreading using shape and intensity information |  |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition |  |  |
| Speech recognition using motion based lipreading |  |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| isca-matthews98_avsp |  |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS |  |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| isca-movellan99_avsp |  |  |
| Noise-based audio-visual fusion for robust speech recognition |  |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Automatic speechreading of impaired speech |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| Speaker independent audio-visual database for bimodal ASR |  |  |
| Adaptive determination of audio and visual weights for automatic speech recognition |  |  |
| isca-scanlon03_avsp |  |  |
| Mutual information based visual feature selection for lipreading |  |  |
| Viseme Recognition Using Multiple Feature Matching |  |  |
| HMM-based visual speech recognition using intensity and location normalization |  |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION |  |  |
| Lip-reading of Japanese Vowels Using Neural Networks |  |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| Using Aerial and Geometric Features in Automatic Lip-reading |  |  |
| isca-yang98_avsp |  |  |
| Automatic Lipreading in the Dutch Language |  |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) |  |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES |  |  |
| Lip Location Normalized Training for Visual Speech Recognition |  |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environment? |  |  |
| Audio-Visual Speech Modeling for Continuous Speech Recognition |  |  |
| Potamianos, Luettin and Neti, Hierarchical discriminant features for audio-visual LVCSR, Proc. ICASSP 2001 |  |  |
| Huang and Chen, Consideration of Lombard effect for speechreading, Proc. MMSP 2001 |  |  |
| Heckmann, Berthommier and Kroschel, Noise adaptive stream weighting in audio-visual speech recognition, EURASIP JASP 2002 |  |  |
| Luettin, Potamianos and Neti, Asynchronous stream modeling for large vocabulary audio-visual speech recognition, Proc. ICASSP 2001 |  |  |
| Nefian et al., Dynamic Bayesian networks for audio-visual speech recognition, EURASIP JASP 2002 |  |  |
| Potamianos, Neti, Gravier, Garg and Senior, Recent advances in the automatic recognition of audiovisual speech, Proc. IEEE 2003 |  |  |
| Patterson, Gurbuz, Tufekci and Gowdy, CUAVE: a new audio-visual database for multimodal human-computer interface research, Proc. ICASSP 2002 |  |  |

## avsr-scene-context-video

- Table: [`avsr-scene-context-video.csv`](avsr-scene-context-video.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Audio-visual speech recognisers among the 371 studies whose record names audio-visual speech recognition, plus decoders the target cites and multimodal or visual-context speech recognisers that the collection lacks, dated against 2025-04 (prior before 2024-10; [concurrent] 2024-10 to 2025-10; [later] after 2025-10). Studies whose main text mentions whole frames, visual or background scenes, noise sources or CLIP were each labelled by visual input: whole-frame or scene context for spoken content; scene video of the noise source; lip, face or mouth region; or excluded (perception studies, enhancement, captioning, synthesis, wake-word spotting). For the whole population, the filmed body site recorded for each earlier recogniser (to 2023) is counted. Versions merged by real title; the target excluded.
- Used in: [Visual-Aware Speech Recognition for Noisy Scenarios](../../reviews/visual-aware-speech-recognition-for-noisy-scenarios/)

| Paper | Year | Evidence |
| --- | --- | --- |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords | 2024 |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition |  |  |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition |  |  |
| AV Taris: Online Audio-Visual Speech Recognition |  |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| arxiv-2206.07684 |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
| OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment |  |  |
| SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening |  |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| HumanOmni-Speaker: Identifying Who said What and When |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human–Robot Interaction on Edge Hardware |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |
| AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR | 2023 |  |
| An audio-visual corpus for multimodal automatic speech recognition | 2017 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge | 2026 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition | 2010 |  |
| isca-yoshida10_avsp |  |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |

## body-conducted-sensor-speech-recognition

- Table: [`body-conducted-sensor-speech-recognition.csv`](body-conducted-sensor-speech-recognition.csv) (7329 slot-filled, 82 pattern match, usual design in 2, 6 read in full)
- Inclusion rule: Speech recognizers (text output) whose test input is a skin-, bone- or tissue-conducted acoustic sensor on the talker (throat or contact microphone, bone-conduction microphone, NAM or stethoscopic microphone, accelerometer), in any speaking mode; design compared is the body site of the sensor. Boundary: enhancement or conversion without a recognizer, speaker recognition and reviews are excluded; air-microphone whisper recognizers belong to the M04 topic; multiple reports of one experiment count once; the 2004 Japanese and 2006 English versions of the target are merged.
- Used in: [Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone](../../reviews/audible-normal-speech-and-inaudible-murmur-recognition-using-nam-microphone/), [Non-Audible Murmur (NAM) Recognition](../../reviews/non-audible-murmur-nam-recognition/), [Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin](../../reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin/)

## body-conducted-sensor-with-air-microphone

- Table: [`body-conducted-sensor-with-air-microphone.csv`](body-conducted-sensor-with-air-microphone.csv) (7329 slot-filled, 123 pattern match, usual design in 71, 2 read in full)
- Inclusion rule: Speech studies that record a skin-, bone- or tissue-conducted sensor (throat or contact microphone, accelerometer, vibration sensor, NAM microphone) from the talker together with an air microphone; design compared is the body site of the conducted sensor and whether whispered or murmured input is used. Boundary: sensors only listed in related work still match the full-text pattern (upper bound); hearing devices that do not pick up the talker are excluded by reading; versions count once.
- Used in: [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../../reviews/nasovoce/)

## conformal-facial-emg-electrodes-for-silent-speech

- Table: [`conformal-facial-emg-electrodes-for-silent-speech.csv`](conformal-facial-emg-electrodes-for-silent-speech.csv) (7329 slot-filled, 5 pattern match, usual design in 15, 4 read in full)
- Inclusion rule: Surface-EMG closed-set speech classifiers (isolated words, phrases, syllables or commands; silent or voiced), classified by electrode construction: thin conformal skin patch (tattoo-like, epidermal, ultrathin film or flexible microneedle patch) against conventional gel, bar, disc or grid electrodes. Boundary: continuous recognizers, EMG-to-speech synthesis, non-EMG wearables (strain, triboelectric), non-decoders and reviews are excluded; versions count once.
- Used in: [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../../reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/), [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../../reviews/an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/)

## contactless-radar-word-recognition-sensor

- Table: [`contactless-radar-word-recognition-sensor.csv`](contactless-radar-word-recognition-sensor.csv) (7329 slot-filled, 35 pattern match, usual design in 2, 6 read in full)
- Inclusion rule: Recognition (classification or decoding) of speech items from radar or other RF sensing of the face or articulators (impulse, FMCW, SFCW or CW radar, microwave antennas, Wi-Fi channel sensing, RFID or backscatter), first public at any date, versions merged by title. Excluded: acoustic sonar and ultrasonic sensing, throat microphones, neural telemetry, articulator characterization or movement detection without speech items, voiced-speech audio recovery without recognition, datasets without a recognizer, reviews, and works the target cites that use other signals. Chronology from the first-public month: prior before 2021-02, concurrent 2021-02 to 2022-02, later after.
- Used in: [An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech](../../reviews/an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech/), [RaSSpeR: Radar-based Silent Speech Recognition](../../reviews/rassper-radar-based-silent-speech-recognition/), [Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar](../../reviews/towards-contactless-silent-speech-recognition-based-on-detection-of-active-and-visible-articulators/)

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

## depth-sensing-speech-recognition

- Table: [`depth-sensing-speech-recognition.csv`](depth-sensing-speech-recognition.csv) (7329 slot-filled, 43 pattern match, usual design in 8, 7 read in full)
- Inclusion rule: Systems classified by how depth enters the recogniser: depth fused with colour, grey-level or audio streams (a depth-only stream result may also be reported) versus depth as the sole system input; task level and speaking mode recorded per study. Population: automatic recognisers of speech content (phonemes or visemes, isolated words, digit strings, phrases or sentences) whose input includes per-frame depth or 3D facial surface data, from an active depth sensor (time-of-flight, structured light, Kinect, RealSense, TrueDepth) or from stereo reconstruction; first public before 2023-11 is prior, 2023-11 to 2024-11 is concurrent (target first public 2024-05), later than that is later. Excluded: corpora whose recognisers do not take depth, depth cameras used only for landmark or skeleton tracking, speaker or emotion recognition, clinical kinematics, synthesis and animation, perception and neural studies, surveys. Versions count once.
- Used in: [Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect](../../reviews/audio-visual-speech-recognition-incorporating-facial-depth-information-captured-by-the-kinect/), [Watch Your Mouth: Silent Speech Recognition with Depth Sensing](../../reviews/watch-your-mouth-silent-speech-recognition-with-depth-sensing/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation | 2025 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| Enhancing Multimodal Silent Speech Interfaces with Feature Selection | 2014 |  |
| A comparative study of 2D and 3D lip tracking methods for AV ASR | 2008 |  |
| 3D lip tracking and co-inertia analysis for improved robustness of audio-video automatic speech recognition | 2005 |  |
| Consonant Classification in Mandarin Based on the Depth Image Feature: A Pilot Study | 2019 |  |
| isca-tamura17_avsp |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information | 2023 |  |
| Improving the Performance of Automatic Lip-Reading Using Image Conversion Techniques | 2024 |  |
| Speech recognition using an English multimodal corpus with integrated image and depth information | 2024 |  |

## disordered-speech-recognition-input-streams

- Table: [`disordered-speech-recognition-input-streams.csv`](disordered-speech-recognition-input-streams.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Recognisers of audible disordered speech (dysarthria, articulation disorder, speech of people with severe hearing loss), first public before 2019-03, merged by real title; target excluded. Removed: intelligibility or severity assessment, kinematic or acoustic analysis, voice conversion, forced alignment, corpora without a recogniser, cued-speech recognition, neuroimaging and stimulation studies, silent-speech or neural interfaces. Added: the 9 disordered-speech recognisers the target cites that are not in the collection, assigned to a design by the target text and reference titles. Classified by input streams: audio only; audio plus video; audio plus another sensor; video-based systems also by model (HMM or deep network).
- Used in: [Exploiting Visual Features Using Bayesian Gated Neural Networks for Disordered Speech Recognition](../../reviews/exploiting-visual-features-using-bayesian-gated-neural-networks-for-disordered-speech-recognition/)

## du-in-seeg-word-channel-selection

- Table: [`du-in-seeg-word-channel-selection.csv`](du-in-seeg-word-channel-selection.csv) (7329 slot-filled, 6 pattern match, usual design in 2, 3 read in full)
- Inclusion rule: Decoders evaluated on the Du-IN sEEG 61-word reading task with per-subject models; design compared: how the channel subset is chosen (supervised ranking on labelled trials, unsupervised grouping, or the dataset's fixed subset) and from which data. Boundary: channel-selection baselines re-run inside another paper are not separate studies; reviews and papers that only cite the dataset are excluded; versions merged by title.
- Used in: [BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics](../../reviews/brainstratify-coarse-to-fine-disentanglement-of-intracranial-neural-dynamics/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals | 2024 |  |
| BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics | 2025 |  |
| A Robust Multi-Scale Framework with Test-Time Adaptation for sEEG-Based Speech Decoding | 2025 |  |
| NeuroSketch: A Practical Design Recipe for Neural Decoding | 2025 |  |
| Du-IN-v2: Unleashing the Power of Vector Quantization for Decoding Cognitive States from Intracranial Neural Signals | 2024 |  |

## ear-worn-sensor-speech-production-decoding

- Table: [`ear-worn-sensor-speech-production-decoding.csv`](ear-worn-sensor-speech-production-decoding.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders of produced speech (silently articulated, attempted, imagined, whispered or murmured words or sentences) whose sensors are worn at, in or around the ear (ear-EEG, around-ear arrays, earphone, earbud or headphone electrodes or acoustic sensors), any signal. Boundary: perception and auditory-attention decoding, speech enhancement, non-speech BCIs, reviews, datasets without a decoder and studies that only mention ear-EEG are excluded; versions count once; first public within six months of 2026-04 is concurrent.
- Used in: [HPSpeech: Silent Speech Interface for Commodity Headphones](../../reviews/hpspeech-silent-speech-interface-for-commodity-headphones/), [Large-scale training data enhances silent speech decoding with around-ear EEG](../../reviews/large-scale-training-data-enhances-silent-speech-decoding-with-around-ear-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones |  |  |
| Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning | 2025 |  |
| AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration | 2026 |  |
| Large-scale training data enhances silent speech decoding with around-ear EEG |  |  |
| Silent Speech Recognition with Wearable Magnetometers | 2025 |  |
| HPSpeech: Silent Speech Interface for Commodity Headphones |  |  |
| Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors | 2024 |  |

## ecog-speech-decoding

- Table: [`ecog-speech-decoding.csv`](ecog-speech-decoding.csv) (7329 slot-filled, 253 pattern match, usual design in 233, 3 read in full)
- Inclusion rule: Papers that decode speech units, words, sentences or acoustics from electrocorticography in humans, recorded during produced, attempted, mimed or imagined speech. Included: clinical and high-density grids, micro-ECoG, online or offline. Excluded: intracortical microelectrodes and sEEG-only studies; ECoG studies of listening only.
- Used in: [A high-performance neuroprosthesis for speech decoding and avatar control](../../reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/), [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../../reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/)

## eeg-emg-fusion-speech-decoding

- Table: [`eeg-emg-fusion-speech-decoding.csv`](eeg-emg-fusion-speech-decoding.csv) (7329 slot-filled, 30 pattern match, usual design in 11, 2 read in full)
- Inclusion rule: Include speech-decoding studies (recognition, classification or synthesis of overt, whispered, silent or imagined speech) that record scalp or around-ear EEG together with surface EMG of the speech muscles and report decoding from EEG, EMG or their combination. Boundary: studies that record EMG only to remove or measure artifacts in EEG count as pattern matches but are recorded as artifact-control designs, not fusion; non-speech EEG-EMG fusion (limb movement), reviews and datasets without decoding are excluded; versions of one study count once.
- Used in: [Distilling articulatory EMG for EEG-only recognition of spoken and silently articulated words](../../reviews/distilling-articulatory-emg-for-eeg-only-recognition-of-spoken-and-silently-articulated-words/), [Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication](../../reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun/), [Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model](../../reviews/sentence-level-silent-speech-recognition-using-a-wearable-emg-eeg-sensor-system-with-ai-driven-sensor-fusion-and-language-model/)

## emg-lip-video-fusion

- Table: [`emg-lip-video-fusion.csv`](emg-lip-video-fusion.csv) (7329 slot-filled, 20 pattern match, usual design in 2, 3 read in full)
- Inclusion rule: Include studies whose decoder (recognition, classification or speech synthesis) takes surface EMG of the speech muscles together with lip or face video as joint inputs and reports a fused result. Boundary: studies that record both but decode each separately, use a face image only for voice identity, use video only as a prediction target, or only acquire data are excluded; reviews are excluded; full-text-only matches are read in context and count only if the snippet shows a fused decoder; versions count once.
- Used in: [Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading](../../reviews/cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| AVE Speech: A Comprehensive Multi-Modal Dataset for Speech Recognition Integrating Audio, Visual, and Electromyographic Signals | 2025 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading |  |  |
| Enhancing Multimodal Silent Speech Interfaces with Feature Selection |  |  |

## emg-speech-electrode-subset

- Table: [`emg-speech-electrode-subset.csv`](emg-speech-electrode-subset.csv) (7329 slot-filled, 42 pattern match, usual design in 10, 4 read in full)
- Inclusion rule: Surface-EMG speech studies (recognition or synthesis) that evaluate a reduced subset of their electrodes or rank electrodes, classified by how the subset is chosen: exhaustive or greedy search over trained models, single-channel ranking, random subsets, or model attribution / association analysis. Boundary: studies that only report a fixed array, sensor-hardware papers without a subset comparison, non-speech EMG and EEG-only studies are excluded when read; versions count once.
- Used in: [Articulatory Feature Prediction from Surface EMG during Speech Production](../../reviews/articulatory-feature-prediction-from-surface-emg-during-speech-production/), [Development of sEMG sensors and algorithms for silent speech recognition](../../reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition/), [Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics](../../reviews/efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces/), [Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study](../../reviews/electrode-setup-for-electromyography-based-silent-speech-interfaces-a-pilot-study/), [Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy](../../reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy/), [Towards a Practical Silent Speech Recognition System](../../reviews/towards-a-practical-silent-speech-recognition-system/), [Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography](../../reviews/towards-optimizing-electrode-configurations-for-silent-speech-recognition-based-on-high-density-surf/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Articulatory Feature Prediction from Surface EMG during Speech Production | 2025 | Sec. 4.4; Table 3 |
| EMG-to-Speech with Fewer Channels |  | Sec. 5.2; Table 1 |
| Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography | 2021 | Abstract |
| Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition | 2010 | Abstract |

## emg-with-mechanical-sensor-fusion-for-silent-speech

- Table: [`emg-with-mechanical-sensor-fusion-for-silent-speech.csv`](emg-with-mechanical-sensor-fusion-for-silent-speech.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Speech recognizers, silent or voiced (isolated letters, words, phrases or sentences) whose hardware records surface EMG together with a mechanical channel (strain, pressure, piezoelectric, accelerometer or IMU), classified by whether the mechanical channel enters the recognizer as an input. Boundary: strain-only, piezoelectric-only, accelerometer-only, radar and RF wearables without EMG are excluded; EEG or EEG-plus-EMG decoders without a mechanical channel are excluded; reviews and datasets without a decoder are excluded; versions count once; works the target cites are included when they meet the rule; works first public after 2025-10 are later, 2024-10 to 2025-10 concurrent.
- Used in: [A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors](../../reviews/a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors |  |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| A Fusion of EMG and IMU for an Augmentative Speech Detection and Recognition System | 2024 |  |
| Bioinspired dual-channel speech recognition using graphene-based electromyographic and mechanical sensors | 2022 |  |

## emotion-related-vocal-tract-shape-deviation

- Table: [`emotion-related-vocal-tract-shape-deviation.csv`](emotion-related-vocal-tract-shape-deviation.csv) (7329 slot-filled, 88 pattern match, usual design in 14, 1 read in full)
- Inclusion rule: Same vocal-tract MRI population (88 unique ledger studies whose ledger text names rtMRI, real-time or dynamic MRI, MRI-TIMIT, USC-TIMIT or the Vocal Tract Morphology MRI database), counting studies whose full text names emotional speech and studies that compare vocal-tract boundary distances, apertures or constrictions against a neutral reference. Boundary: emotion classifiers without vocal-tract geometry and geometry analyses without an emotion condition fall outside the design; related-work mentions match the pattern (upper bound).
- Used in: [Silent Speech and Emotion Recognition from Vocal Tract Shape Dynamics in Real-Time MRI](../../reviews/silent-speech-and-emotion-recognition-from-vocal-tract-shape-dynamics-in-real-time-mri/)

## event-camera-lip-reading

- Table: [`event-camera-lip-reading.csv`](event-camera-lip-reading.csv) (7329 slot-filled, 11 pattern match, usual design in 7, 4 read in full)
- Inclusion rule: Lip reading or visual/audio-visual speech recognition whose visual input is an event stream, recorded by an event camera (DVS/DAVIS/Prophesee) or converted from RGB video. Boundary: event cameras used for non-speech face tasks (action units, gait) are excluded; event datasets without a recognition result count only if they report one; versions of one study count once.
- Used in: [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../../reviews/lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/), [Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading](../../reviews/multi-grained-spatio-temporal-features-perceived-network-for-event-based-lip-reading/)

## facial-emg-channel-layout

- Table: [`facial-emg-channel-layout.csv`](facial-emg-channel-layout.csv) (7329 slot-filled, 17 pattern match, usual design in 2, 2 read in full)
- Inclusion rule: Include silent-speech recognition studies using facial surface EMG that specify or compare electrode, channel, or muscle placement and relate the configuration to word-recognition performance. Boundary: exclude EMG studies without placement or muscle details and studies that change only the decoder or signal-processing method.
- Used in: [Knowledge Distilled Ensemble Model for sEMG-based Silent Speech Interface](../../reviews/knowledge-distilled-ensemble-model-for-semg-based-silent-speech-interface/), [Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face](../../reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the/), [Speech Recognition Using EMG; Mime Speech Recognition](../../reviews/speech-recognition-using-emg-mime-speech-recognition/)

## fmri-viewed-scene-text-decoder-voxel-selection

- Table: [`fmri-viewed-scene-text-decoder-voxel-selection.csv`](fmri-viewed-scene-text-decoder-voxel-selection.csv) (7329 slot-filled, 28 pattern match, usual design in 6, 3 read in full)
- Inclusion rule: Decoders that generate or select natural-language text describing visual stimuli (images or video) from fMRI recorded while the participant views them, including a viewing condition tested by a decoder trained on another modality. Boundary: image reconstruction with no text output, stimulus-identity retrieval with no text output, voxel-selectivity captioning (BrainSCUBA), listening-only, reading-only, imagery-only and inner-speech decoders, surveys and non-decoding fMRI studies are excluded; versions of one study count once; decoders the target cites that lie outside the collection are added with their own arXiv ids.
- Used in: [Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing](../../reviews/brain2text-decoding-model-reveals-the-neural-mechanisms-of-visual-semantic-processing/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Doerig et al., semantic scene descriptions | 2022 |  |
| SDRecon (Takagi and Nishimoto) | 2022 |  |
| BrainCap (Ferrante et al.) | 2023 |  |
| DreamCatcher (Chatterjee and Samanta) | 2023 |  |
| UniBrain (Mai and Zhang) | 2023 |  |
| OneLLM (Han et al.) | 2023 |  |
| MindEye2 (Scotti et al.) | 2024 |  |
| UMBRAE (Xia et al.) | 2024 |  |
| Neuro-Vision to Language (Shen et al.) | 2024 |  |
| MIND FORMER : S EMANTIC ALIGNMENT OF MULTI - SUBJECT F MRI FOR BRAIN DECODING | 2024 |  |
| MindSemantix (Ren et al.) | 2024 |  |
| BrainChat: Decoding Semantic Information from fMRI using Vision-language Pretrained Models | 2024 |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| EmoMind: Decoding Affective Captions from Human Brain fMRI | 2026 |  |
| BrainJanus: A Unified Model for Understanding and Generation across Brain, Vision, and Language | 2026 |  |
| A dual-channel language decoding from brain activity with progressive transfer training | 2021 |  |
| doi-10.1038-s41593-023-01304-9 |  |  |
| From Sight to Insight: A Multi-task Approach with the Visual Language Decoding Model | 2024 |  |
| Mind Captioning: Evolving descriptive text of mental content from human brain activity | 2025 |  |
| Semantic language decoding across participants and stimulus modalities | 2025 |  |

## head-worn-silent-command-sensing-principle

- Table: [`head-worn-silent-command-sensing-principle.csv`](head-worn-silent-command-sensing-principle.csv) (7329 slot-filled, 76 pattern match, usual design in 22, 3 read in full)
- Inclusion rule: Word, phrase or command classifiers from worn non-camera sensors on the head, face or neck (glasses, earables, headphones, headsets, masks, skin-attached electrodes and patches), silent or voiced articulation, first public before the target's concurrent window (before 2024-05, prior) or within six months of it (concurrent); the design compared is the sensing principle. Boundary: camera and depth-camera lip reading, ultrasound and MRI imaging, intraoral, articulograph and implanted-magnet sensing, EEG, MEG and intracranial decoding, speech-audio microphone input (whisper, murmur), sensors placed in front of the speaker, continuous speech recognizers and reviews are excluded; versions count once; the earlier face- and neck-sensor word classifiers of the E-MASK review population, the studies the target cites and known head-worn command recognizers are included even when known only from their abstracts.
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

## heard-speech-eeg-decoding-with-brain-stimulation

- Table: [`heard-speech-eeg-decoding-with-brain-stimulation.csv`](heard-speech-eeg-decoding-with-brain-stimulation.csv) (7329 slot-filled, 316 pattern match, usual design in 14, 5 read in full)
- Inclusion rule: Closed-set decoders that identify heard speech (phonemes, syllables, vowels, consonants, words, sentences or segments) from scalp EEG or MEG, with trained classifiers or templates, first public before 2022-05-16. Boundary: imagined, produced, read or typed speech, intracranial or animal recordings, envelope or spectrogram reconstruction scored by correlation, text generation, attention decoding, neurophysiology or ERP studies without a decoder, datasets without a decoder and reviews are excluded; versions of one study count once; works the target cites are screened by the same rule, including those with no source text in the collection. Prior = first public before 2021-05-16 (14 unique studies); [concurrent] 2021-05-16 to 2022-05-16. One population for M05, M06 and M12.
- Used in: [Exploratory methods for high-performance EEG speech decoding](../../reviews/exploratory-methods-for-high-performance-eeg-speech-decoding/), [Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding](../../reviews/transcranial-magnetic-stimulation-facilitates-neural-speech-decoding/)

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
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Relating the Fundamental Frequency of Speech with EEG Using a Dilated Convolutional Network |  |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |
| Neural correlates of categorical perception of speech | 2021 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Exploratory methods for high-performance EEG speech decoding | 2021 |  |

## heard-speech-reconstruction-recording-type

- Table: [`heard-speech-reconstruction-recording-type.csv`](heard-speech-reconstruction-recording-type.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders that reconstruct a spectral acoustic representation of heard speech (spectrogram, mel or vocoder features, or audio) from neural recordings of any kind (EEG, MEG, ECoG, sEEG, intracortical), any species, first public before 2018-10-20. Boundary: envelope-only trackers, auditory attention decoders that do not reconstruct a spectrogram, classifiers of heard words or sounds, reconstructions of non-speech sounds, decoders of produced, attempted or imagined speech, analyses without a decoder, and reviews are excluded; versions of one study count once. Candidates: keyword matches in the collection plus every decoder the target cites. Design of interest: the recording the reconstruction is decoded from (field potentials or spiking; species). Window: prior before 2018-10-20; [concurrent] 2018-10-20 to 2019-10-20; [later] after (target first public as bioRxiv 10.1101/614248 on 2019-04-20; Communications Biology 2019-12-11).
- Used in: [Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates](../../reviews/decoding-speech-from-spike-based-neural-population-recordings-in-secondary-auditory-cortex-of-no/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Speaker-independent auditory attention decoding without access to clean speech sources | 2019 |  |
| Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks | 2015 |  |
| Reconstructing speech from human auditory cortex | 2012 |  |
| Perceptual restoration of masked speech in human cortex | 2016 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Reconstructing Speech from Human Auditory Cortex | 2012 |  |
| doi-10.1371-journal.pbio.1001251 |  |  |
| doi-10.1038-nature11020 |  |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |

## imagined-speech-eeg-a-priori-electrode-subset

- Table: [`imagined-speech-eeg-a-priori-electrode-subset.csv`](imagined-speech-eeg-a-priori-electrode-subset.csv) (7329 slot-filled, 167 pattern match, usual design in 31, 3 read in full)
- Inclusion rule: Same population as the M06 topic (imagined-speech scalp-EEG closed-set decoders, first public by 2023); design compared is the electrode set fed to the decoder: the full recorded montage, a data-driven channel selection, or an a-priori anatomical subset (for example frontal or language-area electrodes only). Boundary: headsets whose montage is fixed by the device count as full montage of that device; channel subsets used only for plotting do not count; versions once.
- Used in: [Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features](../../reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach/), [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../../reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/), [Imagined Speech Classification Using EEG and Deep Learning](../../reviews/imagined-speech-classification-using-eeg-and-deep-learning/), [Imagined Speech detection with EEG and Deep Learning Models](../../reviews/imagined-speech-detection-with-eeg-and-deep-learning-models/), [Multiclass covert speech classification using extreme learning machine](../../reviews/multiclass-covert-speech-classification-using-extreme-learning-machine/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech |  |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system | 2022 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |

## imagined-speech-eeg-consumer-headset

- Table: [`imagined-speech-eeg-consumer-headset.csv`](imagined-speech-eeg-consumer-headset.csv) (7329 slot-filled, 167 pattern match, usual design in 61, 2 read in full)
- Inclusion rule: Studies that classify imagined, covert or inner speech from scalp EEG (same population as the M06 imagined-speech EEG table); the design compared is the acquisition hardware: a consumer-grade, low-channel or wireless headset (Emotiv, OpenBCI, Muse, Unicorn, NeuroSky) against a research-grade wired amplifier named in the text. Boundary: reviews are counted as pattern matches but are not deciding priors; intracranial recordings are excluded; versions count once.
- Used in: [Toward a Silent Speech Interface Based on Unspoken Speech](../../reviews/toward-a-silent-speech-interface-based-on-unspoken-speech/), [Toward Practical BCI: A Real-time Wireless Imagined Speech EEG Decoding System](../../reviews/toward-practical-bci-a-real-time-wireless-imagined-speech-eeg-decoding-system/)

## imagined-speech-eeg-electrode-subset-selection

- Table: [`imagined-speech-eeg-electrode-subset-selection.csv`](imagined-speech-eeg-electrode-subset-selection.csv) (7329 slot-filled, 8 pattern match, usual design in 4, 5 read in full)
- Inclusion rule: Scalp-EEG decoders of imagined, covert or inner speech items (phonemes, vowels, words or commands, or imagined speech against rest) that the target cites (its Introduction, Methods and Results; refs. 9-12, 15, 16, 18, 20-22, 24-27, 32-34, 36), all first public before 2026-02-10 (prior; target first public 2026-08-10, window +-6 months); versions merged by title. Boundary: simulations on synthetic EEG (ref. 15), intracranial recordings (ref. 22), connectivity analyses without a decoder (ref. 13), reviews (refs. 2-8, 35) and non-speech EEG or non-EEG work (refs. 14, 17, 19, 23, 28-31, 37) are excluded; cited decoders absent from the collection are counted as unclassified. Design compared: the electrode set fed to the decoder (full montage of the device; a-priori anatomical subset; data-driven channel selection), and for data-driven selection whether it is kept off the scored data. Boundary justification: the comparison is with the earlier decoders the target itself builds on and cites; counts describe that cited set, not the whole field, and are stated as such in the review.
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

## imagined-speech-eeg-emg-derivation

- Table: [`imagined-speech-eeg-emg-derivation.csv`](imagined-speech-eeg-emg-derivation.csv) (7329 slot-filled, 167 pattern match, usual design in 71, 4 read in full)
- Inclusion rule: Scalp-EEG imagined, covert or inner-speech classifiers and corpora with a decoder (same population as the M04 topic), first public before 2026-06. Design compared: a dedicated EMG derivation (perioral, jaw or laryngeal surface electrodes) recorded with the EEG during the speech conditions, versus EEG alone. Boundary: the full-text EMG term is an upper bound (EMG named only as an artifact source or in related work counts); design-confirmed only for the priors read; reviews and intracranial studies excluded; versions once.
- Used in: [DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark](../../reviews/darijaeeg-an-eeg-corpus-of-imagined-and-articulated-speech-in-moroccan-darija-with-a-reproducible-decoding-ben/)

## imagined-speech-hybrid-eeg-fnirs-decoder

- Table: [`imagined-speech-hybrid-eeg-fnirs-decoder.csv`](imagined-speech-hybrid-eeg-fnirs-decoder.csv) (7329 slot-filled, 41 pattern match, usual design in 2, 2 read in full)
- Inclusion rule: Decoders that classify speech items (imagined, covert, overt or perceived phonemes, syllables, words or phrases) from simultaneously recorded scalp EEG and fNIRS, first public before 2025-08 (prior); 2025-08 to 2026-08 is [concurrent]. Versions of one study count once (a thesis chapter that reproduces an article counts with the article). Boundary: task-versus-rest or mental-workload classification (word generation versus baseline, mental arithmetic, motor imagery), datasets without a decoder, single-modality decoders, reviews and analyses without a decoder are excluded; hybrid speech decoders cited by the target are included even without source text in the collection. Design compared: the speech classes, the fusion level, the trial length and the class order.
- Used in: [Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech](../../reviews/hybrid-eeg-fnirs-phoneme-classification-based-on-imagined-and-perceived-speech/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1109-tbme.2021.3132861 |  |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |

## inaudible-artificial-excitation-body-conducted-capture

- Table: [`inaudible-artificial-excitation-body-conducted-capture.csv`](inaudible-artificial-excitation-body-conducted-capture.csv) (7329 slot-filled, 105 pattern match, usual design in 3, 7 read in full)
- Inclusion rule: Speech systems (enhancement, conversion, recognition, or an excitation device with its evaluation) whose input is speech articulated over an external artificial excitation source of the electrolarynx type; merged by real title; every candidate decided, including those without a year (year then checked), and every system the target cites. Classified by how the radiated source sound is handled: an audible source recorded in air (with or without shielding, filtering or pitch control) or a source too weak to be heard with a body-conducted pickup. Boundary: esophageal, tracheoesophageal and whispered alaryngeal speech without an artificial source, perception and phonetics studies, reviews, and theses that compile counted papers are excluded; silent-speech interfaces that only name the electrolarynx as an alternative are excluded.
- Used in: [Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech](../../reviews/speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Time Alignment using Lip Images for Frame-based Electrolaryngeal Voice Conversion | 2021 |  |
| Audio-Visual Mandarin Electrolaryngeal Speech Voice Conversion | 2023 |  |
| Mandarin Electrolaryngeal Speech Voice Conversion using Cross-domain Features | 2023 |  |
| Evaluation of extremely small sound source signals used in speaking-aid system with statistical voice conversion | 2010 |  |
| Development and evaluation of pitch adjustable electrolarynx |  |  |
| A Speech Communication Aid System for Total Laryngectomees Using Voice Conversion of Body-Transmitted Artificial Speech | 2007 |  |
| Audio-Visual Mandarin Electrolaryngeal Speech Voice Conversion | 2023 |  |
| Enhancement of alaryngeal speech by adaptive filtering |  |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement | 2013 |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement based on Real-Time Statistical Voice Conversion |  |  |
| Perceived naturalness of electrolaryngeal speech produced using sEMG-controlled vs. manual pitch control | 2016 |  |
| Perceived naturalness of electrolaryngeal speech produced using sEMG-controlled vs. manual pitch modulation |  |  |
| isca-nakamura06b_interspeech |  |  |
| Impact of Various Small Sound Source Signals on Voice Conversion Accuracy in Speech Communication Aid for Laryngectomees | 2007 |  |
| Evaluation of Speaking-Aid System with Voice Conversion for Laryngectomees Toward Its Use in Practical Environments | 2008 |  |
| Electrolaryngeal Speech Enhancement Based on Statistical Voice Conversion | 2009 |  |
| The Use of Air-Pressure Sensor in Electrolaryngeal Speech Enhancement Based on Statistical Voice Conversion | 2010 |  |
| A Hybrid Approach to Electrolaryngeal Speech Enhancement Based on Spectral Subtraction and Statistical Voice Conversion | 2013 |  |
| Direct F0 Control of an Electrolarynx based on Statistical Excitation Feature Prediction and its Evaluation through Simulation |  |  |
| Physically Constrained Statistical F0 Prediction for Electrolaryngeal Speech Enhancement |  |  |
| Humanizing bionic voice: interactive demonstration of aesthetic design and control factors influencing the devices assembly and waveshape engineering |  |  |
| A hands-free wearable electrolarynx for communication in tracheostomized mechanically ventilated critically ill patients: a case series. | 2025 |  |

## inner-speech-decoder-sensor-type

- Table: [`inner-speech-decoder-sensor-type.csv`](inner-speech-decoder-sensor-type.csv) (7329 slot-filled, 369 pattern match, usual design in 76, 2 read in full)
- Inclusion rule: Decoders or decoding analyses of inner, imagined or covert speech content (task-evoked inner speech, instructed speech imagery, thought yes or no answers) from any sensor, first public in 2024 or earlier (prior); 2025 entries are listed separately because their month is unresolved against the ±6-month window (2025-07 to 2026-07 is [concurrent]); 2026 entries are [concurrent] or [later]. Versions of one study count once (merged by title). Boundary: reviews, surveys, perspectives and theory papers, behavioural or audio-visual studies without a neural decoder, silent-articulation decoders (lip, tongue, muscle) and studies with no decoding result are excluded; the target and its preprint versions are excluded from the count. Design compared: sensor placement (implanted electrodes; on-scalp or on-skin contact sensors such as EEG, fNIRS and EMG; scanner-based fMRI or MEG; remote sensing at a distance from the head).
- Used in: [Remote optical decoding of inner speech in Broca's area via AI-based speckle pattern analysis](../../reviews/remote-optical-decoding-of-inner-speech-in-broca-s-area-via-ai-based-speckle-pattern-analysis/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The Performance of a Lip-Sync Imagery Model... (Naebi & Feng) | 2023 |  |
| A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Design of an EEG-based Drone Swarm Control System using Endogenous BCI Paradigms | 2020 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021 |  |
| Towards Natural Brain-Machine Interaction using Endogenous Potentials based on Deep Neural Networks | 2021 |  |
| Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions | 2022 |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals | 2022 |  |
| NeuroTalk: Towards Voice Reconstruction from EEG during Imagined Speech | 2023 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG | 2023 |  |
| arxiv-2403.03526 | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards unified neural decoding of perceived, spoken and imagined speech from EEG signals | 2024 |  |
| Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals | 2024 |  |
| Towards Personalized Brain-Computer Interface Application Based on Endogenous EEG Paradigms | 2024 |  |
| EEG-based Mental Imagery Task Adaptation via Ensemble of Weight-Decomposed Low-Rank Adapters | 2024 |  |
| Cueless EEG-based imagined speech biometric identification: dataset and benchmarks | 2025 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| Transfer learning for covert speech classification using EEG Hilbert envelope and temporal fine structure | 2025 |  |
| Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding | 2025 |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication | 2025 |  |
| Toward practical BCI: a real-time wireless imagined speech EEG decoding system | 2025 |  |
| MultiDiffNet: a unified multi-objective diffusion framework for subject-agnostic EEG decoding | 2025 |  |
| MultiDiffNet: A Unified Diffusion Framework for Generalizable Brain Decoding | 2025 |  |
| DELTA: Language Diffusion-based EEG-to-Text Architecture | 2025 |  |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG | 2025 |  |
| A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses | 2025 |  |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG | 2025 |  |
| Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech | 2026 |  |
| Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding | 2026 |  |
| BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding | 2026 |  |
| Mechanistic Interpretability of Brain-to-Speech Models Across Speech Modes | 2026 |  |
| Mechanistic Interpretability of Brain-to-Speech Models Across Speech Modes | 2026 |  |
| Hierarchic-EEG2Text: Assessing EEG-To-Text Decoding across Hierarchical Abstraction Levels | 2026 |  |
| Investigating Neural Representations of Vocalized, Mimed, and Imagined Speech | 2026 |  |
| Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding | 2026 |  |
| SENSE: Efficient EEG-to-Text via Privacy-Preserving Semantic Retrieval | 2026 |  |
| Aligning the Imagined: Latent Functional Alignment in Visual Imagery Decoding from fMRI Data | 2026 |  |
| Brain-CLIPLM: Semantic Compression for EEG-to-Text Decoding | 2026 |  |
| Zero-Shot Imagined Speech Decoding via Imagined-to-Listened MEG Mapping |  |  |
| Imagined Speech Decoding via Imagined-to-Listened MEG Mapping | 2026 |  |
| RAG-Based EEG-to-Text Translation Using Deep Learning and LLMs | 2026 |  |
| A 1000-hour EEG–EMG–audio dataset of Japanese speech production |  |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| MindAlign: Decoding Inner Speech from fMRI Signals via Multimodal Embedding Alignment under Limited Data | 2026 |  |
| MindAlign: Decoding Inner Speech from fMRI Signals via Multimodal Embedding Alignment under Limited Data | 2026 |  |
| Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture | 2026 |  |
| Physiological Noise Augmentation Improves Non-Invasive Brain-to-Speech | 2026 |  |
| Is EEG-to-Text Feasible in Real-World Scenarios? An In-Depth Analysis Using a Neuropsychology-Inspired Benchmark | 2026 |  |
| COFETT: Re-examining EEG-to-Text Feasibility with a Teacher-Forcing-Free Benchmark | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Margin-Regularized Structured Semantic Alignment for Brain-Language Correspondence | 2026 |  |
| Decoding silent reading from non-invasive EEG | 2026 |  |
| A Transparent Baseline for Subject-Independent Imagined Speech EEG Decoding | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG |  |  |
| Mechanistic Interpretability Reveals Shared Causal Subspaces in Brain-to-Speech Decoders |  |  |
| Integrating Language Models into Listened and Imagined Speech Decoding from MEG |  |  |
| A Common Measure of Communication for Speech Brain-Computer Interfaces | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| Mechanistic Interpretability Reveals Shared Causal Subspaces in Brain-to-Speech Decoders | 2026 |  |
| Integrating Language Models into Listened and Imagined Speech Decoding from MEG | 2026 |  |
| Integrating Language Models into Listened and Imagined Speech Decoding from MEG | 2026 |  |
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding | 2026 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity | 2023 |  |
| Keeping the inner voice inside the head, a pilot fMRI study | 2021 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| doi-10.1007-s40846-023-00798-9 | 2023 |  |
| A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech |  |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Reconstructing language from brain signals and deconstructing adversarial thought-reading | 2023 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Cortical representation of multidimensional handwriting movement and implications for neuroprostheses | 2026 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| Semantic reconstruction of continuous language from non-invasive brain recordings | 2023 |  |
| A neural architecture for imagined and overt speech motor dynamics | 2026 |  |
| Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition | 2022 |  |
| Bimodal electroencephalography-functional magnetic resonance imaging dataset for inner-speech recognition | 2023 |  |
| ChineseEEG: A Chinese Linguistic Corpora EEG Dataset for Semantic Alignment and Neural Decoding | 2024 |  |
| doi-10.1038-s41597-025-04741-2 |  |  |
| Simultaneous EEG and fNIRS recordings for semantic decoding of imagined animals and tools | 2025 |  |
| ArEEG: an Open-Access Arabic Inner Speech EEG Dataset | 2025 |  |
| An EEG-based Imagined Speech Database for comparing Paradigm Designs | 2025 |  |
| doi-10.1038-s41597-025-06213-z |  |  |
| doi-10.1038-s41597-025-06346-1 |  |  |
| Neurocognitive bases of self-monitoring of inner speech in hallucination prone individuals | 2023 |  |
| Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech | 2024 |  |
| Using data from cue presentations results in grossly overestimating semantic BCI performance | 2024 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity | 2025 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Neural representations of the content and production of human vocalization | 2023 |  |
| Temporally structured motor and auditory representations in covert syllable production | 2026 |  |
| Brain-to-speech decoding will require linguistic and pragmatic data | 2018 |  |
| doi-10.1088-1741-2552-adf2de |  |  |
| Word classification across speech modes from low-density electrocorticography signals | 2026 |  |
| Involuntary facial muscle activity during imagined vocalisation contaminates EEG and enables emotion decoding | 2026 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| Neurophysiological evidence of motor preparation in inner speech and the effect of content predictability | 2024 |  |
| doi-10.1093-cercor-bhh124 |  |  |
| Imagined speech can be decoded from low- and cross-frequency features in perceptual space | 2021 |  |
| A note on decoding elicited and self-generated inner speech |  |  |
| Speech imagery decoding as a window to speech planning and production | 2022 |  |
| The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings | 2022 |  |
| Online decoding of covert speech based on the passive perception of speech | 2022 |  |
| Adaptive LDA classifier enhances real-time control of an EEG Brain-computer interface for imagined-speech decoding | 2023 |  |
| Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech | 2024 |  |
| Delineating neural contributions to electroencephalogram-based speech decoding |  |  |
| Decoding imaginary handwriting trajectories with shape and time distortion loss for brain-to-text communication | 2024 |  |
| How do we imagine a speech? A triple network model for situationally simulated inner speech | 2024 |  |
| Speech Synthesis from Electrocorticogram During Imagined Speech Using a Transformer-Based Decoder and Pretrained Vocoder | 2024 |  |
| Representation of verbal thought in motor cortex and implications for speech neuroprostheses | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2024 |  |
| Classification of Visual Imagery and Imagined Speech EEG based Brain Computer Interfaces using 1D Convolutional Neural Network | 2024 |  |
| Neural hierarchy for coding articulatory dynamics in speech imagery and production | 2025 |  |
| Imagined Speech Reconstruction with 3D Neural Metabolism and Large Language Model Integration | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| Towards decoding inner speech from EEG and MEG | 2025 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| Decoding Imagined Speech From EEG Using Transfer Learning |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| Neural Entrainment to Rhythms of Imagined Syllables | 2022 |  |
| EEG-based Neural Representation and Decoding of Imagined Phonemes | 2025 |  |
| doi-10.1109-tbme.2021.3132861 |  |  |
| doi-10.1109-tnsre.2023.3266299 |  |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Differential weighting of information during aloud and silent reading: Evidence from representational similarity analysis of fMRI data | 2025 |  |
| Do Corollary Discharges Contain Information About the Volume of Inner Speech? An ERP Study | 2024 |  |
| Predictive Coding and Internal Error Correction in Speech Production | 2023 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2025 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Brain activation during non-habitual speech production: Revisiting the effects of simulated disfluencies in fluent speakers | 2020 |  |
| Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study | 2026 |  |
| Distinct Mechanisms of Imagery Differentially Influence Speech Perception | 2019 |  |
| Gamma and Theta/Alpha-Band Oscillations in the Electroencephalogram Distinguish the Content of Inner Speech | 2025 |  |
| Reconstructing the brain’s language network from non-invasive EEG enables interpretable speech decoding | 2026 |  |
| Slow Firing Single Units Are Essential for Optimal Decoding of Silent Speech | 2022 |  |
| Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM) | 2022 |  |
| Analysis of Machine Learning Models Using Proposed EEG Vowel Dataset | 2024 |  |
| Classification of Imagined Speech Signals Using Functional Connectivity Graphs and Machine Learning Models | 2024 |  |
| A stereoencephalography study of internal speech | 2025 |  |
| Inner Speech Classification Using Deep Learning Techniques for EEG-Based Brain-Computer Interfaces | 2026 |  |
| Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework | 2026 |  |
| Silent Verb Generation during fMRI Reveals Post-Radiotherapy Alterations in Cerebellar-Cerebral Language Regions in Patients Treated for Medulloblastoma | 2026 |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS | 2026 |  |
| A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS | 2026 |  |
| Electrophysiological Dynamics of Visual Speech Processing and the Role of Orofacial Effectors for Cross-Modal Predictions | 2020 |  |
| The Role of Motor Inhibition During Covert Speech Production | 2022 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| doi-10.3389-fnhum.2024.1388267 |  |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Stochasticity as a solution for overfitting-A new model and comparative study on non-invasive EEG prospects | 2025 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data | 2025 |  |
| Towards an understanding of somatosensory perturbation on covert speech production: a functional near infrared spectroscopy study | 2026 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| From pronounced to imagined: improving speech decoding with multi-condition EEG data | 2025 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs | 2025 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization | 2026 |  |
| Inner speech-related brain areas mapped using a novel rhyming task | 2026 |  |
| Monitoring Processes and Their Neuronal Correlates as the Basis of Auditory Verbal Hallucinations in a Non-clinical Sample | 2021 |  |
| Imagined Speech Classification Using Six Phonetically Distributed Words | 2022 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI |  |  |
| Imagined Speech Classification Using EEG and Deep Learning |  |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables | 2024 |  |
| Examining the Neural Markers of Speech Rhythm in Silent Reading Using Mass Univariate Statistics of EEG Single Trials | 2024 |  |
| The Neural Mechanisms of Private Speech in Second Language Learners' Oral Production: An fNIRS Study | 2025 |  |
| Feature Generation with Genetic Algorithms for Imagined Speech EEG Signal Classification | 2025 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods |  |  |
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| A hybrid neural network based on the small-world network for inner speech recognition | 2024 |  |
| Cross-subject decoding of human neural data for speech Brain Computer Interfaces | 2026 |  |
| Preliminary study for intonation classification of imagined speech for brain-computer interface applications | 2022 |  |
| The contribution of sensory-motor interactions to imagined speech | 2022 |  |
| Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations | 2025 |  |
| Speech Decoding from EEG Signals | 2025 |  |
| Interpretable Brain-Computer Interface For Emotion-Aware Thought-To-Speech Using EEG Signal Decoding | 2026 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| Verbal communication through brain computer interfaces |  |  |
| Neural Speech Decoding for Amyotrophic Lateral Sclerosis |  |  |
| Functional Connectivity and Hilbert-Based Features for Covert Speech EEG Variability Analysis and Classification |  |  |
| Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding | 2026 |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech | 2026 |  |
| isca-meltzner08_interspeech |  |  |
| Towards Sentence Level Imagined Speech Generation from EEG signals |  |  |
| Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG | 2025 |  |
| Association of Neural Activities in Language Processing and Memory During Rapid Reading: A Functional MRI Study | 2024 |  |
| Imagined speech EEG dataset - short and long words | 2026 |  |
| Imagined speech EEG dataset - long words condition | 2026 |  |
| Imagined speech EEG dataset - short words condition | 2026 |  |
| Imagined speech EEG dataset - vowels condition | 2026 |  |
| What Was I Thinking? Using Multi-Voxel Pattern Analysis to Identify Shared Neural Representations Between External and Internal Speech | 2017 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Électromyographie laryngée du langage intérieur dans la flexibilité mentale et la mémoire | 2013 |  |
| Training a Covert Speech Brain-Computer Interface Through the Passive Perception of Speech | 2022 |  |
| Inner Speech Recognition Using EEG Signals with Reservoir Computing |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS | 2026 |  |
| Reading direct speech quotes increases theta phase-locking: evidence for cortical tracking of inner speech? | 2020 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| EEG-based BCI Dataset of Semantic Concepts for Imagination and Perception Tasks | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Neurophysiological evidence of motor preparation in inner speech and the effect of content predictability | 2023 |  |
| Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech | 2024 |  |
| Automatic detection of ALS from single-trial MEG signals during speech tasks: a pilot study | 2024 |  |
| Implanted cortical neuroprosthetics for speech and movement restoration | 2024 |  |
| Using data from cue presentations results in grossly overestimating semantic BCI performance | 2024 |  |
| Examining the Neural Markers of Speech Rhythm in Silent Reading Using Mass Univariate Statistics of EEG Single Trials | 2024 |  |
| Decoding imagined speech from EEG data: a hybrid deep learning approach to capturing spatial and temporal features | 2024 |  |
| Coherence-based channel selection and Riemannian geometry features for magnetoencephalography decoding | 2024 |  |
| Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects | 2025 |  |
| Gamma and Theta/Alpha-Band Oscillations in the Electroencephalogram Distinguish the Content of Inner Speech | 2025 |  |
| Acquisition Of Balinese Imagined Spelling using Electroencephalogram (BISE) Dataset | 2025 |  |
| Simultaneous EEG and fNIRS recordings for semantic decoding of imagined animals and tools | 2025 |  |
| TMNRED, A Chinese Language EEG Dataset for Fuzzy Semantic Target Identification in Natural Reading Environments | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| From pronounced to imagined: improving speech decoding with multi-condition EEG data | 2025 |  |
| How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs | 2025 |  |
| Differential weighting of information during aloud and silent reading: Evidence from representational similarity analysis of fMRI data | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Mimed speech as an intermediary state between overt and imagined speech production in an electrocorticography study | 2025 |  |
| TSFNet: Temporal-Spatial Fusion Network for Hybrid Brain-Computer Interface | 2025 |  |
| An EEG-based Imagined Speech Database for comparing Paradigm Designs | 2025 |  |
| Mind captioning: evolving descriptive text of mental content from human brain activity | 2025 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data | 2025 |  |
| STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition | 2025 |  |
| A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device | 2025 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| An open dataset of multidimensional signals based on different speech patterns in pragmatic Mandarin | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt, Mouthed, and Imagined Speech | 2025 |  |
| Visual ERP-based brain–computer interface use with severe physical, speech and eye movement impairments: case studies | 2025 |  |
| Mu rhythm motor–auditory delay in imagined speech mirrors overt speech timing | 2026 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| Electroencephalography-Based Brain–Computer Interface System Using Tongue Movement Imagery for Wheelchair Control | 2026 |  |
| Decoding concept representations in aphasia after stroke | 2026 |  |
| Alternative Ways to Access AAC Technologies | 2025 |  |
| Silent Verb Generation during fMRI Reveals Post-Radiotherapy Alterations in Cerebellar-Cerebral Language Regions in Patients Treated for Medulloblastoma | 2026 |  |
| sEEG-based brain-computer interfacing in a large adult and pediatric cohort | 2025 |  |
| sEEG-based brain-computer interfacing in a large adult and pediatric cohort | 2025 |  |
| Full-Stack Architectures for Intelligent Brain-Computer Interfaces | 2026 |  |
| Human learning of noninvasive brain-computer interfaces via manifold geometry | 2026 |  |
| A novel 3D region-based speller paradigm for BCI systems | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Single-subject auditory ERP-BCI performance enhancement in ALS via an AI coding assistant prompt | 2026 |  |
| MEG Neural Decoding Pipeline: The Issues Residing Within The Data and Methods to Improve Your Decoding Accuracy | 2026 |  |
| Exploring the Mechanisms Underlying the Phenomenon of Inner Speaking-Induced Suppression | 2026 |  |
| Exploring the Mechanisms Underlying the Phenomenon of Inner Speaking-Induced Suppression | 2026 |  |
| Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization | 2026 |  |
| Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization | 2026 |  |
| Brain-CLIPLM: semantic compression for EEG-to-text decoding | 2026 |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| Towards neuromorphic neurotechnologies: integrating brain-inspired computing with brain-computer interfaces | 2026 |  |
| Temporally structured motor and auditory representations in covert syllable production | 2026 |  |
| Temporally structured motor and auditory representations in covert syllable production | 2026 |  |
| Temporally structured motor and auditory representations in covert syllable production | 2026 |  |
| A stereoencephalography study of internal speech | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Combining brain–computer interfaces and assistive technologies: state-of-the-art and challenges | 2010 |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| The Berlin Brain-Computer Interface: Progress Beyond Communication and Control | 2016 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Decoding Inner Speech Using Electrocorticography: Progress and Challenges Toward a Speech Prosthesis | 2018 |  |
| Neurolinguistics Research Advancing Development of a Direct-Speech Brain-Computer Interface | 2018 |  |
| Beta Oscillations Distinguish Between Two Forms of Mental Imagery While Gamma and Theta Activity Reflects Auditory Attention | 2018 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| Brain-Computer Interface: Advancement and Challenges | 2021 |  |
| Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition | 2022 |  |
| Past, present, and future of EEG-based BCI applications | 2022 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| Two (seconds): decreasing encoding time for two-choice functional near-infrared spectroscopy brain-computer interface communication | 2023 |  |
| Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity | 2025 |  |
| Semantic language decoding across participants and stimulus modalities | 2025 |  |
| Study on speech imagery electroencephalography decoding of Chinese words based on the CAM-Net model | 2025 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| ICA-Based Imagined Conceptual Words Classification on EEG Signals | 2017 |  |
| Neural correlates of categorical perception of speech | 2021 |  |
| VocalMind: A Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language | 2025 |  |
| ChatBCI, a P300 speller BCI with context-driven word prediction leveraging large language models, from concept to evaluation | 2026 |  |
| An intelligent EEG-based ensemble framework for communication assistance in Locked-In Syndrome patients | 2026 |  |
| Determining hemispheric language dominance from MEG beta-power modulations: Concordance with fMRI | 2026 |  |
| A Deep Learning Framework for EEG-Based Decoding of Visually Imagined Arrows with Different Colors and Directions | 2026 |  |
| Exploring the Mechanisms Underlying the Phenomenon of Inner Speaking-Induced Suppression | 2026 |  |
| Silent Verb Generation During fMRI Reveals Post-Radiotherapy Alterations in Cerebellar-Cerebral Language Regions in Patients Treated for Medulloblastoma | 2026 |  |
| Can we decode phonetic features in inner speech using surface electromyography? | 2020 |  |
| Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization | 2026 |  |
| Temporally structured motor and auditory representations in covert syllable production | 2026 |  |
| Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition |  |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |
| Comparison of Lightweight EEG Pipelines for Silent Speech Interfaces | 2026 |  |
| EEG-based Neural Representation and Decoding of Imagined Phonemes |  |  |
| w3182989670-subvocalization-stuttering |  |  |
| Graph-Riemannian Multi-View Fusion for Subject-Specific EEG Imagined Speech Decoding: A Held-Out Evaluation on the BCIC2020-IV Official Test Set |  |  |
| Online classification of imagined speech using functional near-infrared spectroscopy signals | 2018 |  |

## intracortical-speech-decoding

- Table: [`intracortical-speech-decoding.csv`](intracortical-speech-decoding.csv) (7329 slot-filled, 75 pattern match, usual design in 67, 5 read in full)
- Inclusion rule: Papers that decode speech units (phonemes, words, sentences, sound) from intracortical microelectrode recordings in humans. Included: attempted, imagined or overt speech; any array count. Excluded: intracortical decoding of hand/arm movement or handwriting only; ECoG/sEEG.
- Used in: [A high-performance speech neuroprosthesis](../../reviews/a-high-performance-speech-neuroprosthesis/), [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../../reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/)

## intracranial-imagined-speech-sensor-and-site

- Table: [`intracranial-imagined-speech-sensor-and-site.csv`](intracranial-imagined-speech-sensor-and-site.csv) (7329 slot-filled, 89 pattern match, usual design in 6, 6 read in full)
- Inclusion rule: Setting (same for M04, M05, M12): human intracranial (surface ECoG, sEEG or depth, intracortical) decoders of imagined, covert, inner or internal speech. Term search of the study records: an intracranial signal term and an imagined-speech term (127 folders, 89 unique studies, all years). Every candidate has a decision: reviews, ethics papers, theses, scalp EEG, MEG and fNIRS, listening-only reconstruction, overt-only studies and analyses without a decoder excluded; attempted speech by paralysed users is not imagined speech; versions merged by title. Target first public 2022-11 (medRxiv preprint, participant 1); prior = first public before 2022-05; [concurrent] = 2022-05 to 2023-05; later after 2023-05; date-unresolved records none. Design compared: sensor type and site read by the decoder (surface ECoG grid, sEEG or depth electrodes, penetrating microelectrodes with single units; site of the penetrating array). Boundary: ECoG grids over perisylvian cortex that include SMG contacts are counted as surface ECoG, not as an SMG array.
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

## intracranial-speech-electrode-scale

- Table: [`intracranial-speech-electrode-scale.csv`](intracranial-speech-electrode-scale.csv) (7329 slot-filled, 618 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: Design of interest: electrode type and scale used to record speech-related activity: penetrating intracortical microelectrodes, clinical subdural grids (about 1 cm spacing), high-density ECoG (about 4 mm) or micro-ECoG (under about 3 mm, microwire or thin film). Boundary: design counts are full-text pattern matches (mentions included, upper bounds). Setting: human studies that decode produced, attempted or imagined speech from intracranial recordings (ECoG, micro-ECoG, sEEG, intracortical arrays); ledger pattern = the published intracranial-speech-test-partition pattern (intracranial signal and speech unit named in the ledger text). Off-population at the target's time: reviews, listening/perception studies and studies with no decoder. Target first public 2010-09; prior = first public before 2010-03; [concurrent] = 2010-03 to 2011-03; versions of one study count once; two ledger-misdated 2012 papers (pmc-3321121-revspeech, pmc-3342676-gammaev) are later; 18 undated hits are all arXiv 2023 or later. Sensor-slot boundary (differs from M06/M12 on purpose): for electrode type the decoder requirement is dropped, so every intracranial recording during speech or word production before 2010-03 counts; listening-only studies and reviews stay excluded.
- Used in: [Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex](../../reviews/decoding-speech-with-integrated-hybrid-signals-recorded-from-the-human/), [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../../reviews/decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/), [Decoding spoken words using local field potentials recorded from the cortical surface](../../reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/), [High-resolution neural recordings improve the accuracy of speech decoding](../../reviews/high-resolution-neural-recordings-improve-the-accuracy-of-speech-decoding/), [Using the electrocorticographic speech network to control a brain-computer interface in humans](../../reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans/)

## intracranial-speech-recording-site

- Table: [`intracranial-speech-recording-site.csv`](intracranial-speech-recording-site.csv) (7329 slot-filled, 618 pattern match, usual design in 16, 9 read in full)
- Inclusion rule: Setting above, first public before 2018-06 for the usual approach; design of interest: the cortical site and electrode type that the speech decoder reads: penetrating microelectrodes in dorsal (arm/hand, hand-knob) motor cortex versus ventral sensorimotor or premotor cortex, temporal or medial-frontal sites, or surface grids. Boundary: full-text site patterns count mentions (reference list removed); a dorsal grid electrode excluded from analysis does not count as a dorsal recording; surface microwire grids are not penetrating.
- Used in: [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../../reviews/decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/), [Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses](../../reviews/moving-beyond-the-motor-cortex-a-brain-wide-evaluation-of-target-locations-for-intracranial-speech-n/), [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../../reviews/neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/), [Speech decoding using cortical and subcortical electrophysiological signals](../../reviews/speech-decoding-using-cortical-and-subcortical-electrophysiological-signals/), [Structured neuronal encoding and decoding of human speech features](../../reviews/structured-neuronal-encoding-and-decoding-of-human-speech-features/)

## intracranial-synthesis-electrode-type

- Table: [`intracranial-synthesis-electrode-type.csv`](intracranial-synthesis-electrode-type.csv) (7329 slot-filled, 180 pattern match, usual design in 10, 6 read in full)
- Inclusion rule: Human studies that synthesize or reconstruct speech acoustics from intracranial recordings during produced speech, classified by the electrode type feeding one decoder: surface ECoG grid or strip, depth sEEG, intracortical array, or surface and depth together. Boundary: listening-only reconstruction, reviews and non-neural synthesis are excluded (the ledger pattern admits them, so pattern counts are upper bounds); versions of one study count once; prior = first public before 2023-09-14.
- Used in: [Neural Decoding of Overt Speech from ECoG Using Vision Transformers and Contrastive Representation Learning](../../reviews/neural-decoding-of-overt-speech-from-ecog-using-vision-transformers-and-contrastive-representation-l/), [Speech Envelope Reconstruction From Stereo EEG in a Speech Production Task](../../reviews/speech-envelope-reconstruction-from-stereo-eeg-in-a-speech-production-task/), [Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach](../../reviews/speech-synthesis-from-stereotactic-eeg-using-an-electrode-shaft-dependent-multi-input-convolutional/), [Transformer-based neural speech decoding from surface and depth electrode signals](../../reviews/transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals/)

## lip-video-frame-rate

- Table: [`lip-video-frame-rate.csv`](lip-video-frame-rate.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Machine lip-reading recognisers (visual-only or audio-visual) that report a recognition result, first public before 2010-03, taken from one filtered population (the dated decoder population of topic table M06/pose-robust-visual-features, dated against the same 2010-09 cut-off), plus every decoder the target cites and two earlier frame-rate studies of machine lip readers outside the collection named in a concurrent thesis; each labelled by the video frame rate it decodes as stated in the main text (30 fps or less; above 30 fps, including 50 or 60 Hz fields; none stated) and by whether recognition is compared across frame rates. Boundary: a rate named only for audio features or for interpolation to the audio rate does not count as a comparison; perception studies that vary frame rate for human viewers are excluded; decoders with no source text are unclassified.
- Used in: [A Study of Influence of Word Lip Reading by Change of Frame Rate](../../reviews/a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/)

## magnetometer-speech-sensing

- Table: [`magnetometer-speech-sensing.csv`](magnetometer-speech-sensing.csv) (7329 slot-filled, 352 pattern match, usual design in 32, 4 read in full)
- Inclusion rule: Speech decoders (word, command, phone or sentence recognition, or speech synthesis) whose input at test time is measured with magnetic sensors on or near the face, jaw, tongue or neck: coils of an electromagnetic articulograph (EMA) attached to the articulators, permanent magnets attached to the articulators and sensed by magnetometers (PMA and similar), or magnetometers that sense the muscles' own fields or movement without any attached marker. Boundary: magnetoencephalography and other brain recordings, acoustic-to-articulatory inversion, talking heads, corpora, tools, reviews and studies that use magnetic sensors only for head tracking or hand gestures are excluded; versions of one study count once; prior = first public before 2025-02, [concurrent] 2025-02 to 2026-02, [later] after 2026-02.
- Used in: [Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing](../../reviews/preliminary-evaluation-of-a-silent-speech-interface-based-on-intra-oral-magnetic-sensing/), [Silent Speech Recognition with Wearable Magnetometers](../../reviews/silent-speech-recognition-with-wearable-magnetometers/), [Towards an Intraoral-Based Silent Speech Restoration System for Post-laryngectomy Voice Replacement](../../reviews/towards-an-intraoral-based-silent-speech-restoration-system-for-post-laryngectomy-voice-replacement/)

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
| Continuous episodic memory based speech recognition using articulatory dynamics | 2011 |  |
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
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks |  |  |
| A study of the effectiveness of articulatory strokes for phonemic recognition | 2011 |  |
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

## measured-articulation-added-to-acoustic-recognition

- Table: [`measured-articulation-added-to-acoustic-recognition.csv`](measured-articulation-added-to-acoustic-recognition.csv) (7329 slot-filled, 210 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Recognizers of phones or words that take directly measured internal-articulator signals at test (EMA, EPG, laryngograph or other flesh-point tracking; lip images excluded), alone or appended to acoustic features, and report a score against an acoustic-only baseline on the same recordings; versions merged by real title; every work the target cites decided. Boundary: articulatory features estimated from acoustics (inversion, pseudo-articulatory features), articulation used only in training, silent-speech recognizers without an acoustic baseline, synthesis, phonetics, corpora and surveys excluded. Prior = first public before 2000-04 (target first public 2000-10, ICSLP 2000); [concurrent] 2000-04 to 2001-04; [later] after 2001-04.
- Used in: [Continuous Speech Recognition Using Articulatory Data](../../reviews/continuous-speech-recognition-using-articulatory-data/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Relevance-weighted acoustic-to-articulatory mapping for DNN-HMM phone recognition |  |  |
| A new Italian dataset of parallel acoustic and articulatory data |  |  |
| A study of the effectiveness of articulatory strokes for phonemic recognition |  |  |
| Automatic Speech Recognition Experiments with Articulatory Data |  |  |
| An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces |  |  |
| Adding articulatory features to acoustic features for automatic speech recognition (Zlokarnik, ASA abstract) |  |  |
| Complementary cues for speech recognition (Soquet, Saerens, Lecuit, ICPhS 1999) |  |  |
| A multichannel articulatory speech database and its application for automatic speech recognition (Wrench and Hardcastle, 2000) |  |  |
| Experiments with an articulatory speech recognizer (Zlokarnik, Eurospeech 1993) |  |  |

## meg-speech-activity-detector-sensor-set

- Table: [`meg-speech-activity-detector-sensor-set.csv`](meg-speech-activity-detector-sensor-set.csv) (7329 slot-filled, 12 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Detectors of speech activity (speech versus silence or non-speech, per time point or per segment) from non-invasive MEG, during listening or speaking. Boundary: word, phoneme, sentence and semantic decoders, segment retrieval, yes/no decoding of trials already segmented by an acoustic detector, EEG-only and intracranial recordings, reviews and neurophysiology studies without a detector are excluded; versions of one study are merged by title; every work the target cites is screened by the same rule. One population for M05 and M06.
- Used in: [MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection](../../reviews/mebm-speech-multi-scale-enhanced-brainmagic-for-robust-meg-speech-detection/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning | 2024 |  |
| Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition | 2026 |  |

## meg-speech-production-sensor-set

- Table: [`meg-speech-production-sensor-set.csv`](meg-speech-production-sensor-set.csv) (7329 slot-filled, 157 pattern match, usual design in 15, 7 read in full)
- Inclusion rule: Decoders of produced, attempted, intended, imagined or covert speech (speech units, words, phrases, speech activity, articulator kinematics or speech audio) from MEG, alone or with EEG, first public before 2026-03 (target first public 2026-09; [concurrent] 2026-03 to 2027-03). Boundary: perception-only decoding (listening, reading, lip reading), typing, mental-task classification in which speech is one task class among non-speech tasks, analyses without a decoder, reviews and non-speech tasks are excluded; versions of one study are merged by real title; works the target cites are decided too, and those without source text are kept as unclassified.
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

## mouth-channel-in-sign-language-decoding

- Table: [`mouth-channel-in-sign-language-decoding.csv`](mouth-channel-in-sign-language-decoding.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Sign-language recognition or translation and cued-speech recognition systems with text, gloss or word output, from the collection (keyword matches for sign language, cued speech, How2Sign, PHOENIX-2014 or mouthing), from the target's reference list, or found as the closest prior (Camgoz et al. 2020; Shi et al. 2022; Gueuwou et al. 2024; Koller et al. 2019), classified from each system's own paper by whether the mouth or face region enters as a separate stream beside the manual stream. Boundary: perception and neuroimaging studies, datasets without a decoder, sign or cue synthesis, speech separation, surveys and keyword hits in motivation sentences or citations are excluded; versions of one study are merged by real title.
- Used in: [Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio](../../reviews/towards-inclusive-communication-a-unified-framework-for-generating-spoken-language-from-sign-lip-and-audio/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition |  |  |
| Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition | 2021 |  |
| An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech |  |  |
| Multistream neural architectures for cued-speech recognition using a pre-trained visual feature extractor and constrained CTC decoding |  |  |
| arxiv-2210.13326 |  |  |
| Cross-Modal Mutual Learning for Cued Speech Recognition | 2022 |  |
| A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus |  |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding |  |  |
| Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| Lend a Hand: Semi Training-Free Cued Speech Recognition via MLLM-Driven Hand Modeling for Barrier-free Communication |  |  |
| Transfer Learning from Visual Speech Recognition to Mouthing Recognition in German Sign Language |  |  |
| UniCUE: Unified Recognition and Generation Framework for Chinese Cued Speech Video-to-Speech Generation |  |  |
| Cued-Agent: A Collaborative Multi-Agent System for Automatic Cued Speech Recognition |  |  |
| SignBind-LLM: Multi-Stage Modality Fusion for Sign Language Translation |  |  |
| INTERACT: An AI-Driven Extended Reality Framework for Accessible Communication Featuring Real-Time Sign Language Interpretation and Emotion Recognition | 2026 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| Automatic Recognition of Gesture Identity and Onset of Cued-Speech | 2023 |  |
| AUTOMATIC RECOGNITION OF GESTURE IDENTITY AND ONSET OF CUED-SPEECH | 2024 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| HMM-based continuous sign language recognition using a fast optical flow parameterization of visual information | 2006 |  |
| A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus | 2023 |  |
| Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects | 2009 |  |
| isca-heracleous09_interspeech |  |  |
| Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach | 2018 |  |
| Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach | 2018 |  |
| A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition | 2025 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and transformers | 2023 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding | 2023 |  |
| Novel Wearable System to Recognize Sign Language in Real Time | 2024 |  |
| Continuous sign language recognition algorithm based on object detection and variable-length coding sequence | 2024 |  |
| Efficient spatio-temporal modeling for sign language recognition using CNN and RNN architectures. | 2025 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding. | 2025 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devic | 2023 |  |
| Audio-visual speech and gesture recognition by sensors of mobile devices | 2023 |  |

## multi-view-camera-input

- Table: [`multi-view-camera-input.csv`](multi-view-camera-input.csv) (7329 slot-filled, 787 pattern match, usual design in 693, 4 read in full)
- Inclusion rule: Include studies that decode speech (text or a speech waveform) from video of the talking face or lips, with the ledger recording an optical camera and a lip-reading, visual speech recognition or video-to-speech task, and count from the full text (reference list removed) whether the study feeds more than one simultaneous camera view (multi-view input), addresses non-frontal or profile poses, or uses the multi-view OuluVS2 corpus. Boundary: audio-visual speech recognition counts when the visual stream is decoded; talking-head generation, face recognition and biometric-only studies are excluded; a study counts under every design its text names (upper bound, related-work mentions included); versions counted once.
- Used in: [An Investigation Into Features For Multi-View Lipreading](../../reviews/an-investigation-into-features-for-multi-view-lipreading/), [Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images](../../reviews/audio-visual-speech-recognition-using-lip-movement-extracted-from-side-face-images/), [Combining Multiple Views for Visual Speech Recognition](../../reviews/combining-multiple-views-for-visual-speech-recognition/), [Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed](../../reviews/harnessing-ai-for-speech-reconstruction-using-multi-view-silent-video-feed/), [Lipper: Synthesizing Thy Speech using Multi-View Lipreading](../../reviews/lipper-synthesizing-thy-speech-using-multi-view-lipreading/)

## murmur-dictation-body-conducted-sensor-type

- Table: [`murmur-dictation-body-conducted-sensor-type.csv`](murmur-dictation-body-conducted-sensor-type.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Speech recognizers with text output whose test input is a skin-, bone- or tissue-conducted acoustic sensor (NAM, throat, earplug or bone-conduction microphone) in any speaking mode, or an acoustic recording of unvoiced speech (whisper, murmur); merged by real title, plus every recognizer the target cites. Candidates: records whose title or component text names murmur, NAM, whisper, throat, bone-, body- or tissue-conducted speech, and the target reference list. Boundary: enhancement, conversion, speaker recognition, mode classification without a recognizer, one-page abstracts, theses that compile counted papers, and non-acoustic silent-speech recognizers (EMG, ultrasound, video) are excluded; works with no record in the collection are decided on the citing paper's description. Classified by the body-conducted sensor at test (air-microphone whisper recognizers are in the population but not in this count): stethoscopic NAM microphone, soft-silicone NAM microphone, throat microphone, in-ear earplug.
- Used in: [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../../reviews/a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/), [NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis](../../reviews/nam-interface-communication-development-and-evaluation-of-flesh-conduction-voice-sensors-as-the-basi/), [Remodeling of the Sensor for Non-Audible Murmur (NAM)](../../reviews/remodeling-of-the-sensor-for-non-audible-murmur-nam/), [Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor](../../reviews/unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Acoustic analysis and recognition of whispered speech (Itoh, Takeda, Itakura, ASRU 2001) |  |  |
| Experiments on recognition of lavalier microphone speech and whispered speech in real world environments |  |  |
| Combining standard and throat microphones for robust speech recognition (IEEE SPL 2003) |  |  |
| Non-audible murmur recognition input interface using stethoscopic microphone attached to the skin / Non-audible murmur recognition |  |  |
| Accurate hidden Markov models for non-audible murmur (NAM) recognition based on iterative supervised adaptation |  |  |
| On the feasibility of ASR in extreme noise using the PARAT earplug communication terminal (ASRU 2003) |  |  |
| Non-audible murmur recognition (IEICE D-II 2004; English version 2006) |  |  |
| Audible (normal) speech and inaudible murmur recognition using NAM microphone |  |  |
| Non-audible murmur (NAM) speech recognition using a stethoscopic NAM microphone |  |  |
| Adaptation for soft whisper recognition using a throat microphone |  |  |
| Combination of standard and throat microphones for robust speech recognition in highly noisy environments |  |  |
| Non-audible murmur (NAM) recognition in noisy environments (master thesis) |  |  |
| Whispery speech recognition using adapted articulatory features |  |  |
| Remodeling of the sensor for non-audible murmur (NAM) |  |  |
| Investigating the role of the Lombard reflex in non-audible murmur (NAM) recognition |  |  |
| Applications of NAM microphones in speech recognition for privacy in human-machine communication (Interspeech 2005); same experiments reported in sOc-EUSAI 2005 (A tissue-conductive acoustic sensor applied in speech recognition for privacy) and SPECOM 2005 (Tissue-conductive unvoiced speech recognition in clean and noisy environments) |  |  |
| Development of soft silicone conduction type NAM microphones (IEICE D J89-D(8)) |  |  |
| Development of an optimized feature extraction algorithm for throat signal analysis |  |  |
| Exploiting visual information for NAM recognition |  |  |
| Accuracy improvement of acoustic models for non-audible murmur recognition (master thesis) |  |  |
| Non-audible murmur recognition based on fusion of audio and visual streams |  |  |
| An analytic modeling approach to enhancing throat microphone speech commands for keyword spotting |  |  |
| Acoustic model training for non-audible murmur recognition using transformed normal speech data |  |  |
| Enhancing the efficiency of voice controlled wheelchairs using NAM for recognizing partial speech in Tamil |  |  |
| Knowledge distillation for throat microphone speech recognition |  |  |
| Effects of microphone mounting location and gender on accuracy in speech recognition using a throat microphone |  |  |
| WhisperMask: a noise suppressive mask-type microphone for whisper speech |  |  |
| Whisphone: whispering input earbuds |  |  |
| NasoVoce: a nose-mounted low-audibility speech interface |  |  |

## nam-whisper-corpus-paired-channels

- Table: [`nam-whisper-corpus-paired-channels.csv`](nam-whisper-corpus-paired-channels.csv) (7329 slot-filled, 215 pattern match, usual design in 21, 4 read in full)
- Inclusion rule: Within the same population (NAM or whisper to speech conversion systems and corpora released for that task), classify which channels are recorded in parallel with the murmur or whisper: an air microphone (voiced speech or whisper) and face or lip video; record speakers and duration. Boundary: recognition-only NAM studies with video are noted outside the count; corpora cited by included studies but not in the ledger are named through the citing paper and labelled; versions count once.
- Used in: [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../../reviews/advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/)

## neural-speech-channel-subset-selection

- Table: [`neural-speech-channel-subset-selection.csv`](neural-speech-channel-subset-selection.csv) (7329 slot-filled, 37 pattern match, usual design in 7, 8 read in full)
- Inclusion rule: Decoders of produced, attempted, imagined or covert speech (including speech articulator movements) from EEG, MEG, ECoG or intracortical recordings that decode from a channel subset smaller than the recorded array or rank channels by decoding accuracy. Boundary: perception-only decoding, reviews, analyses with no decoder run on the subset, channel removal for artifacts only, and non-neural sensors (surface EMG, EMA) are excluded; a montage fixed by the hardware is not a subset; versions count once.
- Used in: [Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity](../../reviews/classification-of-articulator-movements-and-movement-direction-from-se/), [Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals](../../reviews/du-in-discrete-units-guided-mask-modeling-for-decoding-speech-from-intracranial-neural-signals/), [MEG Sensor Selection for Neural Speech Decoding](../../reviews/meg-sensor-selection-for-neural-speech-decoding/), [Optimal positioning and size of high-density electrocorticography grids for speech brain-computer interfaces](../../reviews/optimal-positioning-and-size-of-high-density-electrocorticography-grids-for-speech-brain-computer-in/), [Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network](../../reviews/speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro/), [Toward Robust EEG-Based Speech Detection Using Vowel-Specific Temporal and Spectral Features](../../reviews/toward-robust-eeg-based-speech-detection-using-vowel-specific-temporal-and-spectral-features/)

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

## perceived-speech-noninvasive-decoding-sensor

- Table: [`perceived-speech-noninvasive-decoding-sensor.csv`](perceived-speech-noninvasive-decoding-sensor.csv) (7329 slot-filled, 581 pattern match, usual design in 9, 3 read in full)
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

## rf-articulator-sensing-placement

- Table: [`rf-articulator-sensing-placement.csv`](rf-articulator-sensing-placement.csv) (7329 slot-filled, 33 pattern match, usual design in 21, 1 read in full)
- Inclusion rule: Speech or silent-speech recognition studies that sense the articulators with radar or other RF signals (IR-UWB, FMCW/SFCW, mmWave, RFID, backscatter, Wi-Fi channel sensing); the design compared is the RF front end and where it sits (active radar at a distance, Wi-Fi channel sensing, or a tag or antenna worn on the face, in a headset or in a mask). Boundary: papers that mention Wi-Fi only as a data link are left out by the pattern; datasets and surveys count; full-text and ledger hits include related-work mentions, so counts are upper bounds.
- Used in: [A user-friendly headset for radar-based silent speech recognition](../../reviews/a-user-friendly-headset-for-radar-based-silent-speech-recognition/), [Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter](../../reviews/lip-siri-contactless-open-sentence-silent-speech-with-wi-fi-backscatter/), [Movement Detection of Tongue and Related Body Parts Using IR-UWB Radar](../../reviews/movement-detection-of-tongue-and-related-body-parts-using-ir-uwb-radar/)

## rf-sensing-with-second-articulatory-sensor

- Table: [`rf-sensing-with-second-articulatory-sensor.csv`](rf-sensing-with-second-articulatory-sensor.csv) (7329 slot-filled, 43 pattern match, usual design in 11, 6 read in full)
- Inclusion rule: Speech or silent-speech recognizers that sense the articulators with radar or other RF signals (on-face antennas, IR-UWB, CW, FMCW or SFCW radar, mmWave, Wi-Fi channel sensing, RFID or backscatter) and report a recognition score for phonemes, words, commands or sentences; the design compared is whether RF is the only articulatory input or is fused with a second non-acoustic articulatory sensor (camera, palate sensor, EMG, ultrasound and the like). Boundary: audio used only for segmentation or labels does not count as a second sensor; radar used to recover the acoustic speech signal, tongue-movement detection without speech units, datasets without a recognizer, reviews and non-RF studies are excluded; versions of one study count once; the target's reference list is searched for RF recognizers outside the collection.
- Used in: [Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces](../../reviews/multimodal-silent-recognition-of-phonemes-using-radar-and-optopalatographic-silent-speech-interf/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A large-scale multimodal dataset of human speech recognition |  |  |
| IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases |  |  |
| arxiv-2509.26409 |  |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| A comprehensive multimodal dataset for contactless lip reading and acoustic analysis | 2023 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar |  |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| doi-10.1109-access.2023.3344177 | 2023 |  |
| Exploring Antenna Placement Configurations with a Radar-based Silent Speech Interface | 2025 |  |
| Non-Invasive Silent Phoneme Recognition Using Microwave Signals | 2018 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar |  |  |
| A user-friendly headset for radar-based silent speech recognition | 2022 |  |
| A User-Friendly Headset for Radar-Based Silent Speech Recognition |  |  |
| RaSSpeR: Radar-based Silent Speech Recognition | 2021 |  |
| isca-ferreira21_interspeech |  |  |
| Evaluation of different antenna types and positions in a stepped frequency continuous-wave radar for silent speech recognition | 2022 |  |
| Evaluation of Different Antenna Types and Positions in a Stepped Frequency Continuous-Wave Radar-Based Silent Speech Interface |  |  |
| A comprehensive multimodal dataset for contactless lip reading and acoustic analysis | 2023 |  |
| A comprehensive multimodal dataset for contactless lip reading and acoustic analysis | 2023 |  |
| Microwave Speech Recognizer Empowered by a Programmable Metasurface | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| A large-scale Wi-Fi channel state information dataset for contactless human speech recognition | 2026 |  |
| Towards contactless silent speech recognition based on detection of active and visible articulators using IR-UWB radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar | 2022 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar | 2022 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |

## single-channel-emg-command-sensing

- Table: [`single-channel-emg-command-sensing.csv`](single-channel-emg-command-sensing.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Surface-EMG closed-set classifiers of isolated words, phrases, syllables, letters or commands, first public before 2025-11; the design compared is the number of EMG channels recorded (one channel versus several). Boundary: a study fusing one EMG channel with a non-EMG sensor counts as one EMG channel; continuous recognizers, EMG-to-speech synthesis, EEG-led hybrids, non-EMG sensors and reviews excluded; versions count once.
- Used in: [EMG Based Silent Speech Recognition](../../reviews/emg-based-silent-speech-recognition/)

## skin-strain-sensor-channel-count

- Table: [`skin-strain-sensor-channel-count.csv`](skin-strain-sensor-channel-count.csv) (7329 slot-filled, 27 pattern match, usual design in 18, 3 read in full)
- Inclusion rule: Speech or silent-speech decoding studies whose ledger names a skin-mounted mechanical sensor (strain sensor or gauge, piezoresistive, piezoelectric or triboelectric film, textile or crack-based sensor, artificial throat); the design compared is the number of sensing channels (one versus several) and the placement (throat or neck versus face). Boundary: contactless radar and palatal pressure plates are excluded when read; reviews counted but not used as state of the art.
- Used in: [Decoding lip language using triboelectric sensors with deep learning](../../reviews/decoding-lip-language-using-triboelectric-sensors-with-deep-learning/), [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../../reviews/force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/), [TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction](../../reviews/teng-based-self-powered-silent-speech-recognition-interface-from-assistive-communication-to-immersiv/), [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../../reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/), [Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces](../../reviews/ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in/)

## t12-area-44-decoder-input

- Table: [`t12-area-44-decoder-input.csv`](t12-area-44-decoder-input.csv) (7329 slot-filled, 38 pattern match, usual design in 4, 6 read in full)
- Inclusion rule: Text decoders trained and scored on the T12 attempted-speech recordings (Willett 2023 / Brain-to-Text '24), first public before 2025-10; design compared: whether the area-44 arrays feed the decoder. Boundary: decoders on other participants (T15, T16) or handwriting are excluded; analysis-only papers that classify from area 44 without a sentence decoder are excluded; ECoG grids that cover inferior frontal cortex are a different recording and excluded.
- Used in: [MoDAl: Self-supervised neural modality discovery via decorrelation for speech neuroprosthesis](../../reviews/modal-self-supervised-neural-modality-discovery-via-decorrelation-for-speech-neuroprosthesis/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A high-performance speech neuroprosthesis | 2023 |  |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models | 2024 |  |
| Brain-to-Text Benchmark '24: Lessons Learned | 2024 |  |
| Teaching Wav2Vec2 the language of the brain | 2025 |  |
| On Creating A Brain-To-Text Decoder | 2025 |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding | 2025 |  |
| A cross-species neural foundation model for end-to-end speech decoding | 2025 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting BCIs | 2026 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis | 2026 |  |
| Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| Diffusion Latent Representations for Neural Decoding | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring | 2026 |  |
| MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding | 2026 |  |

## ultrasound-probe-head-stabilization

- Table: [`ultrasound-probe-head-stabilization.csv`](ultrasound-probe-head-stabilization.csv) (7329 slot-filled, 94 pattern match, usual design in 7, 6 read in full)
- Inclusion rule: Ultrasound tongue-imaging speech decoders (recognition, classification of speech units, or synthesis from tongue images, with or without lip video), classified by how probe and head are held: head-and-transducer support fixing the head, probe stabilization helmet or headset leaving the head free, hand-held or unfixed probe, or head-motion tracking. Excluded: phonetics, tongue modelling, contour tracking, biofeedback, clinical classification, corpora without a decoder, reviews; versions merged by title.
- Used in: [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../../reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/), [Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging](../../reviews/towards-a-practical-silent-speech-interface-based-on-vocal-tract-imaging/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Updating the silent speech challenge benchmark with deep learning |  |  |
| Denoising convolutional autoencoder based B-mode ultrasound tongue image feature extraction |  |  |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Speaker-independent classification of phonetic segments from raw ultrasound in child speech |  |  |
| Ultra2Speech -- A Deep Learning Framework for Formant Frequency Estimation and Tracking from Ultrasound Tongue Images |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis |  |  |
| Silent versus modal multi-speaker speech recognition from ultrasound and video |  |  |
| 3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces |  |  |
| Improving Neural Silent Speech Interface Models by Adversarial Training |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input |  |  |
| Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging |  |  |
| Exploiting Cross-domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech Recognition |  |  |
| Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Automated Classification of Phonetic Segments in Child Speech Using Raw Ultrasound Imaging |  |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface | 2011 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Updating the Silent Speech Challenge benchmark with deep learning | 2018 |  |
| doi-10.1109-ojemb.2024.3374966 | 2024 |  |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Silent speech recognition using visual cascading fusion of tongue-lip movements based on pre-trained and fine-tuned model | 2025 |  |
| Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound-Based Silent Speech Interfaces | 2020 |  |
| doi-10.14232-phd.11818 | 2023 |  |
| doi-10.1609-aaai.v35i16.17693 | 2021 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video |  |  |
| doi-10.21437-ssw-2023-36 | 2023 |  |
| Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface | 2007 |  |
| Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition | 2017 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video | 2023 |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video |  |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a Pilot Study | 2015 |  |
| Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface | 2011 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis | 2020 |  |
| isca-csapo20b_interspeech |  |  |
| isca-florescu10 |  |  |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 |  |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 |  |
| Exploiting Cross-Domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech | 2023 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition   from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| isca-hueber08_interspeech |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| isca-hueber08b_interspeech |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| isca-hueber09_interspeech |  |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| End-to-End Deep Learning Speech Recognition Model for Silent Speech Challenge |  |  |
| Silent versus modal multi-speaker speech recognition from ultrasound and video | 2021 |  |
| isca-ribeiro21_interspeech |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces | 2021 |  |
| Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces |  |  |
| Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers | 2026 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks | 2023 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces | 2012 |  |
| Towards Robust Ultrasound-based Silent Speech Recognition: Learning Physics-Aware and Context-Rich Representations | 2026 |  |
| Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging | 2011 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |

## ultrasound-recognizer-lip-camera-view

- Table: [`ultrasound-recognizer-lip-camera-view.csv`](ultrasound-recognizer-lip-camera-view.csv) (7329 slot-filled, 81 pattern match, usual design in 2, 6 read in full)
- Inclusion rule: Recognizers that output phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (ultrasound tongue imaging with or without lip video, surface EMG, EMA or EPG, a laryngograph only together with such a signal, EEG) and report a recognition score; the design label is the sensor set and, where a lip camera is used, its view (frontal, profile, both). Dated against the target first public 2008-09 (prior before 2008-03; [concurrent] 2008-03 to 2009-03; later after 2009-03). Boundary: systems that take the speech signal at test, visuo-acoustic mappings without a recognizer, acquisition, phonetics and training studies, lip-video-only recognizers and reviews are excluded; versions of one paper are merged by title; a different paper reporting the same experiment counts as a separate same-group study. Population: candidates whose main text pairs ultrasound with lip, optical, camera or video terms, plus the recognizers of non-acoustic signals dated up to 2008 from the topic table articulatory-signal-continuous-phone-recognition.
- Used in: [Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface](../../reviews/phone-recognition-from-ultrasound-and-optical-video-sequences-for-a-silent-speech-interface/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Session Independent Non-Audible Speech Recognition Using Surface Electromyograph | 2005 |  |
| Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Arc | 2007 |  |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography | 2009 |  |
| Hidden Markov Model Classification of Myoelectric Signals in Speech | 2001 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition   from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Towards Continuous Speech Recognition Using Surface Electromyography | 2006 |  |
| Speech Recognition Using EMG; Mime Speech Recognition | 2003 |  |
| Speech Recognition for Vocalized and Subvocal Modes of Production using Surface | 2008 |  |
| Automatic Speech Recognition Experiments with Articulatory Data | 2006 |  |
| Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography | 2006 |  |
| Wavelet-based Front-End for Electromyographic Speech Recognition | 2007 |  |
| Continuous Speech Recognition Using Articulatory Data | 2000 |  |
| Brain wave recognition of words | 1997 |  |

## ultrasound-to-speech-input-streams

- Table: [`ultrasound-to-speech-input-streams.csv`](ultrasound-to-speech-input-streams.csv) (7329 slot-filled, 51 pattern match, usual design in 7, 4 read in full)
- Inclusion rule: Ultrasound-to-acoustic mapping studies (a trained model from ultrasound tongue images, with or without lip video, to acoustic features or a waveform); design compared: ultrasound only versus ultrasound plus lip video at the input. Boundary: recognition-only, contour tracking, inverse mapping and reviews are excluded; versions count once.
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

## video-to-speech-visual-input-stream

- Table: [`video-to-speech-visual-input-stream.csv`](video-to-speech-visual-input-stream.csv) (7329 slot-filled, 165 pattern match, usual design in 76, 4 read in full)
- Inclusion rule: Include the video-to-speech population of components/M06/video-to-speech-synthesis (speech waveform synthesized from talking-face or lip video, audio muted at test) and count, from the full text with the reference list removed, the visual input named: a mouth or lip crop, the full face, an optical-flow stream. Boundary: a study counts under every input its text names (upper bound; related-work mentions included); audio-visual enhancement with noisy audio at test, talking-head generation and video-to-text-to-speech pipelines excluded; versions counted once.
- Used in: [From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech](../../reviews/from-faces-to-voices-learning-hierarchical-representations-for-high-quality-video-to-speech/), [Improved Speech Reconstruction from Silent Video](../../reviews/improved-speech-reconstruction-from-silent-video/), [Vid2speech: Speech Reconstruction from Silent Video](../../reviews/vid2speech-speech-reconstruction-from-silent-video/)

## visual-speech-roi-selection

- Table: [`visual-speech-roi-selection.csv`](visual-speech-roi-selection.csv) (7329 slot-filled, 1108 pattern match, usual design in 133, 8 read in full)
- Inclusion rule: Visual or audio-visual speech recognition decoders in the filtered population, classified by the facial region their own method feeds the visual front end: mouth or lip RoI (with or without margin), lower-face RoI including jaw and cheeks, whole face, or isolated extraoral regions (upper face, cheeks without the mouth); and whether they compare regions. Boundary: full-face tracking or recording followed by a mouth crop counts as a mouth RoI; region mentions in related work or citations of the target are not designs (pattern counts are mention counts, checked for prior and concurrent hits); video-to-speech synthesis is outside the population but its region comparisons are named as cross-task priors.
- Used in: [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../../reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/), [Efficient Face Model for Lip Reading](../../reviews/efficient-face-model-for-lip-reading/), [Enhancing Lip Reading with Multi-Scale Video and Multi-Encoder](../../reviews/enhancing-lip-reading-with-multi-scale-video-and-multi-encoder/), [Exploring ROI size in deep learning based lipreading](../../reviews/exploring-roi-size-in-deep-learning-based-lipreading/), [Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network](../../reviews/indonesian-lip-reading-detection-and-recognition-based-on-lip-shape-using-face-mesh-and-long-term-re/), [Is Lip Region-of-Interest Sufficient for Lipreading?](../../reviews/is-lip-region-of-interest-sufficient-for-lipreading/), [Learn an Effective Lip Reading Model without Pains](../../reviews/learn-an-effective-lip-reading-model-without-pains/), [Resolution limits on visual speech recognition](../../reviews/resolution-limits-on-visual-speech-recognition/), [The challenge of multispeaker lip-reading](../../reviews/the-challenge-of-multispeaker-lip-reading/), [The NPU-ASLP-LiAuto System Description for Visual Speech Recognition in CNVSRC 2023](../../reviews/the-npu-aslp-liauto-system-description-for-visual-speech-recognition-in-cnvsrc-2023/)

## wearable-inertial-silent-speech-sensing

- Table: [`wearable-inertial-silent-speech-sensing.csv`](wearable-inertial-silent-speech-sensing.csv) (7329 slot-filled, 13 pattern match, usual design in 14, 3 read in full)
- Inclusion rule: Silent-speech studies (any task) whose ledger or full text names wearable accelerometers, gyroscopes or IMUs on the face, jaw or neck; the design compared is the inertial quantity used (acceleration only, gyroscope or attitude angles) and whether sensor count, subsets or axes are compared. Boundary: body-conduction microphones and accelerometers used only as vibration pickups for voiced speech, EMA/magnetic tracking without inertial sensors, and hand or body gesture IMUs are outside when read; versions count once.
- Used in: [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../../reviews/a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/), [Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics](../../reviews/efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces/), [Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm](../../reviews/silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith/)

## wearable-integrated-dry-emg-speech-sensing

- Table: [`wearable-integrated-dry-emg-speech-sensing.csv`](wearable-integrated-dry-emg-speech-sensing.csv) (7329 slot-filled, 21 pattern match, usual design in 16, 2 read in full)
- Inclusion rule: Surface-EMG speech or silent-speech decoding studies whose electrodes are dry, textile or printed and mounted on a worn object or garment (headphones, earphones, around-ear frame, glasses, mask, collar or choker, headband, patch-free garment) rather than adhesive gel electrodes placed one by one. Boundary: tattoo-like or adhesive dry patches count as dry electrodes but not as integrated into a worn object; wet adhesive arrays, non-speech EMG and non-EMG wearables (strain, acoustic) are excluded when read; versions count once.
- Used in: [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../../reviews/a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/), [SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition](../../reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition/), [Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition](../../reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition/), [Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones](../../reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho/)

## wearable-mechanical-speech-sensor-transduction

- Table: [`wearable-mechanical-speech-sensor-transduction.csv`](wearable-mechanical-speech-sensor-transduction.csv) (7329 slot-filled, 29 pattern match, usual design in 5, 4 read in full)
- Inclusion rule: Speech or silent-speech decoders (word, command or sentence recognition) whose sensor is worn on or against the skin of the face, jaw or neck and measures skin or articulator motion: strain gauge or textile strain sensor, piezoresistive, piezoelectric, triboelectric, ionic hydrogel, inertial unit, worn infrared distance sensor, or worn optical marker tracking; the design compared is the transduction principle and whether a channel reports a scalar or a multi-axis quantity. Boundary: external cameras (lip video, motion capture with markers filmed from a distance, e.g. doi-10.1587-elex.6.77, isca-heckmann03_avsp) are not worn and are excluded, as are radar, intraoral palatal plates, electrophysiological or biomagnetic muscle signals, reviews, datasets and studies without a decoder; reports of one study are merged by title. A whole-collection keyword search for marker, motion-capture, infrared, inertial and optical-sensor terms near speech-recognition terms supplied further candidates and the recall sample.
- Used in: [Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise](../../reviews/soft-multiaxial-strain-mapping-interface-with-ai-driven-decoding-for-silent-speech-in-noise/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency |  |  |
| Wearable intelligent throat enables natural speech in stroke patients with dysarthria |  |  |
| NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction |  |  |
| TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction | 2025 |  |
| A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors |  |  |
| Decoding lip language using triboelectric sensors with deep learning | 2022 |  |
| doi-10.1038-s41467-022-33457-9 |  |  |
| doi-10.1038-s41467-023-35893-7 |  |  |
| doi-10.1038-s41467-025-68228-9 |  |  |
| doi-10.1038-s41528-024-00315-1 |  |  |
| doi-10.1109-access.2024.3356597 |  |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| doi-10.1145-3519391.3519399 |  |  |
| Electrospun Surface-Modified Epidermal Strain Sensors Enable Silent Speech and Hand Gesture Recognition for Virtual Reality Interaction | 2026 |  |
| Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor |  |  |
| Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors | 2024 |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise | 2026 |  |
| nano-16-00520-silentgesture | 2026 |  |
| Flexible Self-Powered Low-Decibel Voice Recognition Mask | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on wearable | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on weara | 2024 |  |
| Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Sensor | 2024 |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction | 2026 |  |
| TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction | 2026 |  |
| Wearable intelligent throat enables natural speech in stroke patients with dysarthria | 2026 |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise | 2026 |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noisy Environments | 2026 |  |
| Electrospun Surface-Modified Epidermal Strain Sensors Enable Silent Speech and Hand Gesture Recognition for Virtual Reality Interaction | 2026 |  |
| An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech communication | 2026 |  |
| Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor | 2021 |  |
| Decoding lip language using triboelectric sensors with deep learning | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor | 2023 |  |
| Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces | 2026 |  |

## whisper-conversion-visual-input

- Table: [`whisper-conversion-visual-input.csv`](whisper-conversion-visual-input.csv) (7345 slot-filled, 79 pattern match, usual design in 5, 5 read in full)
- Inclusion rule: Systems that generate audible speech from unvoiced or silent speech signals: non-audible murmur, whispered or other unvoiced body-conducted speech, or articulatory measurements (ultrasound, lip or face video or motion capture, EMA, EMG, neural recordings), by frame mapping or by recognition followed by synthesis. Excluded: recognizers and speaker-identification systems without speech output, input that carries an artificial voiced source (electrolarynx, small sound-source devices), enhancement of noisy voiced speech, talking-head synthesis, acoustic-to-articulatory inversion, analyses, corpora and reviews. Versions merged by title. Dated against the target's first public month 2008-09 (Interspeech 2008 version): prior = first public before 2008-03, [concurrent] = 2008-03 to 2009-03, [later] after; the authors' own Speech Prosody paper (2008-05) is [concurrent] and is not counted as prior. Design compared: whether the converter takes an unvoiced acoustic channel (NAM or whisper) together with face or lip motion as input. Boundary: a visual channel without any acoustic input (Ouisper, segmental vocoder) or with a voiced, measured pitch (Engwall 2005) is not the target design.
- Used in: [Improvement to a NAM-captured whisper-to-speech system](../../reviews/improvement-to-a-nam-captured-whisper-to-speech-system/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Acoustic Compensation Method for Accepting Different Recording Devices in Body-Conducted Voice Conversion | 2010 |  |
| Whispered-to-voiced Alaryngeal Speech Conversion with Generative Adversarial Networks |  |  |
| End-to-End Whisper to Natural Speech Conversion using Modified Transformer Network |  |  |
| Attention-Guided Generative Adversarial Network for Whisper to Normal Speech Conversion (AGAN-W2SC) |  |  |
| Generative Models for Improved Naturalness, Intelligibility, and Voicing of Whispered Speech |  |  |
| WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions |  |  |
| Vocoder-Free Non-Parallel Conversion of Whispered Speech With Masked Cycle-Consistent Generative Adversarial Networks |  |  |
| Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models | 2024 |  |
| MaskCycleGAN-based Whisper to Normal Speech Conversion | 2024 |  |
| Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset | 2025 |  |
| WhisperVC: Decoupled Cross-Domain Alignment and Speech Generation for Low-Resource Whisper-to-Normal Conversion |  |  |
| FlowW2N: Whispered-to-Normal Speech Conversion via Flow-Matching | 2026 |  |
| WhispEar: A Bi-directional Framework for Scaling Whispered Speech Conversion via Pseudo-Parallel Whisper Generation | 2026 |  |
| Voice conversion for various types of body transmitted speech | 2009 |  |
| Voice conversion for enhancing various types of body-conducted speech detected with non-audible murmur microphone | 2010 |  |
| doi-10.1145-3544548.3580706 |  |  |
| Conversion of body conducted unvoiced speech (murmur) to normal speech using hidden Markov model (HMM) | 2018 |  |
| Integrating Gray Wolf Optimization with Deep Learning for Enhancing NAM-to-Speech Conversion | 2024 |  |
| Technologies for Processing Body-Conducted Speech Detected with Non-Audible Murmur Microphone | 2009 |  |
| Multimodal HMM-based speech-to-speech conversion system for silent speech interfaces | 2009 |  |
| Non-audible murmur enhancement based on statistical conversion using air- and body-conductive microphones in noisy environments | 2015 |  |
| Predicting F0 and voicing from NAM-captured whispered speech | 2008 |  |
| VocalHUM: real-time whisper-to-speech enhancement for patients with vocal frailty | 2023 |  |
| Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion | 2022 |  |
| Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion |  |  |
| Improvement Speaker Similarity for Zero-Shot Any-to-Any Voice Conversion of Whispered and Regular Speech |  |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs | 2018 |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs |  |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement based on Real-Time Statistical Voice Conversion |  |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion | 2018 |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion |  |  |
| Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models | 2024 |  |
| NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models | 2025 |  |
| NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models |  |  |
| Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones in Noisy Environments |  |  |
| Technologies for Processing Body-Conducted Speech Detected with Non-Audible Murmur Microphone | 2009 |  |
| Improving Intelligibility of Enhanced Non-Audible Murmur Speech in Noisy Environments | 2015 |  |
| Improving intelligibility of Nonaudible Murmur Enhancement in Noisy Environments / 非可聴つぶやき強調音声の雑音環境下における明瞭性改善 | 2015 |  |
| Real-time statistical voice conversion implementation on DSP | 2013 |  |
| Silent Communication: whispered speech-to-clear speech conversion | 2010 |  |
| Acoustic compensation method for accepting different recording devices in body-conducted voice conversion | 2010 |  |
| Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database | 1998 |  |
| Articulatory synthesis using corpus-based estimation of line spectrum pairs | 2005 |  |
| NAM-to-Speech Conversion with Gaussian Mixture Models | 2005 |  |
| Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion | 2006 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| Speech synthesis from real time ultrasound images of the tongue | 2004 |  |
| Statistical mapping between articulatory movements and acoustic spectrum using a Gaussian mixture model | 2008 |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
