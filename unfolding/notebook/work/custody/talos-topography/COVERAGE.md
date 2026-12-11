# Talos coverage and verification

{
  "scope": "author-credit line through final note; deposit front matter, attachment inventory and hash footer excluded",
  "subject_version": "#1842 v1.2",
  "source_line_start": 79,
  "source_line_end": 693,
  "addressed_blocks": 287,
  "numbered_paragraphs": 119,
  "notes": 49,
  "block_kinds": {
    "prose": 51,
    "separator": 17,
    "heading": 17,
    "numbered-paragraph": 119,
    "plate-link": 8,
    "caption": 8,
    "provenance": 17,
    "table": 1,
    "note": 49
  },
  "reviewed_commentary_targets": 18,
  "blocks_with_specific_routes": 21,
  "remaining_numbered_targets": [
    "0.1",
    "0.2",
    "0.3",
    "0.4",
    "0.5",
    "0.7",
    "0.8",
    "1.1",
    "1.2",
    "1.4",
    "1.5",
    "1.6",
    "1.7",
    "10.1",
    "10.10",
    "10.11",
    "10.12",
    "10.2",
    "10.4",
    "10.5",
    "10.6",
    "10.7",
    "10.8",
    "10.9",
    "11.1",
    "11.2",
    "11.3",
    "11.4",
    "11.5",
    "11.6",
    "11.7",
    "12.1",
    "13.1",
    "13.2",
    "13.4",
    "2.1",
    "2.10",
    "2.11",
    "2.2",
    "2.3",
    "2.4",
    "2.5",
    "2.6",
    "2.7",
    "2.9",
    "3.1",
    "3.10",
    "3.11",
    "3.2",
    "3.4",
    "3.5",
    "3.6",
    "3.7",
    "3.9",
    "4.2",
    "4.3",
    "4.4",
    "4.5",
    "4.6",
    "5.10",
    "5.11",
    "5.12",
    "5.2",
    "5.3",
    "5.4",
    "5.6",
    "5.7",
    "5.8",
    "5.9",
    "6.1",
    "6.10",
    "6.2",
    "6.3",
    "6.4",
    "6.5",
    "6.6",
    "6.7",
    "6.9",
    "7.1",
    "7.2",
    "7.3",
    "7.4",
    "8.1",
    "8.2",
    "8.3",
    "8.4",
    "8.5",
    "8.6",
    "9.1",
    "9.2",
    "9.3",
    "9.4",
    "9.5",
    "9.6",
    "9.7",
    "A.1",
    "A.2",
    "A.4",
    "A.6",
    "A.8",
    "A.9"
  ],
  "clause_level_grounding_complete": false
}

## Inspected routes

| Entry | Paragraph | Kind |
|---|---|---|
| TM-01 | 0.6 | editorial construction |
| TM-02 | 1.3 | historical-literary argument |
| TM-03 | 2.8 | reading and classification |
| TM-04 | 3.3 | primary-text route |
| TM-05 | 3.8 | architectural hypothesis |
| TM-06 | 4.1 | testimony and structural inference |
| TM-07 | 5.1 | architectural inference |
| TM-08 | 5.5 | placement argument |
| TM-09 | 6.8 | finite combinatorial fact plus literary interpretation |
| TM-10 | 9.8 | reported measurements and interpretation |
| TM-11 | 9.9 | comparative historical argument |
| TM-12 | 9.11 | negative experimental result and calibration history |
| TM-13 | 10.3 | philological argument and bounded reception study |
| TM-14 | A.3 | source-critical argument |
| TM-15 | A.5 | reception and provenance argument |
| TM-16 | A.7 | documented reception use |
| TM-17 | 9.10 | structural counterfactual |
| TM-18 | 13.3 | editorial specification and institutional claims |

## Mechanical checks

