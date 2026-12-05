import {join,resolve,relative,isAbsolute} from 'node:path';
import {statSync} from 'node:fs';

// Fail closed in Railway: never silently create the primary DB in ephemeral storage.
export function deploymentConfig(env){
 const railway=Boolean(env.RAILWAY_ENVIRONMENT_ID || env.RAILWAY_PROJECT_ID);
 const port=Number(env.PORT||3000);
 if(!Number.isInteger(port)||port<1||port>65535)throw Error('Invalid PORT');
 const host=env.HOST||(railway?'0.0.0.0':'127.0.0.1');
 const secure=railway||env.COOKIE_SECURE==='true';
 const rawOrigin=env.APP_ORIGIN||(env.RAILWAY_PUBLIC_DOMAIN?`https://${env.RAILWAY_PUBLIC_DOMAIN}`:railway?'':`http://localhost:${port}`);
 let parsed;try{parsed=new URL(rawOrigin);}catch{throw Error('Set APP_ORIGIN or generate a Railway public domain');}
 if(!['http:','https:'].includes(parsed.protocol)||parsed.origin!==rawOrigin||(secure&&parsed.protocol!=='https:'))throw Error('APP_ORIGIN must be a canonical origin without a trailing slash; HTTPS required in production');
 let dbPath=env.DB_PATH||'./data/game.sqlite';
 if(railway){
  const mount=env.RAILWAY_VOLUME_MOUNT_PATH;
  if(!mount||!isAbsolute(mount)||!statSync(mount,{throwIfNoEntry:false})?.isDirectory())throw Error('Attach a persistent Railway volume before starting');
  dbPath=resolve(env.DB_PATH||join(mount,'game.sqlite'));
  const rel=relative(resolve(mount),dbPath);
  if(!rel||rel==='..'||rel.startsWith('../')||isAbsolute(rel))throw Error('DB_PATH must be inside the persistent Railway volume');
 }
 return {port,host,secure,origin:parsed.origin,dbPath};
}
