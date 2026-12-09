/* Services & Pricing form: live estimate, upsells, repeat pickups, submit to Google Apps Script. */
(function () {
  var P = window.BB_PRICING;
  var $ = function (s) { return document.querySelector(s); };
  var form = $("#intake");
  if (!form) return;

  // ---- Set this after deploying apps-script/Code.gs as a web app ----
  var ENDPOINT = "PASTE_YOUR_APPS_SCRIPT_WEB_APP_URL_HERE";
  var PHONE_TEXT = "408.834.2024";
  var FREQ = { once: "", weekly: "Weekly", biweekly: "Every other week", monthly: "Monthly" };

  var bags = P.minBags, iron = 0;
  var qs = new URLSearchParams(location.search);
  if (qs.get("bags")) bags = Math.max(P.minBags, Math.min(20, parseInt(qs.get("bags"), 10) || P.minBags));
  if (qs.get("iron")) iron = Math.max(0, Math.min(40, parseInt(qs.get("iron"), 10) || 0));

  var d = new Date(); d.setDate(d.getDate() + 1);
  $("#pickupDate").min = d.toISOString().slice(0, 10);

  function line(label, val, cls) { return '<div class="line ' + (cls || "") + '"><dt>' + label + "</dt><dd>" + val + "</dd></div>"; }
  function state() {
    return { bags: bags, iron: iron, finish: form.finish.value, frequency: form.frequency.value,
             notes: form.notes.value.trim(), hangNotes: form.hangNotes.value.trim(), ironNotes: form.ironNotes.value.trim() };
  }
  function addDetail(box, label, text) {
    if (!text) return;
    var p = document.createElement("p"), b = document.createElement("strong");
    b.textContent = label; p.appendChild(b); p.appendChild(document.createTextNode(text)); box.appendChild(p);
  }
  function prettyDate(v) {
    if (!v) return "";
    var a = v.split("-"); if (a.length !== 3) return v;
    return new Date(+a[0], +a[1] - 1, +a[2]).toLocaleDateString("en-US", { weekday: "short", month: "short", day: "numeric" });
  }
  function addNote(box, label, text) {
    var p = document.createElement("p"); p.className = "tagnote";
    var b = document.createElement("strong"); b.textContent = label + " ";
    p.appendChild(b); p.appendChild(document.createTextNode(text)); box.appendChild(p);
  }

  function render() {
    var s = state(), q = P.quote(s), repeating = s.frequency !== "once", hangs = s.finish !== "fold";
    $("#bags-out").textContent = bags; $("#iron-out").textContent = iron;

    var h = line(q.bags + " bag" + (q.bags > 1 ? "s" : "") + " &times; " + P.money(P.bag), P.money(q.bagsTotal));
    if (q.iron) h += line("Ironing: " + q.iron + " garment" + (q.iron > 1 ? "s" : "") + " &times; " + P.money(P.ironPerGarment), P.money(q.ironTotal));
    h += line("Pickup &amp; delivery", q.freeDelivery ? "<s>" + P.money(P.deliveryFee) + "</s> $0" : P.money(q.delivery), q.freeDelivery ? "free" : "");
    if (q.tax) h += line("Tax", P.money(q.tax));
    if (repeating) h += '<div class="line repeat"><dt>Repeats: ' + FREQ[s.frequency] + '</dt><dd><button type="button" class="link-btn" data-remove-repeat>Remove</button></dd></div>';
    h += line("Estimated total", P.money(q.total), "total");
    $("#receipt-lines").innerHTML = h;

    // ---- Customer details on the tag ----
    var td = $("#tag-details"); td.innerHTML = "";
    addDetail(td, "Name", form.name.value.trim());
    addDetail(td, "Phone", form.phone.value.trim());
    addDetail(td, "Email", form.email.value.trim());
    var when = [prettyDate(form.pickupDate.value), form.pickupDate.value ? form.window.value : ""].filter(Boolean).join(", ");
    addDetail(td, "Pickup", when);
    var addr = [form.street.value.trim(), [form.city.value.trim(), form.zip.value.trim()].filter(Boolean).join(" ")].filter(Boolean).join(", ");
    addDetail(td, "Address", addr);
    td.hidden = !td.children.length;

    var tn = $("#tag-notes"); tn.innerHTML = "";
    if (hangs) { addNote(tn, "Hung items:", s.hangNotes || "Please provide your own hangers."); if (s.hangNotes) addNote(tn, "", "Please provide your own hangers."); }
    if (q.iron && s.ironNotes) addNote(tn, "Ironing:", s.ironNotes);
    if (s.notes) addNote(tn, "Notes:", s.notes);
    if (repeating) addNote(tn, "", "Repeat pickups are charged automatically each time.");

    $("#total-btn").textContent = P.money(q.total);
    $("#hanger-note").hidden = !hangs;
    $("#hang-notes-wrap").hidden = !hangs;
    $("#iron-notes-wrap").hidden = !q.iron;

    // ---- Delivery row: strike the fee when free, otherwise ask for one more bag ----
    $("#deliv-price").innerHTML = q.freeDelivery ? "<s>" + P.money(P.deliveryFee) + "</s> $0" : P.money(P.deliveryFee);
    var ask = $("#deliv-ask"); ask.hidden = q.freeDelivery;
    if (!q.freeDelivery) {
      var next = P.quote({ bags: q.bags + 1, iron: q.iron });
      $("#deliv-ask-text").innerHTML = "Would you like to add another bag? Delivery becomes free and your total goes from <b>" + P.money(q.total) + "</b> to <b>" + P.money(next.total) + "</b>.";
    }

    // ---- Repeat pickups: one choice, two places ----
    $("#repeat-card").hidden = repeating;
    $("#repeat-note").hidden = !repeating;
    $("#repeat-row-controls").hidden = repeating;
    var rs = $("#repeat-row-status"); rs.hidden = !repeating;
    rs.innerHTML = repeating ? 'Added: <b>' + FREQ[s.frequency] + '</b> pickups. <button type="button" class="link-btn" data-remove-repeat>Remove</button>' : "";

    // ---- Upsells (only real math from the price list) ----
    var up = [];
    var wantsPress = /shirt|button|dress|slack|linen|press|iron|wrinkle/i.test(s.notes + " " + s.hangNotes) || hangs;
    if (wantsPress && q.iron === 0) {
      up.push({ icon: "iron", text: "Want your button-ups or dress pieces pressed? Ironing is <b>" + P.money(P.ironPerGarment) + " per garment</b>.", label: "Add 3 pressed garments (" + P.money(3 * P.ironPerGarment) + ")", act: function () { iron = 3; render(); } });
    }
    var box = $("#upsells"); box.innerHTML = "";
    up.forEach(function (u) {
      var el = document.createElement("div"); el.className = "upsell";
      el.innerHTML = '<img src="assets/img/icon-' + u.icon + '.svg" alt="" width="36" height="36"><div class="ubody"><p>' + u.text + '</p><div class="pills"><button type="button" class="btn btn--sm"></button></div></div>';
      var bt = el.querySelector("button"); bt.textContent = u.label; bt.addEventListener("click", u.act);
      box.appendChild(el);
    });
    return q;
  }

  document.querySelectorAll("[data-step]").forEach(function (b) {
    b.addEventListener("click", function () {
      var t = b.getAttribute("data-step"), dir = parseInt(b.getAttribute("data-dir"), 10);
      if (t === "bags") bags = Math.max(P.minBags, Math.min(20, bags + dir));
      if (t === "iron") iron = Math.max(0, Math.min(40, iron + dir));
      render();
    });
  });
  $("#deliv-add").addEventListener("click", function () { bags++; render(); });
  var rc1 = $("#repeat-choice-1"), rc2 = $("#repeat-choice");
  rc1.addEventListener("change", function () { rc2.value = rc1.value; });
  rc2.addEventListener("change", function () { rc1.value = rc2.value; });
  $("#repeat-add-1").addEventListener("click", function () { form.frequency.value = rc1.value; render(); });
  $("#repeat-add").addEventListener("click", function () { form.frequency.value = rc2.value; render(); });
  function removeRepeat(e) {
    if (e.target.hasAttribute("data-remove-repeat")) { form.frequency.value = "once"; form.autopay.checked = false; render(); }
  }
  $("#receipt-lines").addEventListener("click", removeRepeat);
  $("#repeat-row-status").addEventListener("click", removeRepeat);
  form.addEventListener("input", render);
  form.addEventListener("change", render);

  function showStatus(kind, html) {
    var el = $("#status"); el.className = "status " + kind; el.hidden = false; el.innerHTML = html;
    el.scrollIntoView({ behavior: "smooth", block: "center" });
  }

  function validate() {
    var ok = true;
    form.querySelectorAll("[data-req]").forEach(function (f) {
      var bad = !f.value.trim() || (f.type === "email" && !/^\S+@\S+\.\S+$/.test(f.value)) || (f.type === "tel" && f.value.replace(/\D/g, "").length < 10);
      var err = f.parentNode.querySelector(".err");
      if (bad) { ok = false; if (!err) { err = document.createElement("span"); err.className = "err"; err.setAttribute("role", "alert"); f.parentNode.appendChild(err); } err.textContent = "Please check this one."; f.setAttribute("aria-invalid", "true"); }
      else { if (err) err.remove(); f.removeAttribute("aria-invalid"); }
    });
    if (form.frequency.value !== "once" && !form.autopay.checked) ok = false;
    return ok;
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (form.website.value) return;
    var s0 = state();
    if (!validate()) { showStatus("error", "A few details need a second look. They are marked above" + (s0.frequency !== "once" && !form.autopay.checked ? ", including the automatic charge checkbox for repeat pickups" : "") + "."); return; }
    var q = render(), s = state();
    var notes = [];
    if (s.finish !== "fold" && s.hangNotes) notes.push("HANG: " + s.hangNotes);
    if (q.iron && s.ironNotes) notes.push("IRON: " + s.ironNotes);
    if (s.notes) notes.push("NOTES: " + s.notes);
    var payload = {
      name: form.name.value.trim(), phone: form.phone.value.trim(), email: form.email.value.trim(),
      street: form.street.value.trim(), city: form.city.value.trim(), zip: form.zip.value.trim(),
      pickupDate: form.pickupDate.value, window: form.window.value, frequency: s.frequency, autopayOk: form.autopay.checked,
      bags: q.bags, finish: s.finish, iron: q.iron, notes: notes.join(" | "), quotedTotal: q.total, ts: new Date().toISOString()
    };
    var btn = $("#submit"); btn.disabled = true; var label = btn.innerHTML; btn.textContent = "Sending...";
    if (ENDPOINT.indexOf("PASTE_") === 0) {
      btn.disabled = false; btn.innerHTML = label;
      showStatus("error", "This form is not connected yet. Add the Apps Script web app URL in <code>assets/js/schedule.js</code>. To book now, text or call <a href=\"tel:+14088342024\">" + PHONE_TEXT + "</a>.");
      return;
    }
    fetch(ENDPOINT, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(payload) })
      .then(function (r) { return r.json(); })
      .then(function (res) {
        if (!res.ok) throw new Error(res.error || "Something went wrong");
        form.hidden = true; $("#side").hidden = true; $("#done").hidden = false;
        $("#done-num").textContent = "#" + res.serviceNumber; $("#done-total").textContent = P.money(res.total); $("#done-email").textContent = payload.email;
        $("#done").scrollIntoView({ behavior: "smooth" });
      })
      .catch(function () {
        btn.disabled = false; btn.innerHTML = label;
        showStatus("error", "We could not send that just now. Nothing was charged. Please try again, or text or call <a href=\"tel:+14088342024\">" + PHONE_TEXT + "</a>.");
      });
  });

  render();
})();
