"""Builds rubrics/training_examples.json and rubrics/training_data.csv from the screened sheet."""
import pandas as pd, json
SRC='/mnt/user-data/uploads/climate_regulation_humanreview_fod_dnr_1.csv'
d=pd.read_csv(SRC,dtype=str,keep_default_na=False,encoding='cp1252')
d=d[d['#'].str.strip()!=''].copy()
d.to_csv('rubrics/training_data.csv',index=False,encoding='utf-8')
FIELDS=[c for c in d.columns if c not in('#','typology')]
extra={'13':('Global Carbon Budget 2025','Friedlingstein et al.','Earth System Science Data'),
 '40':('The enduring world forest carbon sink','Pan, Birdsey, Phillips et al.','Nature'),
 '31':('Yang et al. (2023) Evapotranspiration trends','Yang et al.','Nature Reviews Earth & Environment'),
 '33':('Liu et al. (2021)','Liu et al.','Agricultural and Forest Meteorology'),
 '25':('Healey et al. (2025) Forest albedo offsets carbon','Healey et al.','Environmental Research Letters'),
 '27':('Hasler et al. (2024) Climate-positive reforestation','Hasler et al.','Nature Communications'),
 '47':('Indicators of Global Climate Change 2024: annual update of key indicators of the state of the climate system and human influence','Forster et al.','Earth System Science Data')}
out=[]
for n,(title,auth,jour) in extra.items():
    r=d[d['#']==n].iloc[0]
    o={'full_paper_title':title,'authors':auth,'journal':jour}
    for c in FIELDS:
        v=r[c].strip()
        o[c]=(v[:350] if v else None)
    o['full_paper_title']=title
    out.append({'input':{'title':title,'year':r['publication_year'] or None,'doi':r['doi/link'] or None,'abstract':'(abstract not stored in the training sheet)'},'output':o})
json.dump(out,open('rubrics/training_examples.json','w'),indent=1,ensure_ascii=False)
keys=['full_paper_title','authors','journal']+FIELDS
desc={
'full_paper_title':'Complete title exactly as in the record (copy the Title field).',
'authors':'First author surname + "et al." (or all authors if two or fewer).',
'journal':'Journal, report series or repository (e.g. arXiv). null if not stated.',
'NCP':'Always "Climate regulation".',
'paper_short_title':'Short label: "FirstAuthor et al. (year) topic".',
'publication_year':'Four-digit year.',
'doi/link':'DOI (10.xxxx/...) or full URL; null if not given.',
'focus_area':'Main subject, e.g. "Ocean heat content", "Forest albedo vs carbon". Use "//" between items.',
'include_exclude':'"include" if the paper reports measurable status or trend evidence for ecosystem-based climate regulation; otherwise "exclude".',
'reason_for_exclusion':'Only when exclude: short reason (e.g. purely biophysical, preprint, duplicate, engineered CDR, policy only). Otherwise null.',
'key_methods_data':'Data and methods used (e.g. Argo floats, DGVMs, satellite + inventories).',
'indicators_measured':'Indicators measured, separated by " ; ".',
'spatial_datasets_available':'"yes" only if the text says spatial data are available; otherwise null.',
'spatial_datasets_download_link':'URL or data statement for downloading datasets; null if absent.',
'summary_highlights':'Key quantitative findings in 1-3 short items separated by "//". Keep numbers and units exactly as stated.',
'Scale':'global, regional (name it) or country name.',
'Realm':'marine, terrestrial, freshwater, terrestrial+marine.',
'current_status_quantative':'Current-state number with units and uncertainty exactly as stated.',
'status_timeperiod':'Period the status refers to.',
'current_status_qualitative':'Short phrase: increasing, decreasing, stable, record high, etc.',
'regional_trends':'Regional trends with numbers if given; separate items with "//".',
'global_trends':'Global trend statement(s); separate items with "//".',
'trend_timeperiod':'Period the trend covers (e.g. 1990-2019).',
'potential_ncp':'Capacity of nature to provide the NCP (what could be provided).',
'realised_ncp':'Actual amount of the NCP provided/used.',
'environmental_condition':'State of the underlying ecosystem or climate condition.',
'impact_on_people':'Stated consequence for people (food, health, livelihoods, hazards).',
'notes':'Caveats, e.g. preprint, duplicate, model-based, abstract only.'}
rub={'name':'NCP 4 Climate regulation: status and trend extraction',
'instructions':'You extract structured information on the status and trend of NCP 4 (regulation of climate) from one included paper, for an IPBES assessment. Use ONLY the text provided (title, year, DOI, abstract). Never invent numbers, links or authors; use null when a field is not stated. Keep numbers and units exactly as written. Match the style of the examples (short phrases, "//" between multiple items). The training examples were built from titles and curated notes; real inputs may only have an abstract, so many fields will legitimately be null.',
'fields':[{'key':k,'description':desc.get(k,'')} for k in keys]}
json.dump(rub,open('rubrics/extraction_ncp4_climate.json','w'),indent=1,ensure_ascii=False)
print(len(keys),'fields;',len(out),'examples;',len(d),'training rows')
