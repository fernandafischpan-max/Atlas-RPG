// Same-era, source-anchored game imputation. Never inserted into historical_indicators.
const units={population:'persons',gdp_nominal:'USD current',gdp_ppp:'international dollars (2011)',military_personnel:'persons'};
const positive=x=>Number.isFinite(x)&&x>0;
const median=xs=>{const a=[...xs].sort((x,y)=>x-y),i=Math.floor(a.length/2);return a.length%2?a[i]:(a[i-1]+a[i])/2;};
const round=(x,metric)=>metric==='population'||metric==='military_personnel'?Math.max(1,Math.round(Number(x.toPrecision(2)))):Number(x.toPrecision(2));
export function estimateEpoch(db,epoch){
 const entities=db.prepare('SELECT id,kind FROM historical_entities WHERE epoch=?').all(epoch);
 const data=new Map(entities.map(e=>[e.id,{}]));
 for(const r of db.prepare("SELECT * FROM historical_indicators WHERE epoch=? AND reference_year=? AND value IS NOT NULL AND confidence IN ('verified','estimate')").all(epoch,epoch))if(units[r.metric]===r.unit&&Number.isFinite(r.value)&&r.value>=0&&data.has(r.entity_id))data.get(r.entity_id)[r.metric]=r;
 const out=new Map();
 const rules=[['gdp_ppp','population'],['population','gdp_ppp'],['gdp_nominal','population'],['population','gdp_nominal'],['military_personnel','population']];
 for(const entity of entities){const actual=data.get(entity.id),estimated={};for(const [metric,anchor] of rules){if(actual[metric]||estimated[metric]||!positive(actual[anchor]?.value))continue;
  // Restrict to same political type; never use imputed inputs or other epochs.
  const peers=entities.filter(e=>e.id!==entity.id&&e.kind===entity.kind).flatMap(e=>{const d=data.get(e.id);return positive(d[metric]?.value)&&positive(d[anchor]?.value)?[{id:e.id,ratio:d[metric].value/d[anchor].value,source:d[metric].source+' / '+d[anchor].source}]:[];}).filter(p=>positive(p.ratio));
  if(peers.length<3)continue;const value=round(actual[anchor].value*median(peers.map(p=>p.ratio)),metric);if(!positive(value)||value>1e16)continue;if(metric==='military_personnel'&&value>actual.population.value)continue;
  const low=round(actual[anchor].value*Math.min(...peers.map(p=>p.ratio)),metric),high=round(actual[anchor].value*Math.max(...peers.map(p=>p.ratio)),metric);
  estimated[metric]={metric,value,unit:units[metric],reference_year:epoch,confidence:'model_estimate',source:'Atlas model: same-era median ratios from '+[...new Set(peers.map(p=>p.source))].join('; '),notes:`Low-confidence game baseline; not a historical observation. Anchor: ${anchor} (${actual[anchor].source}); ${peers.length} peer entities of same type (${peers.map(p=>p.id).join(', ')}). Peer spread is not a statistical confidence interval.`,anchor,peer_count:peers.length,low,high};
 }out.set(entity.id,Object.values(estimated));}return out;
}
// Only uninitialized values in initial-year worlds. No overwrites of game decisions or observations.
export function seedWorldEstimates(db,worldId,epoch,estimates=estimateEpoch(db,epoch)){
 const w=db.prepare('SELECT current_year,cycle FROM worlds WHERE id=?').get(worldId);if(!w||w.current_year!==epoch||w.cycle!==0)return 0;
 const update=db.prepare("UPDATE simulated_indicators SET value=?,confidence='model_estimate',source=?,notes=? WHERE world_id=? AND entity_id=? AND metric=? AND unit=? AND value IS NULL AND confidence='unavailable' AND origin_year=? AND updated_year=?");let n=0;
 for(const [id,rows] of estimates)for(const r of rows)n+=Number(update.run(r.value,r.source,r.notes,worldId,id,r.metric,r.unit,epoch,epoch).changes);return n;
}
export function refreshEstimates(db){let n=0;for(const epoch of [1914,1933,1962,2000]){const estimates=estimateEpoch(db,epoch);for(const w of db.prepare('SELECT id FROM worlds WHERE epoch=? AND current_year=? AND cycle=0').all(epoch,epoch))n+=seedWorldEstimates(db,w.id,epoch,estimates);}return n;}
export function derivedIndicators(rows){const m=Object.fromEntries(rows.filter(x=>Number.isFinite(x.value)&&x.value>=0).map(x=>[x.metric,x]));const result=[];if(positive(m.population?.value))for(const [metric,numerator,factor,unit] of [['gdp_nominal_per_capita','gdp_nominal',1,'USD current/person'],['gdp_ppp_per_capita','gdp_ppp',1,'international dollars (2011)/person'],['military_share','military_personnel',100,'%']])if(m[numerator])result.push({metric,value:m[numerator].value/m.population.value*factor,unit,confidence:m[numerator].confidence==='model_estimate'||m.population.confidence==='model_estimate'?'model_estimate':'calculated',source:'Atlas: '+numerator+' / population',notes:'Calculated from displayed simulation values.'});return result;}
