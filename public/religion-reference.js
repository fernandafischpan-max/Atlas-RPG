// Barro & McCleary, NBER working paper 10438 (2004), tables 1a–1g.
// These are the authors' broad country-year classifications, NOT legal declarations.
// Only 2000 is used. Do not interpolate 1900 or 1970 to other scenario years.
const groups={
 none:'AG AU AT BE BZ BA CM CA KM CG CY CZ DJ DM EC EE FJ FR GA GM DE GH GD GN GY HU IN CI JM KE KI LS MG MW ML MH MU MX FM MM NA NE NG NI NL NZ PG PH PL KN LC VC SM SN SC SL SG SK SB ZA SR CH TZ TG TT UG US UY VN YU ZM ZW BR CL CD CU GQ LT SI BW ID KZ LV RO RU CN KP KR TW BJ BF BI CF TD RW SZ AL LB TR JP MN AO CV GW IE MZ ST SY ER ET BB SE LA',
 catholic:'AD AR BO CO CR DO SV GT HT HN IT LI LU MT MC PA PY PE PT ES VE HR',
 muslim:'AF DZ BH BN EG IR IQ JO KW LY MY MV MR MA OM QA SA SO SD TN AE YE AZ KG TJ TM UZ BD PK',
 protestant:'BS DK FI IS LR NO WS TO GB VU',
 orthodox:'GR AM BY GE MK MD UA',
 buddhist:'BT KH LK TH', hindu:'NP', jewish:'IL'
};
const names={none:['Sem religião estatal','No state religion'],catholic:['Catolicismo','Catholicism'],muslim:['Islã','Islam'],protestant:['Protestantismo (inclui anglicanismo)','Protestantism (includes Anglicanism)'],orthodox:['Cristianismo ortodoxo','Orthodox Christianity'],buddhist:['Budismo','Buddhism'],hindu:['Hinduísmo','Hinduism'],jewish:['Judaísmo','Judaism']};
const index=new Map();for(const [key,ids] of Object.entries(groups))for(const id of ids.split(' ')){if(index.has(id))throw Error('Duplicate religion reference '+id);index.set(id,key);}
export function religionReference(c,epoch){const id=c.entity_id||c.id;if(epoch!==2000||c.kind==='dependent'||!index.has(id))return null;const key=index.get(id);return {value:names[key],source:'https://www.nber.org/papers/w10438',date:'2000',notes:'Barro & McCleary (2004), tables 1a–1g. Broad research classification of state religion, including preferential treatment; not necessarily a constitutional official religion or exact January 1 observation. Not the religion of the entire population.'};}
