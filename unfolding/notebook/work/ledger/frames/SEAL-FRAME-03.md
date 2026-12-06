# SEAL-FRAME-03: a learned relation tagger

Sealed before the tagger was trained, 6 December 2026, about 05:45 UTC (00:45 New York). Instrument: frames3.py. Not committed.

## 1. The ruling

The author, 00:26: "y lets repair the seat. and then build the tagget" [tagger]. FRAME-01 and FRAME-02 (surface rules) failed acceptance. Their results file names a tagger trained on MACULA as the route.

## 2. Truth, measure, acceptance: unchanged

SEAL-FRAME-01 §3 (truth), §5 (each NT book held out in turn; precision and recall of (relation, bearer) and (relation, object) pairs per verse, pooled) and §6:
- **F1:** precision ≥ 0.60 for both pair types;
- **F2:** recall ≥ 0.40 for both.

The tagger reads only word forms and punctuation, with the form table built from the other books (SEAL-FRAME-01 §4.1).

## 3. The tagger

3.1 **Candidates.** For each finite verb, every noun and pronoun in the same verse, using form-table analyses.

3.2 **Labels for training.** A candidate is A0 or A1 when it is that verb's argument in MACULA's frame (by word id), otherwise NONE. Training uses the other 26 books only.

3.3 **Features**, all from the form-table analysis and positions:
- the candidate's case, number, gender and class;
- whether a preposition stands directly before it (an article may intervene);
- the signed distance to the verb, bucketed;
- whether punctuation or another finite verb stands between them;
- the verb's voice, mood, person and number;
- number agreement;
- whether the candidate is the nearest nominative or accusative to the verb.

3.4 **Model.** Multinomial logistic regression (scikit-learn, lbfgs, C = 1.0, max_iter 1000, class weights balanced). One model per held-out book.

3.5 **Decoding.** For each verb, the single highest-probability A0 candidate with p ≥ 0.5 and the single highest-probability A1 candidate with p ≥ 0.5, distinct candidates. Pronoun candidates are resolved as SEAL-FRAME-02 R2 (the nearest preceding noun of the same number, within the current and two preceding verses). There is no topic continuity: FRAME-02 showed it lowers precision.

## 4. If it passes

The tagger is applied to the cleaned Septuagint (the repaired seat, once landed), Philo, Josephus and the Greek Thomas. Coverage is reported beside it: the form table knows 82.7% of the Septuagint's tokens against 90.4% of held-out NT tokens. Held-out NT performance is an upper bound for those corpora.

## 5. If it fails

The extractor is not used. The record goes back to the author: the Septuagint's relations would need an annotated Septuagint, or a reading through the Hebrew.
