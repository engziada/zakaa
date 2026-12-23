import test from "node:test";
import assert from "node:assert/strict";
import {readFile} from "node:fs/promises";
import trial from "../src/trial-request.js";
let DatabaseSync;
try { ({DatabaseSync} = await import("node:sqlite")); } catch {}
const origin = "https://trial.example.test", base = "/api/erp360/trial";
const fixtures = {
  name:"QA Tester",company:"QA Example Company",email:"owner@example.test",phone:"+201000000000",
  activity:"Retail",country:"Egypt",city:"Cairo",start:"Within a month",branches:1,users:3,
  language:"en",notes:"Synthetic test only",consent:true,turnstile:"mock-token"
};
function req(path,data,requestOrigin=origin) { return new Request(origin+base+path,{method:"POST",headers:{origin:requestOrigin,"content-type":"application/json"},body:JSON.stringify(data)}); }
function newEnv() {
  const db = new DatabaseSync(":memory:");
  const adapter = {prepare(sql) {const st=db.prepare(sql);return {bind(...values){return {async run(){return {meta:{changes:Number(st.run(...values).changes)}}},async first(){return st.get(...values) || null}}}}}};
  return {db,env:{TRIAL_REQUESTS:adapter,TRIAL_PUBLIC_ORIGIN:origin,TRIAL_TURNSTILE_SITE_KEY:"mock-site",TRIAL_TURNSTILE_SECRET_KEY:"mock-secret",RESEND_API_KEY:"mock-secret",TRIAL_FROM_EMAIL:"trial@example.test",TRIAL_NOTIFY_EMAIL:"admin@example.test",TRIAL_WA_API_VERSION:"v27.0",TRIAL_WA_PHONE_ID:"123",TRIAL_WA_RECIPIENT:"201000000000",TRIAL_WA_TOKEN:"mock-token",TRIAL_WA_TEMPLATE:"trial_received",TRIAL_WA_LANGUAGE:"en"}};
}
function fakeProviders({failAdminOnce=false}={}) {
  const calls=[];
  let fail=failAdminOnce;
  return {calls,fetcher:async(url,init)=>{
    if (url.includes("siteverify")) return Response.json({success:true,hostname:"trial.example.test",action:"erp360_trial"});
    const data=JSON.parse(init.body);
    calls.push({url,data,key:init.headers["Idempotency-Key"]});
    if (url.includes("resend")) {
      if (fail && data.to[0]==="admin@example.test"){fail=false;return new Response("",{status:502});}
      return Response.json({id:"mail-"+calls.length});
    }
    if (url.includes("graph.facebook.com")) return Response.json({messages:[{id:"wa-1"}]});
    throw new Error("unexpected provider");
  }};
}
async function setup(options) {
  const {db,env}=newEnv();db.exec(await readFile(new URL("../migrations/0001_erp360_trial_requests.sql",import.meta.url),"utf8"));
  const {calls,fetcher}=fakeProviders(options);return {db,env,calls,fetcher};
}
function tokenFrom(calls) {
  const match=calls[0].data.text.match(/#trial-verify=([0-9a-f-]{36})\.([0-9a-f]{64})/);
  assert.ok(match);return {id:match[1],token:match[2]};
}
test("unconfigured service fails closed, without exposing secrets",async()=>{
  const config=await trial.fetch(new Request(origin+base+"/config"),{});
  assert.deepEqual(await config.json(),{enabled:false,siteKey:null});
  assert.equal((await trial.fetch(req("/request",fixtures),{})).status,503);
});
test("bilingual generated product pages contain the trial form, not old WhatsApp CTA",async()=>{
  for(const path of ["erp360.html","ar/erp360.html"]){
    const html=await readFile(new URL("../"+path,import.meta.url),"utf8");
    assert.match(html,/id="erp360-trial-form"/); assert.match(html,/href="#trial-request"/);
    assert.match(html,/30-Day Business Trial/); assert.match(html,/تجربة أعمال لمدة 30 يوم/);
    assert.doesNotMatch(html,/I%20would%20like%20to%20start%20the%20free%20ERP360%20plan/);
    assert.doesNotMatch(html,/name="password"/); assert.match(html,/assets\/trial-request.js/);
  }
});
test("verified request workflow sends owner verification, then admin email and optional WhatsApp", {skip:!DatabaseSync}, async()=>{
  const {db,env,calls,fetcher}=await setup();
  const send=(p,b)=>trial.fetch(req(p,b),env,fetcher);
  assert.equal((await send("/request",fixtures)).status,202);
  assert.equal(calls.length,1);assert.equal(calls[0].data.to[0],fixtures.email);
  const verification=tokenFrom(calls);
  const row=db.prepare("SELECT * FROM erp360_trial_requests").get();
  assert.equal(row.verified_at,null);assert.notEqual(row.verify_hash,verification.token);
  assert.equal((await send("/request",fixtures)).status,202);
  assert.equal(calls.length,1);assert.equal(db.prepare("SELECT count(*) AS count FROM erp360_trial_requests").get().count,1);
  assert.equal((await trial.fetch(new Request(origin+base+"/confirm?token="+verification.token),env,fetcher)).status,405);
  assert.equal((await send("/confirm",{...verification,token:"0".repeat(64)})).status,400);
  const confirmation=await send("/confirm",verification);
  assert.equal(confirmation.status,200);const value=await confirmation.json();assert.equal(value.state,"pending_review");
  assert.equal(calls.length,3);assert.equal(calls[1].data.to[0],env.TRIAL_NOTIFY_EMAIL);
  assert.match(calls[1].data.text,/pending manual approval/);
  assert.match(calls[1].data.subject,new RegExp(value.reference));
  assert.equal(calls[2].data.template.components[0].parameters[0].text,value.reference);
  assert.equal(db.prepare("SELECT whatsapp_status FROM erp360_trial_requests").get().whatsapp_status,"accepted");
  assert.equal((await send("/confirm",verification)).status,200);
  assert.equal(calls.length,3);
});
test("invalid inputs, origin mismatch and bot check are rejected before email", {skip:!DatabaseSync}, async()=>{
  const {env,calls,fetcher}=await setup();
  assert.equal((await trial.fetch(req("/request",fixtures,"https://wrong.example.test"),env,fetcher)).status,403);
  assert.equal((await trial.fetch(req("/request",{...fixtures,email:"bad"}),env,fetcher)).status,400);
  assert.equal((await trial.fetch(req("/request",{...fixtures,consent:false}),env,fetcher)).status,400);
  assert.equal((await trial.fetch(req("/request",{...fixtures,website:"bot"}),env,fetcher)).status,400);
  assert.equal((await trial.fetch(req("/request",{...fixtures,turnstile:""}),env,fetcher)).status,400);
  assert.equal(calls.length,0);
});
test("admin provider failure is not a success; retry keeps same request reference", {skip:!DatabaseSync}, async()=>{
  const {db,env,calls,fetcher}=await setup({failAdminOnce:true});
  const send=(p,b)=>trial.fetch(req(p,b),env,fetcher);
  await send("/request",fixtures);
  const v=tokenFrom(calls);
  const failed=await send("/confirm",v);assert.equal(failed.status,503);
  assert.equal(db.prepare("SELECT admin_message_id FROM erp360_trial_requests").get().admin_message_id,null);
  assert.equal((await send("/confirm",v)).status,200);
  assert.equal(calls[1].key,calls[2].key);
});
test("expired verification cannot notify admin", {skip:!DatabaseSync}, async()=>{
  const {db,env,calls,fetcher}=await setup();await trial.fetch(req("/request",fixtures),env,fetcher);
  const v=tokenFrom(calls);db.exec("UPDATE erp360_trial_requests SET verify_expires=0");
  assert.equal((await trial.fetch(req("/confirm",v),env,fetcher)).status,400);assert.equal(calls.length,1);
});

test("browser form controller submits validated fields and keeps verification separate",async()=>{
  const {runInNewContext}=await import("node:vm");
  const source=await readFile(new URL("../assets/trial-request.js",import.meta.url),"utf8");
  const run=(hash="",language="en")=>{
    const listeners={},requests=[];let options;
    const elements=Object.fromEntries(["erp360-trial-form","trial-submit","trial-message","trial-confirm","trial-confirm-button","trial-whatsapp","trial-request"].map(id=>[id,{hidden:false,disabled:id==="trial-submit",addEventListener(event,callback){listeners[id+"-"+event]=callback},scrollIntoView(){}}]));
    elements["erp360-trial-form"].elements={consent:{checked:true}};
    const document={documentElement:{lang:language},getElementById:id=>elements[id],createElement:()=>({}),head:{appendChild(script){script.onload()}}};
    const fetch=async(url,init)=>{
      requests.push({url,body:init?.body?JSON.parse(init.body):null});
      if(url.endsWith("/config"))return Response.json({enabled:true,siteKey:"public-test"});
      if(url.endsWith("/confirm"))return Response.json({state:"pending_review",reference:"ERP360-TEST"});
      return Response.json({state:"check_email"},{status:202});
    };
    const context={document,window:{turnstile:{render(id,o){options=o;return 1},reset(){}}},location:{hash,pathname:"/erp360",search:""},history:{replaceState(){}},fetch,FormData:class{constructor(){return Object.entries(fixtures)}},encodeURIComponent};
    runInNewContext(source,context);
    return {elements,listeners,requests,challenge:()=>options.callback("test-token")};
  };
  const formRun=run();
  await new Promise(r=>setImmediate(r));formRun.challenge();
  await formRun.listeners["erp360-trial-form-submit"]({preventDefault(){}});
  assert.equal(formRun.requests.at(-1).body.email, fixtures.email);
  assert.equal(formRun.requests.at(-1).body.consent,true);
  assert.equal(formRun.requests.at(-1).body.turnstile,"test-token");
  assert.equal(formRun.elements["erp360-trial-form"].hidden,true);
  assert.match(formRun.elements["trial-message"].textContent,/Check your inbox/);
  const confirmRun=run("#trial-verify=aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa."+"b".repeat(64),"ar");
  assert.equal(confirmRun.requests.length,0,"opening the email link alone must not notify the team");
  await confirmRun.listeners["trial-confirm-button-click"]();
  assert.equal(confirmRun.requests.at(-1).url,"/api/erp360/trial/confirm");
  assert.match(confirmRun.elements["trial-message"].textContent,/ERP360-TEST/);
});
