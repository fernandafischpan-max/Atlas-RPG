import {captureYear} from './workspace.js';
import {seedHistory,initializeWorld} from './history.js';
import { DatabaseSync } from 'node:sqlite';
import { mkdirSync, readdirSync, readFileSync } from 'node:fs';
import { dirname } from 'node:path';
export function openDb(path){
 if(path!==':memory:') mkdirSync(dirname(path),{recursive:true});
 const db=new DatabaseSync(path); db.exec('PRAGMA foreign_keys=ON; PRAGMA busy_timeout=5000; PRAGMA journal_mode=WAL; CREATE TABLE IF NOT EXISTS migrations(name TEXT PRIMARY KEY)');
 const dir=new URL('../migrations/',import.meta.url);
 for(const name of readdirSync(dir).filter(n=>n.endsWith('.sql')).sort()){
  db.exec('BEGIN IMMEDIATE'); try{if(!db.prepare('SELECT name FROM migrations WHERE name=?').get(name)){db.exec(readFileSync(new URL(name,dir),'utf8'));db.prepare('INSERT INTO migrations VALUES(?)').run(name);}db.exec('COMMIT');}catch(e){db.exec('ROLLBACK');throw e;}
 }transaction(db,()=>{seedHistory(db);db.exec('INSERT OR IGNORE INTO campaigns(war_id) SELECT id FROM wars');for(const w of db.prepare("SELECT id,epoch FROM worlds WHERE NOT EXISTS (SELECT 1 FROM world_countries c WHERE c.world_id=worlds.id)").all())initializeWorld(db,w.id,w.epoch);for(const w of db.prepare("SELECT id,current_year FROM worlds").all())captureYear(db,w.id,w.current_year);});return db;
}
export function transaction(db, fn){db.exec('BEGIN IMMEDIATE');try{const result=fn();db.exec('COMMIT');return result;}catch(e){db.exec('ROLLBACK');throw e;}}
