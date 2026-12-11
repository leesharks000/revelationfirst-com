"""Checks on declared inferential inputs; no natural-language truth oracle."""
def audit(edge):
    reasons=[]
    ground=edge['ground_kind']; conclusion=edge['conclusion_kind']
    bridge=edge.get('bridge',edge.get('warranted_bridge'))
    required={'premises','rule','assumptions','domain','conclusion_kind','warrant_locations'}
    bridged=isinstance(bridge,dict) and required.issubset(bridge) and all(bridge.get(k) for k in ['premises','rule','domain','warrant_locations']) and isinstance(bridge.get('assumptions'),list) and bridge.get('conclusion_kind')==conclusion
    if bridge and not bridged:
        reasons.append('bridge_not_inspectable_or_wrong_conclusion')
    if conclusion=='historical_direction' and ground in {'textual_relation','negative_assignment','canonical_position','genre_classification'} and not bridged:
        reasons.append('direction_not_supplied_by_this_ground')
    for g,c,r in [
        ('dated_vision','composition_date','event_to_composition_bridge_missing'),
        ('conventional_standing','historical_truth','standing_is_not_the_missing_warrant'),
        ('textual_differentiation','separate_production','differentiation_to_production_bridge_missing'),
        ('experience_reading','no_textual_mediation','experience_does_not_exclude_reading'),
        ('source_reports_claim','claim_true','report_to_truth_bridge_missing'),
        ('received_inventory','original_inventory','endpoint_does_not_supply_original_inventory'),
        ('source_reports_attribution','producer_identity','attribution_to_production_bridge_missing'),
        ('intended_writing','completed_lost_work','intention_does_not_establish_completion'),
        ('receiving_classification','original_irrelevance','receiving_category_does_not_settle_original_relation'),
        ('labelled_geometry','historical_intent','construction_to_intent_bridge_missing'),
        ('derived_count','independent_support_for_premises','derived_consequence_is_not_an_independent_witness'),
        ('textual_dependence','separate_completed_production','passage_dependence_does_not_establish_finished_book_sequence'),
        ('receiving_action','coordinated_preventive_intent','action_effect_does_not_supply_coordinated_intent'),
        ('canonical_position','source_ineligibility','position_does_not_settle_source_availability'),
        ('reported_event_date','text_composition_date','narrated_event_is_not_text_production'),
        ('textual_relation','producer_identity','relation_does_not_identify_maker'),
        ('bounded_generation_success','ancient_production_history','modern_generation_is_not_ancient_provenance'),
        ('canonical_membership','publication_permission','membership_does_not_supply_publication_permission')]:
        if ground==g and conclusion==c and not bridged: reasons.append(r)
    if edge.get('input_inventory') is not None and edge.get('output_inventory') is not None and edge['input_inventory']!=edge['output_inventory'] and not bridged:
        reasons.append('changed_inventory_requires_transfer_warrant')
    if conclusion=='independent_replication' and edge.get('reuses_same_input'):
        reasons.append('reused_input_is_not_independent_replication')
    return {'result':'unlicensed_transition' if reasons else ('bridge_registered_for_review' if bridged else 'no_rule_finding'),'reasons':reasons,
            'scope':'declared edge; adequacy of grounds/bridge remains an inspectable judgment'}

def checks():
    pairs=[('textual_relation','historical_direction'),('negative_assignment','historical_direction'),
           ('canonical_position','historical_direction'),('genre_classification','historical_direction'),
           ('dated_vision','composition_date'),('conventional_standing','historical_truth'),
           ('textual_differentiation','separate_production'),('experience_reading','no_textual_mediation'),
           ('source_reports_claim','claim_true'),('received_inventory','original_inventory'),
           ('source_reports_attribution','producer_identity'),('intended_writing','completed_lost_work'),
           ('receiving_classification','original_irrelevance'),('labelled_geometry','historical_intent'),
           ('derived_count','independent_support_for_premises'),('textual_dependence','separate_completed_production'),
           ('receiving_action','coordinated_preventive_intent'),('canonical_position','source_ineligibility'),
           ('reported_event_date','text_composition_date'),('textual_relation','producer_identity'),
           ('bounded_generation_success','ancient_production_history'),('canonical_membership','publication_permission')]
    fixtures=[(g+'_'+c,dict(ground_kind=g,conclusion_kind=c),True) for g,c in pairs]
    fixtures += [('inventory_transfer',dict(ground_kind='inventory_specific_result',conclusion_kind='inventory_specific_result',input_inventory='E1-seven-documents',output_inventory='name-grouped-east'),True),
                 ('replication',dict(ground_kind='reported_measurement',conclusion_kind='independent_replication',reuses_same_input=True),True),
                 ('bounded_relation',dict(ground_kind='textual_relation',conclusion_kind='textual_relation'),False),
                 ('bounded_assignment',dict(ground_kind='negative_assignment',conclusion_kind='negative_assignment'),False),
                 ('bounded_testimony',dict(ground_kind='source_reports_claim',conclusion_kind='source_reports_claim'),False),
                 ('bare_boolean_cannot_license_bridge',dict(ground_kind='textual_relation',conclusion_kind='historical_direction',warranted_bridge=True),True),
                 ('registered_bridge_is_not_certified',dict(ground_kind='textual_relation',conclusion_kind='historical_direction',bridge={'premises':['located-case-1'],'rule':'compare the specified admissible histories','assumptions':['specified class C'],'domain':'declared histories','conclusion_kind':'historical_direction','warrant_locations':['retained argument span']}),False)]
    rows=[]
    for name,e,fails in fixtures:
        a=audit(e)
        assert (a['result']=='unlicensed_transition')==fails,name
        for label in ['received','revelation-first','unpopular','institutional']:
            assert audit(dict(e,account_label=label))==a,(name,label)
        rows.append({'fixture':name,'input':e,'output':a,'label_exchange_checks':4})
    return {'kind':'synthetic rule checks, not historical experiments','fixtures':rows,
            'label_exchange_checks':len(rows)*4,
            'no_rule_finding_means':'no listed error found; not historical truth or complete warrant'}
