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
  "reviewed_commentary_targets": 58,
  "blocks_with_specific_routes": 65,
  "remaining_numbered_targets": [
    "0.1",
    "0.2",
    "0.3",
    "0.4",
    "0.5",
    "0.7",
    "0.8",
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
| TM-07 | 5.11 | architectural inference |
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
| TM-19 | 1.1 | located textual grounds and comparative inference |
| TM-20 | 1.2 | located textual grounds and comparative inference |
| TM-21 | 1.4 | located textual grounds and comparative inference |
| TM-22 | 1.5 | located textual grounds and comparative inference |
| TM-23 | 1.6 | located textual grounds and comparative inference |
| TM-24 | 1.7 | located textual grounds and comparative inference |
| TM-25 | 2.1 | located textual grounds and comparative inference |
| TM-26 | 2.2 | located textual grounds and comparative inference |
| TM-27 | 2.3 | located textual grounds and comparative inference |
| TM-28 | 2.4 | located textual grounds and comparative inference |
| TM-29 | 2.5 | located textual grounds and comparative inference |
| TM-30 | 2.6 | located textual grounds and comparative inference |
| TM-31 | 2.7 | located textual grounds and comparative inference |
| TM-32 | 2.9 | located textual grounds and comparative inference |
| TM-33 | 2.10 | located textual grounds and comparative inference |
| TM-34 | 2.11 | located textual grounds and comparative inference |
| TM-35 | 3.1 | located textual grounds and comparative inference |
| TM-36 | 3.2 | located textual grounds and comparative inference |
| TM-37 | 3.4 | located textual grounds and comparative inference |
| TM-38 | 3.5 | located textual grounds and comparative inference |
| TM-39 | 3.6 | located textual grounds and comparative inference |
| TM-40 | 3.7 | located textual grounds and comparative inference |
| TM-41 | 3.9 | located textual grounds and comparative inference |
| TM-42 | 3.10 | located textual grounds and comparative inference |
| TM-43 | 3.11 | located textual grounds and comparative inference |
| TM-44 | 4.2 | located textual grounds and comparative inference |
| TM-45 | 4.3 | located textual grounds and comparative inference |
| TM-46 | 4.4 | located textual grounds and comparative inference |
| TM-47 | 4.5 | located textual grounds and comparative inference |
| TM-48 | 4.6 | located textual grounds and comparative inference |
| TM-49 | 5.1 | paired textual and architectural route |
| TM-50 | 5.2 | paired textual and architectural route |
| TM-51 | 5.3 | paired textual and architectural route |
| TM-52 | 5.4 | paired textual and architectural route |
| TM-53 | 5.6 | paired textual and architectural route |
| TM-54 | 5.7 | paired textual and architectural route |
| TM-55 | 5.8 | paired textual and architectural route |
| TM-56 | 5.9 | paired textual and architectural route |
| TM-57 | 5.10 | paired textual and architectural route |
| TM-58 | 5.12 | paired textual and architectural route |

## Mechanical checks

```json
{
  "source_hashes": 26,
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
  "paired_accounts_required_and_present": 58,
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
        "fixture": "received_inventory_original_inventory",
        "input": {
          "ground_kind": "received_inventory",
          "conclusion_kind": "original_inventory"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "endpoint_does_not_supply_original_inventory"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "source_reports_attribution_producer_identity",
        "input": {
          "ground_kind": "source_reports_attribution",
          "conclusion_kind": "producer_identity"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "attribution_to_production_bridge_missing"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "intended_writing_completed_lost_work",
        "input": {
          "ground_kind": "intended_writing",
          "conclusion_kind": "completed_lost_work"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "intention_does_not_establish_completion"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "receiving_classification_original_irrelevance",
        "input": {
          "ground_kind": "receiving_classification",
          "conclusion_kind": "original_irrelevance"
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "receiving_category_does_not_settle_original_relation"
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
        "fixture": "bare_boolean_cannot_license_bridge",
        "input": {
          "ground_kind": "textual_relation",
          "conclusion_kind": "historical_direction",
          "warranted_bridge": true
        },
        "output": {
          "result": "unlicensed_transition",
          "reasons": [
            "bridge_not_inspectable_or_wrong_conclusion",
            "direction_not_supplied_by_this_ground"
          ],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      },
      {
        "fixture": "registered_bridge_is_not_certified",
        "input": {
          "ground_kind": "textual_relation",
          "conclusion_kind": "historical_direction",
          "bridge": {
            "premises": [
              "located-case-1"
            ],
            "rule": "compare the specified admissible histories",
            "assumptions": [
              "specified class C"
            ],
            "domain": "declared histories",
            "conclusion_kind": "historical_direction",
            "warrant_locations": [
              "retained argument span"
            ]
          }
        },
        "output": {
          "result": "bridge_registered_for_review",
          "reasons": [],
          "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
        },
        "label_exchange_checks": 4
      }
    ],
    "label_exchange_checks": 76,
    "no_rule_finding_means": "no listed error found; not historical truth or complete warrant"
  },
  "actual_seven_input_reuse_edge": {
    "result": "unlicensed_transition",
    "reasons": [
      "reused_input_is_not_independent_replication"
    ],
    "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
  },
  "eastern_checks": {
    "inventory_scenarios": [
      {
        "name": "received seven documents",
        "documents": 7,
        "occupied_branches": 4,
        "vacancies_if_seven": 3,
        "groups": {
          "James": [
            "James"
          ],
          "Peter": [
            "1 Peter",
            "2 Peter"
          ],
          "John": [
            "1 John",
            "2 John",
            "3 John"
          ],
          "Jude": [
            "Jude"
          ]
        },
        "premise": "Seven branch positions are stipulated from the architecture, not inferred by this count."
      },
      {
        "name": "four names plus unnamed Hebrews",
        "documents": 8,
        "occupied_branches": 5,
        "vacancies_if_seven": 2,
        "groups": {
          "James": [
            "James"
          ],
          "Peter": [
            "1 Peter",
            "2 Peter"
          ],
          "John": [
            "1 John",
            "2 John",
            "3 John"
          ],
          "Jude": [
            "Jude"
          ],
          "unnamed shaft": [
            "Hebrews"
          ]
        },
        "premise": "Seven branch positions are stipulated from the architecture, not inferred by this count."
      },
      {
        "name": "add Epistle of Barnabas, distinct from Hebrews",
        "documents": 9,
        "occupied_branches": 6,
        "vacancies_if_seven": 1,
        "groups": {
          "James": [
            "James"
          ],
          "Peter": [
            "1 Peter",
            "2 Peter"
          ],
          "John": [
            "1 John",
            "2 John",
            "3 John"
          ],
          "Jude": [
            "Jude"
          ],
          "unnamed shaft": [
            "Hebrews"
          ],
          "Barnabas": [
            "Epistle of Barnabas"
          ]
        },
        "premise": "Seven branch positions are stipulated from the architecture, not inferred by this count."
      },
      {
        "name": "add Philip and distinct Barnabas",
        "documents": 10,
        "occupied_branches": 7,
        "vacancies_if_seven": 0,
        "groups": {
          "James": [
            "James"
          ],
          "Peter": [
            "1 Peter",
            "2 Peter"
          ],
          "John": [
            "1 John",
            "2 John",
            "3 John"
          ],
          "Jude": [
            "Jude"
          ],
          "unnamed shaft": [
            "Hebrews"
          ],
          "Philip": [
            "Gospel of Philip"
          ],
          "Barnabas": [
            "Epistle of Barnabas"
          ]
        },
        "premise": "Seven branch positions are stipulated from the architecture, not inferred by this count."
      },
      {
        "name": "Hebrews/Barnabas grouped by Tertullian attribution",
        "documents": 9,
        "occupied_branches": 5,
        "vacancies_if_seven": 2,
        "groups": {
          "James": [
            "James"
          ],
          "Peter": [
            "1 Peter",
            "2 Peter"
          ],
          "John": [
            "1 John",
            "2 John",
            "3 John"
          ],
          "Jude": [
            "Jude"
          ],
          "Barnabas": [
            "Hebrews",
            "Epistle of Barnabas"
          ]
        },
        "premise": "Seven branch positions are stipulated from the architecture, not inferred by this count."
      },
      {
        "name": "grouped Hebrews/Barnabas plus Philip",
        "documents": 10,
        "occupied_branches": 6,
        "vacancies_if_seven": 1,
        "groups": {
          "James": [
            "James"
          ],
          "Peter": [
            "1 Peter",
            "2 Peter"
          ],
          "John": [
            "1 John",
            "2 John",
            "3 John"
          ],
          "Jude": [
            "Jude"
          ],
          "Barnabas": [
            "Hebrews",
            "Epistle of Barnabas"
          ],
          "Philip": [
            "Gospel of Philip"
          ]
        },
        "premise": "Seven branch positions are stipulated from the architecture, not inferred by this count."
      }
    ],
    "hebrews_title_occurrences": 4,
    "revelation_title_occurrences": 1,
    "native_eusebius_locations": 15,
    "review_findings": [
      {
        "target": "5.8 / note 16",
        "finding": "The Polycrates quotation is at HE 3.31.2 in retained Dindorf sectioning, continuing at 3.31.3; note 16 cites 3.31.3. Native marker and physical line are retained instead of silently substituting a line number from another extraction."
      },
      {
        "target": "5.9",
        "finding": "The retained Barnabas text has a printed Rev. 1, 7. 13 cross-reference inside 7.9, plus variant apparatus. It is editorial matter, not an explicit ancient citation of Revelation."
      },
      {
        "target": "5.9 / Plate 3",
        "finding": "The separate-Barnabas candidate shown below Jude cannot be counted again as a second author branch when Hebrews is grouped under Barnabas at the shaft. These are alternative assignments, not simultaneous seats for one name."
      },
      {
        "target": "5.12",
        "finding": "Witnesses document variable inclusion and attribution. The historical transition from a seven-name architecture to seven documents still needs its own time-indexed evidence; the received seven-document boundary supplies no contrary original-completeness proof."
      }
    ]
  },
  "declared_eastern_inferential_boundaries": [
    {
      "result": "unlicensed_transition",
      "reasons": [
        "endpoint_does_not_supply_original_inventory"
      ],
      "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
    },
    {
      "result": "unlicensed_transition",
      "reasons": [
        "attribution_to_production_bridge_missing"
      ],
      "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
    },
    {
      "result": "unlicensed_transition",
      "reasons": [
        "intention_does_not_establish_completion"
      ],
      "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
    },
    {
      "result": "unlicensed_transition",
      "reasons": [
        "receiving_category_does_not_settle_original_relation"
      ],
      "scope": "declared edge; adequacy of grounds/bridge remains an inspectable judgment"
    }
  ],
  "primary_text_verification": {
    "robe_occurrences": 1,
    "revelation_lampstand_tokens": 7,
    "revelation_lamp_tokens": 3,
    "western_cohort_letters": 9,
    "western_both_names": [
      "COL"
    ],
    "all_nt_both_names": [
      "2TI",
      "COL",
      "PHM"
    ]
  },
  "dependency_graph": "acyclic; source-change review reach computed without automatic historical retraction",
  "foundational_sections_complete_as_routes": true,
  "eastern_section_complete_as_routes": true
}
```

Unreviewed block routes remain navigation and declared citations. Primary note pointers are retained, not independently re-collated. Historical experiment reruns: zero. Interface generated locally; live deployment not claimed.
