/**
 * Bleu Bow Laundry Co. | intake form backend (Google Apps Script web app)
 *
 * NOTE: repeat pickups are recorded and the client consents to automatic charges, but this script sends one
 * payment link per order. Actual recurring charges need Square card-on-file or Subscriptions.
 *
 * Writes each order to the "Orders" tab of the bound Google Sheet, assigns a service
 * number starting at 1002, re-computes the price on the server, creates a Square payment
 * link, and emails the client a receipt with that link.
 *
 * Script properties (Project Settings > Script properties):
 *   SQUARE_ACCESS_TOKEN   required for dynamic payment links
 *   SQUARE_LOCATION_ID    required for dynamic payment links
 *   SQUARE_ENV            "production" (default) or "sandbox"
 *   FALLBACK_PAY_URL      optional static link used if Square fails
 *   OWNER_EMAIL           optional, gets a copy of every order
 */
var PRICING = { bag: 35, minBags: 2, deliveryFee: 10, freeDeliveryOver: 100, ironPerGarment: 3, taxRate: 0 };
var FIRST_NUMBER = 1002;
var SHEET = 'Orders';
var HEADERS = ['Service #','Timestamp','Status','Name','Phone','Email','Street','City','ZIP','Pickup date','Window','Frequency',
  'Bags','Finish','Ironing (garments)','Notes','Bags $','Ironing $','Delivery $','Tax $','Total $','Payment link','Autopay OK','Receipt sent'];

function quote_(bags, iron) {
  bags = Math.max(PRICING.minBags, Math.min(20, parseInt(bags, 10) || PRICING.minBags));
  iron = Math.max(0, Math.min(40, parseInt(iron, 10) || 0));
  var bagsTotal = bags * PRICING.bag, ironTotal = iron * PRICING.ironPerGarment;
  var subtotal = bagsTotal + ironTotal;
  var delivery = subtotal > PRICING.freeDeliveryOver ? 0 : PRICING.deliveryFee;
  var tax = Math.round((subtotal + delivery) * PRICING.taxRate * 100) / 100;
  return { bags: bags, iron: iron, bagsTotal: bagsTotal, ironTotal: ironTotal, delivery: delivery, tax: tax, total: subtotal + delivery + tax };
}

function doGet() { return json_({ ok: true, service: 'Bleu Bow intake' }); }

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(20000);
    var d = JSON.parse(e.postData.contents);
    if (!d.name || !/^\S+@\S+\.\S+$/.test(d.email || '') || !d.street || !d.pickupDate) return json_({ ok: false, error: 'Missing details' });
    var q = quote_(d.bags, d.iron);

    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sh = ss.getSheetByName(SHEET) || ss.insertSheet(SHEET);
    if (sh.getLastRow() === 0) { sh.appendRow(HEADERS); sh.setFrozenRows(1); sh.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold'); }
    var last = sh.getLastRow() > 1 ? Number(sh.getRange(sh.getLastRow(), 1).getValue()) : 0;
    var num = Math.max(FIRST_NUMBER, last + 1);

    var link = '';
    try { link = squareLink_(num, q.total, d.email); } catch (err) { console.error(err); }
    if (!link) link = PropertiesService.getScriptProperties().getProperty('FALLBACK_PAY_URL') || '';

    sh.appendRow([num, new Date(), 'Awaiting payment', d.name, d.phone, d.email, d.street, d.city, d.zip, d.pickupDate, d.window, d.frequency,
      q.bags, d.finish, q.iron, d.notes || '', q.bagsTotal, q.ironTotal, q.delivery, q.tax, q.total, link, d.autopayOk ? 'Yes' : '', '']);
    var row = sh.getLastRow();
    SpreadsheetApp.flush();

    try { sendReceipt_(num, d, q, link); sh.getRange(row, HEADERS.length).setValue('Yes'); }
    catch (err) { sh.getRange(row, HEADERS.length).setValue('FAILED: ' + err); }

    return json_({ ok: true, serviceNumber: num, total: q.total });
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  } finally { try { lock.releaseLock(); } catch (x) {} }
}

