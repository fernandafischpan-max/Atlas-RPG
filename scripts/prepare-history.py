#!/usr/bin/env python3
"""Convert locally supplied academic datasets using an explicitly reviewed crosswalk.
No automatic modern-country matching. Python standard library only.
"""
import argparse, csv, json, math, datetime, pathlib
YEARS = (1914,1933,1962,2000)
COW = 'Correlates of War NMC v7; https://correlatesofwar.org/data-sets/national-material-capabilities/'
MAP = 'CShapes 2.0; https://icr.ethz.ch/data/cshapes/; CC BY-NC-SA 4.0'
def rows(path):
    with open(path, encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))
def convert(crosswalk, nmc=None, geo=None, maddison=None):
    links = rows(crosswalk); entities=[]; indicators=[]; maps=[]; seen=set()
    for r in links:
        key=(int(r['epoch']),r['entity_id'])
        if key[0] not in YEARS or key in seen or not r['entity_id'] or not r['review_notes'].strip(): raise ValueError(f'Invalid or duplicate mapping: {key}')
        seen.add(key)
    if nmc:
        lookup={}
        for r in rows(nmc):
            key=(int(r['year']),int(r['ccode']))
            if key in lookup: raise ValueError(f'Duplicate NMC observation {key}')
            lookup[key]=r
        used=set()
        for r in links:
            if not r.get('cow_code'): continue
            year=int(r['epoch']); key=(year,int(r['cow_code']))
            if key in used: raise ValueError(f'Duplicate NMC assignment: {key}')
            used.add(key)
            row=lookup.get(key)
            if row is None: continue
            for col,metric in [('tpop','population'),('milper','military_personnel')]:
                try: v=float(row[col])
                except (ValueError,TypeError,KeyError): continue
                if not math.isfinite(v) or v<0: continue
                indicators.append(dict(epoch=year,entity_id=r['entity_id'],reference_year=year,metric=metric,value=v*1000,unit='persons',source=COW,confidence='estimate',notes='NMC reported thousands converted to persons. Source quality varies. Crosswalk review: '+r['review_notes']))
    if maddison:
        # CSV exported from MPD 2023 Full data: countrycode, year, gdppc, pop.
        # The reviewed crosswalk must explicitly match the territorial scope.
        lookup={}
        for m in rows(maddison):
            key=(m['countrycode'],int(m['year']))
            if key in lookup: raise ValueError(f'Duplicate Maddison observation: {key}')
            lookup[key]=m
        for r in links:
            code=r.get('maddison_code','').strip()
            if not code: continue
            year=int(r['epoch']); m=lookup.get((code,year))
            if not m: continue
            try: per=float(m['gdppc']); pop=float(m['pop'])
            except (ValueError,TypeError,KeyError): continue
            if not (math.isfinite(per) and math.isfinite(pop) and per>0 and pop>0 and math.isfinite(per*pop*1000)): continue
            indicators.append(dict(epoch=year,entity_id=r['entity_id'],reference_year=year,metric='gdp_ppp',value=per*pop*1000,unit='international dollars (2011)',source='Maddison Project Database 2023; Bolt and van Zanden; https://research.rug.nl/en/datasets/maddison-project-database-2023/',confidence='estimate',notes='GDP per capita times population (thousands converted to persons); reviewed territorial match: '+r['review_notes']))
    if geo:
        raw=json.loads(pathlib.Path(geo).read_text(encoding='utf-8-sig'))
        if raw.get('type')!='FeatureCollection': raise ValueError('Expected FeatureCollection')
        # Input must have normalized ISO dates and stable source IDs, from the source codebook.
        for year in YEARS:
            date=datetime.date(year,1,1); ids={}; features=[]
            for r in links:
                if int(r['epoch'])==year and r.get('map_id'):
                    if r['map_id'] in ids: raise ValueError('Duplicate map mapping')
                    ids[r['map_id']]=r['entity_id']
            for f in raw['features']:
                p=f['properties']; start=datetime.date.fromisoformat(p['start_date']); end=datetime.date.fromisoformat(p['end_date'])
                if end<start: raise ValueError('Reversed source interval')
                if start<=date<=end and str(p['source_id']) in ids:
                    features.append(dict(type='Feature',properties=dict(entity_id=ids[str(p['source_id'])]),geometry=f['geometry']))
            if features: maps.append(dict(epoch=year,source=MAP,confidence='approximation',notes=f'Partial reviewed crosswalk, {date}; source date intervals inclusive; unmapped territories omitted.',geojson=dict(type='FeatureCollection',features=features)))
    return dict(entities=entities,indicators=indicators,maps=maps)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--crosswalk',required=True);p.add_argument('--nmc');p.add_argument('--geo');p.add_argument('--maddison');p.add_argument('--out',required=True);a=p.parse_args()
    if not (a.nmc or a.geo or a.maddison): p.error('Supply at least one local dataset')
    result=convert(a.crosswalk,a.nmc,a.geo,a.maddison);pathlib.Path(a.out).write_text(json.dumps(result,ensure_ascii=False,allow_nan=False),encoding='utf-8');print(f"{len(result['indicators'])} indicators; {len(result['maps'])} map snapshots. Review coverage before import.")