```json
{
  "source_hashes": 15,
  "block_partition": "all nonblank lines in the declared body scope, exactly once",
  "gospel_matchings": [
    [
      [
        "Matthew",
        "Luke"
      ],
      [
        "Mark",
        "John"
      ]
    ],
    [
      [
        "Matthew",
        "Mark"
      ],
      [
        "Luke",
        "John"
      ]
    ],
    [
      [
        "Matthew",
        "John"
      ],
      [
        "Luke",
        "Mark"
      ]
    ]
  ],
  "seven_cells": 63,
  "seven_rounded_matrix_residual_max_difference": 8.97959183673025e-05,
  "seven_largest_residual": [
    "Rome",
    "Pergamum"
  ],
  "seven_reported_assignment_p": 0.9783,
  "historical_experiment_reruns": 0,
  "instrument_register_repeated_ids_preserved": {
    "RA-CAL-01": 2,
    "RA-CTL-01": 2
  },
  "paired_accounts_required_and_present": 18,
  "inferential_rule_checks": {
    "kind": "synthetic rule checks, not historical experiments",
    "fixtures": [
      {
        "fixture": "textual_relation_historical_direction",
        "input": {
          "ground_kind": "textual_relation",
          "conclusion_kind": "historical_direction"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "direction_not_supplied_by_this_ground"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "negative_assignment_historical_direction",
        "input": {
          "ground_kind": "negative_assignment",
          "conclusion_kind": "historical_direction"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "direction_not_supplied_by_this_ground"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "canonical_position_historical_direction",
        "input": {
          "ground_kind": "canonical_position",
          "conclusion_kind": "historical_direction"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "direction_not_supplied_by_this_ground"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "genre_classification_historical_direction",
        "input": {
          "ground_kind": "genre_classification",
          "conclusion_kind": "historical_direction"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "direction_not_supplied_by_this_ground"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "dated_vision_composition_date",
        "input": {
          "ground_kind": "dated_vision",
          "conclusion_kind": "composition_date"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "event_to_composition_bridge_missing"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "conventional_standing_historical_truth",
        "input": {
          "ground_kind": "conventional_standing",
          "conclusion_kind": "historical_truth"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "standing_is_not_the_missing_warrant"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "textual_differentiation_separate_production",
        "input": {
          "ground_kind": "textual_differentiation",
          "conclusion_kind": "separate_production"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "differentiation_to_production_bridge_missing"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "experience_reading_no_textual_mediation",
        "input": {
          "ground_kind": "experience_reading",
          "conclusion_kind": "no_textual_mediation"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "experience_does_not_exclude_reading"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "source_reports_claim_claim_true",
        "input": {
          "ground_kind": "source_reports_claim",
          "conclusion_kind": "claim_true"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "report_to_truth_bridge_missing"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "replication",
        "input": {
          "ground_kind": "reported_measurement",
          "conclusion_kind": "independent_replication",
          "reuses_same_input": true
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "reused_input_is_not_independent_replication"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "bounded_relation",
        "input": {
          "ground_kind": "textual_relation",
          "conclusion_kind": "textual_relation"
        },
        "output": {
          "result": "no_rule_finding",
          "reasons": [],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "bounded_assignment",
        "input": {
          "ground_kind": "negative_assignment",
          "conclusion_kind": "negative_assignment"
        },
        "output": {
          "result": "no_rule_finding",
          "reasons": [],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "bounded_testimony",
        "input": {
          "ground_kind": "source_reports_claim",
          "conclusion_kind": "source_reports_claim"
        },
        "output": {
          "result": "no_rule_finding",
          "reasons": [],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "supplied_bridge",
        "input": {
          "ground_kind": "textual_relation",
          "conclusion_kind": "historical_direction",
          "warranted_bridge": true
        },
        "output": {
          "result": "no_rule_finding",
          "reasons": [],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      }
    ],
    "label_exchange_checks": 56,
    "no_rule_finding_means": "no listed error found; not historical truth or complete warrant"
  },
  "actual_seven_input_reuse_edge": {
    "result": "unlicensed_transition",
    "reasons": [
      "reused_input_is_not_independent_replication"
    ],
    "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
  }
}
```

Unreviewed block routes remain navigation and declared citations. Primary note pointers are retained, not independently re-collated. Historical experiment reruns: zero. Interface generated locally; live deployment not claimed.
