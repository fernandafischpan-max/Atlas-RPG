import {openDb} from '../src/db.js';
import {existsSync,mkdirSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
const [source,destination]=process.argv.slice(2);if(!source||!destination||!existsSync(source)||existsSync(destination)||resolve(source)===resolve(destination))throw Error('Usage: node scripts/backup.mjs existing.sqlite new-backup.sqlite');mkdirSync(dirname(destination),{recursive:true});const db=openDb(source);try{db.prepare('VACUUM INTO ?').run(resolve(destination));console.log('Backup created; protect this file like the primary database.');}finally{db.close();}
