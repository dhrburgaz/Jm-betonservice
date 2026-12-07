// Cloudflare Worker: staged, not enabled on the public form.
const MAIL = "info@jmbetonservice.nl";
const ORIGINS = new Set(["https://jmbetonservice.nl","https://www.jmbetonservice.nl"]);
const MAX = 4 * 1024 * 1024;
const FIELDS = {naam:160,email:254,telefoon:40,plaats:160,dienst:160,omschrijving:4000,doelgroep:100,bedrijfsnaam:200,type_ruimte:200,ondergrond:200,gebruik_vloer:200,gewenste_periode:200,oppervlakte:100};
const emailOK = v => /^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/.test(v);
const sender = {email:MAIL,name:"JM Betonservice"};
const enc = new TextEncoder();
const json = (body,status,origin) => new Response(JSON.stringify(body),{status,headers:{"Content-Type":"application/json; charset=utf-8","Cache-Control":"no-store","Vary":"Origin",...(ORIGINS.has(origin)?{"Access-Control-Allow-Origin":origin}:{})}});
function signature(b,type){
 if(type==="image/jpeg")return b[0]===255&&b[1]===216&&b[2]===255;
 if(type==="image/png")return [137,80,78,71,13,10,26,10].every((v,i)=>b[i]===v);
 if(type==="image/webp")return String.fromCharCode(...b.slice(0,4))==="RIFF"&&String.fromCharCode(...b.slice(8,12))==="WEBP";
 return false;
}
function base64(bytes){
 if(typeof bytes.toBase64==="function")return bytes.toBase64();
 const chunks=[];for(let i=0;i<bytes.length;i+=24576)chunks.push(btoa(String.fromCharCode(...bytes.subarray(i,i+24576))));
 return chunks.join("");
}
async function send(payload,env,fetcher){
 const res=await fetcher("https://api.brevo.com/v3/smtp/email",{method:"POST",headers:{"api-key":env.BREVO_API_KEY,"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify(payload)});
 if(!res.ok)throw Error("mail service rejected");
 const data=await res.json(); if(!data.messageId)throw Error("missing provider message ID");
}
export async function handle(req,env,fetcher=fetch){
 const origin=req.headers.get("Origin")||"";
 const reply=(body,status=200)=>json(body,status,origin);
 if(!ORIGINS.has(origin))return reply({error:"Niet toegestaan"},403);
 if(req.method==="OPTIONS")return new Response(null,{status:204,headers:{"Access-Control-Allow-Origin":origin,"Access-Control-Allow-Methods":"POST, OPTIONS","Access-Control-Allow-Headers":"Content-Type","Vary":"Origin"}});
 if(req.method!=="POST"||new URL(req.url).pathname!=="/offerte")return reply({error:"Niet toegestaan"},405);
 if(!env.BREVO_API_KEY||!env.TURNSTILE_SECRET||!env.QUOTE_RATE||!env.EMAIL_RATE)return reply({error:"Verzending tijdelijk niet beschikbaar"},503);
 const ip=req.headers.get("CF-Connecting-IP");if(!ip)return reply({error:"Verzending tijdelijk niet beschikbaar"},503);
 try{
  if(!(await env.QUOTE_RATE.limit({key:ip})).success)return reply({error:"Probeer later opnieuw"},429);
  const declared=Number(req.headers.get("Content-Length")||0);
  if(declared>MAX+65536)return reply({error:"Foto's samen maximaal 4 MB"},413);
  if(!req.headers.get("Content-Type")?.startsWith("multipart/form-data;"))return reply({error:"Ongeldig formulier"},415);
  // Cap the actual body before parsing, including chunked uploads.
  const reader=req.body.getReader(), chunks=[];let total=0;
  while(true){const {done,value}=await reader.read();if(done)break;total+=value.byteLength;if(total>MAX+65536){await reader.cancel();return reply({error:"Foto's samen maximaal 4 MB"},413);}chunks.push(value);}
  const form=await new Response(new Blob(chunks),{headers:{"Content-Type":req.headers.get("Content-Type")}}).formData();
  const values={};for(const [k,max] of Object.entries(FIELDS)){const raw=form.get(k);if(raw!==null&&typeof raw!=="string")return reply({error:"Ongeldige gegevens"},400);const v=(raw||"").trim();if(v.length>max||form.getAll(k).length>1)return reply({error:"Ongeldige gegevens"},400);values[k]=v;}
  if(form.get("bot-field")||!values.naam||!values.plaats||!values.dienst||!values.omschrijving||!emailOK(values.email)|| (values.telefoon&&!/^[+0-9\s().-]{6,30}$/.test(values.telefoon)))return reply({error:"Controleer uw gegevens; een geldig e-mailadres is verplicht"},400);
  const token=form.get("cf-turnstile-response");if(typeof token!=="string"||!token||token.length>2048)return reply({error:"Beveiligingscontrole vereist"},400);
  const check=await fetcher("https://challenges.cloudflare.com/turnstile/v0/siteverify",{method:"POST",body:new URLSearchParams({secret:env.TURNSTILE_SECRET,response:token,remoteip:ip})});
  const verified=await check.json();if(!check.ok||!verified.success||!["jmbetonservice.nl","www.jmbetonservice.nl"].includes(verified.hostname)||verified.action!=="jm-offerte")return reply({error:"Beveiligingscontrole mislukt"},403);
  const hash=await crypto.subtle.digest("SHA-256",enc.encode(values.email.toLowerCase()));
  const key=Array.from(new Uint8Array(hash),x=>x.toString(16).padStart(2,"0")).join("");
  if(!(await env.EMAIL_RATE.limit({key})).success)return reply({error:"Probeer later opnieuw"},429);
  const files=[];let size=0;
  for(const [field,file] of form.entries()){
   if(typeof file==="string")continue;
   if(!file.size&&file.name==="")continue;
   if(field!=="attachment"||files.length>=5||!file.size)return reply({error:"Maximaal 5 geldige foto's"},400);
   size+=file.size;if(size>MAX)return reply({error:"Foto's samen maximaal 4 MB"},413);
   const b=new Uint8Array(await file.arrayBuffer());if(!signature(b,file.type))return reply({error:"Gebruik JPG, PNG of WebP"},400);
   const ext={"image/jpeg":"jpg","image/png":"png","image/webp":"webp"}[file.type];
   files.push({name:"projectfoto-"+(files.length+1)+"."+ext,content:base64(b)});
  }
  const ref="JM-"+crypto.randomUUID().toUpperCase();
  const lines=Object.entries(values).filter(([,v])=>v).map(([k,v])=>k+": "+v).join("\n");
  await send({sender,to:[{email:MAIL}],replyTo:{email:values.email},subject:"Nieuwe offerteaanvraag "+ref,textContent:"Referentie: "+ref+"\nDatum: "+new Date().toISOString()+"\n\n"+lines,...(files.length?{attachment:files}:{})},env,fetcher);
  // Never resend an accepted owner mail just because the acknowledgment fails.
  let confirmation=true;
  try{await send({sender,to:[{email:values.email}],replyTo:{email:MAIL},subject:"Uw offerteaanvraag is ontvangen | JM Betonservice",textContent:"Geachte heer/mevrouw,\n\nHartelijk dank voor uw offerteaanvraag bij JM Betonservice. Wij hebben uw aanvraag ontvangen. Wij nemen zo spoedig mogelijk telefonisch of per e-mail contact met u op.\n\nUw referentie: "+ref+"\nHeeft u aanvullende vragen of foto's? Reageer gerust op deze e-mail.\n\nMet vriendelijke groet,\nJM Betonservice\ninfo@jmbetonservice.nl\nwww.jmbetonservice.nl"},env,fetcher);}catch{confirmation=false;}
  return reply({accepted:true,ref,confirmationAccepted:confirmation});
 }catch{return reply({error:"Verzending kon niet worden bevestigd. Neem telefonisch contact op als u twijfelt."},502);}
}
export default {fetch(request,env){return handle(request,env);}};
