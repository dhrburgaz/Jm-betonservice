import test from "node:test";
import assert from "node:assert/strict";
import {handle} from "./worker.mjs";
const env={BREVO_API_KEY:"mock",TURNSTILE_SECRET:"mock",QUOTE_RATE:{limit:async()=>({success:true})},EMAIL_RATE:{limit:async()=>({success:true})}};
const origin="https://www.jmbetonservice.nl";
function req(fields={},file){
 const f=new FormData();
 for(const [k,v] of Object.entries({naam:"Test Klant",email:"test@example.com",telefoon:"0612345678",plaats:"Dordrecht",dienst:"Betonreparatie",omschrijving:"Testaanvraag", "cf-turnstile-response":"mock",...fields}))f.set(k,v);
 if(file)f.append("attachment",file,"test.jpg");
 return new Request("https://worker.example/offerte",{method:"POST",headers:{Origin:origin,"CF-Connecting-IP":"192.0.2.1"},body:f});
}
function mocks({rejectOwner=false,rejectConfirmation=false,captcha=true}={}){
 const mails=[];const mock=async(url,options)=>{
 if(url.includes("siteverify"))return Response.json({success:captcha,hostname:"www.jmbetonservice.nl",action:"jm-offerte"});
 const payload=JSON.parse(options.body);mails.push(payload);
 if((mails.length===1&&rejectOwner)||(mails.length===2&&rejectConfirmation))return Response.json({}, {status:500});
 return Response.json({messageId:"mock-"+mails.length},{status:201});
 };return {mails,mock};
}
test("owner and customer receive separate messages and reference",async()=>{
 const {mails,mock}=mocks();const r=await handle(req(),env,mock);const data=await r.json();
 assert.equal(r.status,200);assert.equal(data.confirmationAccepted,true);
 assert.equal(mails.length,2);assert.equal(mails[0].to[0].email,"info@jmbetonservice.nl");assert.equal(mails[1].to[0].email,"test@example.com");
 assert.equal(mails[0].replyTo.email,"test@example.com");assert.ok(mails[1].textContent.includes(data.ref));
});
test("photo attached only to owner email",async()=>{const {mails,mock}=mocks();const r=await handle(req({},new Blob([new Uint8Array([255,216,255,217])],{type:"image/jpeg"})),env,mock);assert.equal(r.status,200);assert.equal(mails[0].attachment[0].name,"projectfoto-1.jpg");assert.equal(mails[1].attachment,undefined);});
test("invalid photo blocked",async()=>{const {mails,mock}=mocks();const r=await handle(req({},new Blob(["not image"],{type:"image/jpeg"})),env,mock);assert.equal(r.status,400);assert.equal(mails.length,0);});
test("owner failure prevents customer confirmation",async()=>{const {mails,mock}=mocks({rejectOwner:true});const r=await handle(req(),env,mock);assert.equal(r.status,502);assert.equal(mails.length,1);});
test("confirmation failure does not mark accepted owner mail failed",async()=>{const {mails,mock}=mocks({rejectConfirmation:true});const r=await handle(req(),env,mock);const data=await r.json();assert.equal(data.accepted,true);assert.equal(data.confirmationAccepted,false);assert.equal(mails.length,2);});
test("captcha, email and rate limit failures block email",async()=>{const {mails,mock}=mocks({captcha:false});assert.equal((await handle(req(),env,mock)).status,403);assert.equal((await handle(req({email:"invalid"}),env,mock)).status,400);assert.equal((await handle(req(),{...env,QUOTE_RATE:{limit:async()=>({success:false})}},mock)).status,429);assert.equal(mails.length,0);});
test("missing secret fails closed",async()=>{const {mails,mock}=mocks();assert.equal((await handle(req(),{...env,BREVO_API_KEY:""},mock)).status,503);assert.equal(mails.length,0);});
