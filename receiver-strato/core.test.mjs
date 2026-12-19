import { createReceiver, makeStratoSender } from './core.mjs';

import assert from 'node:assert/strict';
const url='https://receiver.example/api/offerte';
let count=0; const verified={success:true,hostname:'www.jmbetonservice.nl',action:'offerte'};
const recv=createReceiver({verify:async()=>verified,allow:async()=>true,deliverOnce:async (id,m)=>{++count;assert.equal(m.to,'info@jmbetonservice.nl');assert.equal(m.replyTo,'test@example.com');assert.equal(m.attachments[0].filename,'projectfoto-1.jpeg');return true}});
function req(name='foto.jpg',o='https://www.jmbetonservice.nl'){const form=new FormData;for(const [k,v] of Object.entries({naam:'Synthetische test',plaats:'Dordrecht',omschrijving:'Test',dienst:'Betonreparatie',doelgroep:'Particulier',email:'test@example.com','cf-turnstile-response':'fake-token','submission_id':'11111111-2222-4333-8444-555555555555'}))form.append(k,v);form.append('attachment',new Blob([Uint8Array.of(255,216,255,1)],{type:'image/jpeg'}),name);return new Request(url,{method:'POST',headers:{Origin:o},body:form});}
assert.equal((await createReceiver()(req())).status,503);assert.equal((await recv(req('x.jpg','https://other.invalid'))).status,403);assert.equal((await recv(req('x.exe'))).status,415);assert.equal((await recv(req())).status,202);assert.equal(count,1);
assert.equal((await recv(new Request(url,{method:'POST',headers:{Origin:'https://www.jmbetonservice.nl','Content-Length':'4600000'},body:'x'}))).status,413);
const strato=makeStratoSender(opts=>{assert.equal(opts.port,465);assert.equal(opts.secure,true);return{sendMail:async m=>{assert.deepEqual(m.envelope.to,['info@jmbetonservice.nl']);return{accepted:['info@jmbetonservice.nl']}}}},'mock-only');assert.equal(await strato({to:'someoneelse@example.com'}),true);
console.log('PASS disabled config, origin, file validation, cap, fixed recipient, sample photo, mock SMTP.');