function squareLink_(num, total, email) {
  var p = PropertiesService.getScriptProperties();
  var token = p.getProperty('SQUARE_ACCESS_TOKEN'), loc = p.getProperty('SQUARE_LOCATION_ID');
  if (!token || !loc) return '';
  var base = p.getProperty('SQUARE_ENV') === 'sandbox' ? 'https://connect.squareupsandbox.com' : 'https://connect.squareup.com';
  var res = UrlFetchApp.fetch(base + '/v2/online-checkout/payment-links', {
    method: 'post', contentType: 'application/json', muteHttpExceptions: true,
    headers: { Authorization: 'Bearer ' + token, 'Square-Version': '2024-10-17' },
    payload: JSON.stringify({
      idempotency_key: 'bb-' + num,
      quick_pay: { name: 'Bleu Bow Laundry Co. Service #' + num, price_money: { amount: Math.round(total * 100), currency: 'USD' }, location_id: loc },
      pre_populated_data: { buyer_email: email }
    })
  });
  var body = JSON.parse(res.getContentText());
  if (res.getResponseCode() >= 300 || !body.payment_link) throw new Error(res.getContentText());
  return body.payment_link.url;
}

function money_(n) { return '$' + (n % 1 ? n.toFixed(2) : n); }
function esc_(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

function sendReceipt_(num, d, q, link) {
  var rows = '<tr><td>' + q.bags + ' bag' + (q.bags > 1 ? 's' : '') + ' &times; ' + money_(PRICING.bag) + '</td><td align="right">' + money_(q.bagsTotal) + '</td></tr>';
  if (q.iron) rows += '<tr><td>Ironing: ' + q.iron + ' garment' + (q.iron > 1 ? 's' : '') + ' &times; ' + money_(PRICING.ironPerGarment) + '</td><td align="right">' + money_(q.ironTotal) + '</td></tr>';
  rows += '<tr><td>Pickup and delivery</td><td align="right">' + (q.delivery ? money_(q.delivery) : 'Free') + '</td></tr>';
  if (q.tax) rows += '<tr><td>Tax</td><td align="right">' + money_(q.tax) + '</td></tr>';
  var pay = link ? '<p style="text-align:center;margin:26px 0"><a href="' + link + '" style="background:#313988;color:#fff;text-decoration:none;font-weight:bold;letter-spacing:1px;text-transform:uppercase;padding:14px 28px;border-radius:6px;display:inline-block">Pay ' + money_(q.total) + '</a></p>'
                  : '<p>Emily will text you shortly with payment details.</p>';
  var labels = { weekly: 'every week', biweekly: 'every other week', monthly: 'every month' };
  var repeat = labels[d.frequency] && d.autopayOk ? '<p><b>Repeat pickups:</b> ' + labels[d.frequency] + '. You agreed to be charged automatically for each repeat pickup. Text or call to change or stop.</p>' : '';
  var hangers = (d.finish === 'hang' || d.finish === 'both') ? '<p><b>Hung items:</b> please provide your own hangers and include them with your bags.</p>' : '';
  var html = '<div style="font-family:Georgia,serif;color:#313988;max-width:520px;margin:auto;border:4px solid #313988;padding:6px"><div style="border:1px solid #313988;padding:24px">' +
    '<h2 style="margin:0 0 4px">Bleu Bow Laundry Co.</h2><p style="margin:0 0 18px">Receipt for service <b>#' + num + '</b></p>' +
    '<p>Hi ' + esc_(d.name.split(' ')[0]) + ', thank you! Your pickup is scheduled for <b>' + esc_(d.pickupDate) + '</b> (' + esc_(d.window) + ') at ' + esc_(d.street) + ', ' + esc_(d.city) + '. We will text to confirm your window.</p>' +
    '<table width="100%" cellpadding="7" style="border-collapse:collapse;border-top:2px solid #313988;border-bottom:2px solid #313988">' + rows +
    '<tr><td style="border-top:1px solid #313988"><b>Total</b></td><td align="right" style="border-top:1px solid #313988"><b>' + money_(q.total) + '</b></td></tr></table>' + pay +
    repeat + hangers + '<p>Your laundry comes back within 48 hours, tied in a blue bow.</p><p>Questions? Text or call 408.834.2024.</p></div></div>';
  var opts = { to: d.email, subject: 'Your Bleu Bow receipt, service #' + num, htmlBody: html, name: 'Bleu Bow Laundry Co.' };
  var owner = PropertiesService.getScriptProperties().getProperty('OWNER_EMAIL');
  if (owner) opts.bcc = owner;
  MailApp.sendEmail(opts);
}

function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
