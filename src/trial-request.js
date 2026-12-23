const BASE = "/api/erp360/trial";
const encoder = new TextEncoder();
const MAX_BODY = 12000;
const DAY = 86400000;
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
const TOKEN = /^[0-9a-f]{64}$/;
const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const configKeys = ["TRIAL_PUBLIC_ORIGIN", "TRIAL_TURNSTILE_SITE_KEY", "TRIAL_TURNSTILE_SECRET_KEY", "RESEND_API_KEY", "TRIAL_FROM_EMAIL", "TRIAL_NOTIFY_EMAIL"];
function configured(env) {
  return Boolean(env.TRIAL_REQUESTS && configKeys.every(k => typeof env[k] === "string" && env[k].trim()));
}
function json(data, status = 200) {
  return new Response(JSON.stringify(data), {status, headers: {"content-type":"application/json; charset=utf-8", "cache-control":"no-store"}});
}
const clean = v => typeof v === "string" ? v.trim() : "";
function validText(v, limit) { return v.length > 0 && v.length <= limit && !/[\u0000-\u001f\u007f]/.test(v); }
function validate(body) {
  const d = Object.fromEntries(["name","company","email","phone","activity","country","city","start","language","notes"].map(k => [k,clean(body[k])]));
  d.email = d.email.toLowerCase();
  d.language = d.language === "ar" ? "ar" : "en";
  d.branches = Number(body.branches);
  d.users = Number(body.users);
  if (!["name","company","activity","country","city","start"].every(k => validText(d[k],120))) return null;
  if (!emailPattern.test(d.email) || !validText(d.email,254) || !/^\+?[0-9() .-]{7,30}$/.test(d.phone) || !/^[0-9]{7,15}$/.test(d.phone.replace(/\D/g,""))) return null;
  if (![d.branches,d.users].every(v => Number.isInteger(v) && v >= 1 && v <= 1000)) return null;
  if (d.notes.length > 1000 || (d.notes && !validText(d.notes.replace(/\r?\n/g," "),1000)) || body.consent !== true) return null;
  return d;
}
async function digest(value) {
  return [...new Uint8Array(await crypto.subtle.digest("SHA-256",encoder.encode(value)))].map(n => n.toString(16).padStart(2,"0")).join("");
}
function randomToken() { return [...crypto.getRandomValues(new Uint8Array(32))].map(n=>n.toString(16).padStart(2,"0")).join(""); }
async function readBody(request) {
  if (!request.headers.get("content-type")?.startsWith("application/json")) return null;
  if (Number(request.headers.get("content-length")) > MAX_BODY) return null;
  const reader = request.body?.getReader();
  if (!reader) return null;
  const decoder = new TextDecoder();
  let body = "", bytes = 0;
  try {
    for (;;) {
      const {done,value} = await reader.read();
      if (done) break;
      bytes += value.byteLength;
      if (bytes > MAX_BODY) { await reader.cancel(); return null; }
      body += decoder.decode(value, {stream:true});
    }
    body += decoder.decode();
    const v = JSON.parse(body);
    return v && typeof v === "object" && !Array.isArray(v) ? v : null;
  } catch { return null; }
}
async function checkTurnstile(body, request, env, fetcher) {
  if (!validText(clean(body.turnstile),2048)) return false;
  const p = new URLSearchParams({secret:env.TRIAL_TURNSTILE_SECRET_KEY,response:body.turnstile});
  const ip = request.headers.get("CF-Connecting-IP");
  if (ip) p.set("remoteip",ip);
  try {
    const r = await fetcher("https://challenges.cloudflare.com/turnstile/v0/siteverify",{method:"POST",body:p});
    const v = await r.json();
    return r.ok && v.success === true && v.hostname === new URL(env.TRIAL_PUBLIC_ORIGIN).hostname && v.action === "erp360_trial";
  } catch { return false; }
}
async function sendEmail(env, fetcher, payload, key) {
  const r = await fetcher("https://api.resend.com/emails",{method:"POST",headers:{
    Authorization:"Bearer "+env.RESEND_API_KEY,"Content-Type":"application/json","Idempotency-Key":key
  },body:JSON.stringify({from:env.TRIAL_FROM_EMAIL,...payload})});
  if (!r.ok) throw new Error("email_not_accepted");
  const result = await r.json();
  if (!result.id) throw new Error("email_not_accepted");
  return result.id;
}
function whatsappConfigured(env) {
  return /^v\d+\.\d+$/.test(env.TRIAL_WA_API_VERSION||"") && /^\d+$/.test(env.TRIAL_WA_PHONE_ID||"") &&
    /^\d{7,15}$/.test(env.TRIAL_WA_RECIPIENT||"") && Boolean(env.TRIAL_WA_TOKEN && env.TRIAL_WA_TEMPLATE && env.TRIAL_WA_LANGUAGE);
}
async function sendWhatsapp(env, fetcher, reference) {
  if (!whatsappConfigured(env)) return {status:"not_configured",id:null};
  const r = await fetcher("https://graph.facebook.com/"+env.TRIAL_WA_API_VERSION+"/"+env.TRIAL_WA_PHONE_ID+"/messages",{
    method:"POST",headers:{Authorization:"Bearer "+env.TRIAL_WA_TOKEN,"Content-Type":"application/json"},
    body:JSON.stringify({messaging_product:"whatsapp",to:env.TRIAL_WA_RECIPIENT,type:"template",
      template:{name:env.TRIAL_WA_TEMPLATE,language:{code:env.TRIAL_WA_LANGUAGE},
        components:[{type:"body",parameters:[{type:"text",text:reference}]}]}})
  });
  if (!r.ok) return {status:"failed",id:null};
  const v = await r.json();
  return v.messages?.[0]?.id ? {status:"accepted",id:v.messages[0].id} : {status:"failed",id:null};
}
function refText(id) { return "ERP360-"+id.toUpperCase(); }
async function submit(body, request, env, fetcher) {
  if (body.website || !await checkTurnstile(body,request,env,fetcher)) return json({error:"verification_failed"},400);
  const details = validate(body);
  if (!details) return json({error:"invalid_fields"},400);
  const db = env.TRIAL_REQUESTS;
  const key = await digest(details.email);
  const id = crypto.randomUUID(), token = randomToken(), now = Date.now();
  // One open request per normalized email. An expired unverified request may be
  // retried; verified requests are retained for the manual company-level review.
  const insert = await db.prepare("INSERT INTO erp360_trial_requests (id,email_key,details,created_at,verify_hash,verify_expires) VALUES (?,?,?,?,?,?) ON CONFLICT(email_key) DO UPDATE SET id=excluded.id,details=excluded.details,created_at=excluded.created_at,verify_hash=excluded.verify_hash,verify_expires=excluded.verify_expires,verify_message_id=NULL WHERE verified_at IS NULL AND verify_expires < excluded.created_at")
    .bind(id,key,JSON.stringify(details),now,await digest(token),now+DAY).run();
  if (!insert.meta.changes) return json({state:"check_email"},202);
  const page = details.language === "ar" ? "/ar/erp360" : "/erp360";
  const link = env.TRIAL_PUBLIC_ORIGIN+page+"#trial-verify="+id+"."+token;
  const ar = details.language === "ar";
  try {
    const messageId = await sendEmail(env,fetcher,{
      to:[details.email],subject: ar ? "أكد بريدك لطلب تجربة ERP360" : "Verify your ERP360 trial request",
      text:(ar ? "طلب تجربة أعمال مجانية لمدة 30 يوم. افتح الرابط ثم اضغط تأكيد البريد خلال 24 ساعة. لا يوجد أي دفع أو التزام بالشراء. لو لم تطلب التجربة تجاهل الرسالة." : "You requested a free 30-day ERP360 business trial. Open the link and select Verify email within 24 hours. No payment or purchase commitment. If you did not request this, ignore this email.")+"\n\n"+link
    },"erp360/verify/"+id);
    await db.prepare("UPDATE erp360_trial_requests SET verify_message_id=? WHERE id=?").bind(messageId,id).run();
  } catch {
    // Allow a fresh attempt if the provider did not return acceptance.
    // There is no claim of delivery or of a verified request.
    await db.prepare("UPDATE erp360_trial_requests SET verify_expires=0 WHERE id=? AND verify_message_id IS NULL").bind(id).run();
    return json({error:"email_unavailable"},503);
  }
  return json({state:"check_email"},202);
}
async function confirm(body, env, fetcher) {
  const id = clean(body.id), token = clean(body.token);
  if (!UUID.test(id) || !TOKEN.test(token)) return json({error:"invalid_link"},400);
  const db = env.TRIAL_REQUESTS, now = Date.now();
  const hash = await digest(token);
  let row = await db.prepare("SELECT * FROM erp360_trial_requests WHERE id=? AND verify_hash=?").bind(id,hash).first();
  if (!row || row.verify_expires < now) return json({error:"invalid_link"},400);
  if (!row.verified_at) {
    await db.prepare("UPDATE erp360_trial_requests SET verified_at=? WHERE id=? AND verify_hash=? AND verified_at IS NULL AND verify_expires>=?").bind(now,id,hash,now).run();
    row = await db.prepare("SELECT * FROM erp360_trial_requests WHERE id=? AND verify_hash=?").bind(id,hash).first();
  }
  if (!row?.verified_at) return json({error:"invalid_link"},400);
  const d = JSON.parse(row.details), reference = refText(id);
  if (!row.admin_message_id) {
    try {
      const messageId = await sendEmail(env,fetcher,{
        to:[env.TRIAL_NOTIFY_EMAIL],reply_to:d.email,subject:"ERP360 business trial request | "+reference,
        text:["Email verified; pending manual approval. No tenant has been created.","Reference: "+reference,
          "Name: "+d.name,"Company: "+d.company,"Email: "+d.email,"Telephone: "+d.phone,"Activity: "+d.activity,
          "Country: "+d.country,"City: "+d.city,"Branches: "+d.branches,"Users: "+d.users,"Target start: "+d.start,
          "Preferred language: "+d.language,"Notes: "+d.notes].join("\n")
      },"erp360/admin/"+id);
      await db.prepare("UPDATE erp360_trial_requests SET admin_message_id=? WHERE id=? AND admin_message_id IS NULL").bind(messageId,id).run();
    } catch { return json({error:"notification_unavailable"},503); }
  }
  // Claim the optional second channel before sending, so repeated clicks or
  // concurrent verification requests do not generate duplicate WhatsApp alerts.
  const claim = await db.prepare("UPDATE erp360_trial_requests SET whatsapp_status='sending' WHERE id=? AND whatsapp_status='not_sent'").bind(id).run();
  if (claim.meta.changes) {
    let result = {status:"failed",id:null};
    try { result = await sendWhatsapp(env,fetcher,reference); } catch {}
    await db.prepare("UPDATE erp360_trial_requests SET whatsapp_status=?,whatsapp_message_id=? WHERE id=? AND whatsapp_status='sending'").bind(result.status,result.id,id).run();
  }
  // A provider acceptance is not guaranteed mailbox or WhatsApp delivery.
  return json({state:"pending_review",reference});
}
export default {
  async fetch(request, env, fetcher=fetch) {
    const url = new URL(request.url);
    const ready = configured(env);
    if (url.pathname === BASE+"/config" && request.method === "GET") return json({enabled:ready,siteKey:ready?env.TRIAL_TURNSTILE_SITE_KEY:null});
    if (request.method !== "POST" || ![BASE+"/request",BASE+"/confirm"].includes(url.pathname)) return json({error:"method_not_allowed"},405);
    if (!ready) return json({error:"unavailable"},503);
    if (request.headers.get("origin") !== env.TRIAL_PUBLIC_ORIGIN || url.origin !== env.TRIAL_PUBLIC_ORIGIN) return json({error:"invalid_origin"},403);
    const body = await readBody(request);
    if (!body) return json({error:"invalid_fields"},400);
    try {
      return await (url.pathname.endsWith("/request") ? submit(body,request,env,fetcher) : confirm(body,env,fetcher));
    } catch { return json({error:"unavailable"},503); }
  }
};
