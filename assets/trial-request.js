(() => {
  const form = document.getElementById("erp360-trial-form");
  if (!form) return;
  const submit = document.getElementById("trial-submit");
  const status = document.getElementById("trial-message");
  const confirmPanel = document.getElementById("trial-confirm");
  const verifyButton = document.getElementById("trial-confirm-button");
  const whatsapp = document.getElementById("trial-whatsapp");
  const base = "/api/erp360/trial";
  let widget, challengeToken = "";
  const ar = () => document.documentElement.lang === "ar";
  const say = (en, arabic) => { status.textContent = ar() ? arabic : en; };
  const showError = code => {
    if (code === "invalid_link") return say("This verification link is invalid or expired. Request a new link or contact Zakaa.","رابط التأكيد غير صالح أو انتهت مدته. اطلب رابطًا جديدًا أو تواصل مع ذكاء.");
    if (code === "invalid_fields") return say("Please review the information in the form.","راجع البيانات اللي في الفورم من فضلك.");
    if (code === "email_unavailable") return say("We could not send the verification email. Please try again.","تعذر إرسال إيميل التأكيد. جرّب مرة تانية.");
    if (code === "notification_unavailable") return say("Your email is verified, but we could not notify the team yet. Press Verify again to retry.","بريدك اتأكد، لكن الإشعار للفريق لسه ما اتبعتش. اضغط تأكيد مرة تانية.");
    return say("The request service is unavailable right now. Try again later or contact Zakaa.","خدمة الطلب مش متاحة حاليًا. جرّب لاحقًا أو تواصل مع ذكاء.");
  };
  async function post(path, data) {
    const response = await fetch(base + path,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});
    const v = await response.json();
    if (!response.ok) throw new Error(v.error || "unavailable");
    return v;
  }
  const verification = /^#trial-verify=([0-9a-f-]{36})\.([0-9a-f]{64})$/i.exec(location.hash);
  if (verification) {
    form.hidden = true; confirmPanel.hidden = false;
    document.getElementById("trial-request").scrollIntoView();
    // Keep the token in memory, not the URL, after loading. A GET by a
    // mail scanner cannot verify an email or send a notification.
    history.replaceState(null,"",location.pathname+location.search+"#trial-request");
    verifyButton.addEventListener("click",async () => {
      verifyButton.disabled = true;
      try {
        const v = await post("/confirm",{id:verification[1],token:verification[2]});
        confirmPanel.hidden = true;
        say("Email verified. Your request is pending review. Reference: "+v.reference,"تم تأكيد البريد. طلبك في انتظار المراجعة. رقم الطلب: "+v.reference);
        whatsapp.href = "https://wa.me/201026655008?text="+encodeURIComponent("ERP360 trial request: "+v.reference);
        whatsapp.hidden = false;
      } catch (error) { showError(error.message); verifyButton.disabled = false; }
    });
    return;
  }
  form.addEventListener("submit",async e => {
    e.preventDefault();
    if (!challengeToken || submit.disabled) return;
    submit.disabled = true;
    const data = Object.fromEntries(new FormData(form));
    data.consent = form.elements.consent.checked;
    data.language = ar() ? "ar" : "en";
    data.turnstile = challengeToken;
    try {
      await post("/request",data);
      form.hidden = true;
      say("Check your inbox and spam folder for a verification link. If you already requested a trial, contact Zakaa to follow up.","راجع البريد الوارد والرسائل غير المرغوب فيها للتأكيد. لو سبق وقدمت طلب، تواصل مع ذكاء لمتابعته.");
    } catch (error) {
      showError(error.message); challengeToken = ""; window.turnstile?.reset(widget);
    }
  });
  // Load the bot check only where this form is used, with its public site key.
  fetch(base+"/config",{cache:"no-store"})
    .then(r => r.json()).then(config => {
      if (!config.enabled || !config.siteKey) { showError("unavailable"); return; }
      const script = document.createElement("script");
      script.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
      script.async = true;
      script.onerror = () => showError("unavailable");
      script.onload = () => {
        widget = window.turnstile.render("#trial-challenge",{sitekey:config.siteKey,action:"erp360_trial",
          language:ar()?"ar":"en",callback:token=>{challengeToken=token;submit.disabled=false;},
          "expired-callback":()=>{challengeToken="";submit.disabled=true;},
          "error-callback":()=>{challengeToken="";submit.disabled=true;showError("verification_failed");}});
      };
      document.head.appendChild(script);
    }).catch(()=>showError("unavailable"));
})();
