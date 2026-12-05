import {test} from 'node:test';
import assert from 'node:assert/strict';
import {mkdtempSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {createServer} from 'node:http';
import {deploymentConfig} from '../src/deployment.js';
import {createApp} from '../src/app.js';
import {openDb} from '../src/db.js';
test('local deployment defaults remain compatible',()=>assert.deepEqual(deploymentConfig({}),{port:3000,host:'127.0.0.1',secure:false,origin:'http://localhost:3000',dbPath:'./data/game.sqlite'}));
test('Railway requires persistent volume, secure origin and refuses misplaced DB',()=>{
 const dir=mkdtempSync(join(tmpdir(),'atlas-volume-'));
 try{const env={RAILWAY_PROJECT_ID:'test',RAILWAY_PUBLIC_DOMAIN:'atlas.example.com',PORT:'8080'};
 assert.throws(()=>deploymentConfig(env),/volume/);
 const ready={...env,RAILWAY_VOLUME_MOUNT_PATH:dir};
 assert.deepEqual(deploymentConfig(ready),{port:8080,host:'0.0.0.0',secure:true,origin:'https://atlas.example.com',dbPath:join(dir,'game.sqlite')});
 assert.throws(()=>deploymentConfig({...ready,APP_ORIGIN:'http://atlas.example.com'}),/HTTPS/);
 assert.throws(()=>deploymentConfig({...ready,DB_PATH:join(dir,'..','game.sqlite')}),/inside/);
 }finally{rmSync(dir,{recursive:true,force:true});}
});
test('health endpoint, secure cookie and cross-origin rejection in hosted mode',async()=>{
 const db=openDb(':memory:');const origin='https://atlas.example.com';const server=createServer(createApp(db,{origin,cookieSecure:true}));await new Promise(r=>server.listen(0,'127.0.0.1',r));
 try{const base=`http://127.0.0.1:${server.address().port}`;
 const health=await fetch(base+'/healthz');assert.equal(health.status,200);assert.deepEqual(await health.json(),{ok:true});assert.ok(health.headers.get('strict-transport-security'));
 const post=o=>fetch(base+'/api/register',{method:'POST',headers:{origin:o,'content-type':'application/json'},body:JSON.stringify({email:'hosted@example.com',password:'test-password-only-123'})});
 assert.equal((await post('https://evil.example.com')).status,403);const r=await post(origin);assert.equal(r.status,200);assert.match(r.headers.get('set-cookie'),/; Secure/);
 }finally{await new Promise(r=>server.close(r));db.close();}
});
