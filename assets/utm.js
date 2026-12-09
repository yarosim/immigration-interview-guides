/* First-party campaign capture. sessionStorage only. No cookies and no network calls. */
(function () {
  var KEYS = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term"];
  var STORAGE = "immguides_visit";

  function load() {
    try {
      var raw = sessionStorage.getItem(STORAGE);
      return raw ? JSON.parse(raw) : {};
    } catch (err) {
      return {};
    }
  }

  function save(data) {
    try {
      sessionStorage.setItem(STORAGE, JSON.stringify(data));
    } catch (err) {}
  }

  function clip(value, max) {
    value = String(value).replace(/[\r\n]/g, " ").trim();
    return value.length > max ? value.slice(0, max) : value;
  }

  var stored = load();
  var params = new URLSearchParams(window.location.search);
  var incoming = {};
  KEYS.forEach(function (key) {
    var value = params.get(key);
    if (value) incoming[key] = clip(value, 200);
  });
  if (Object.keys(incoming).length) stored.utm = incoming;
  if (!stored.referrer && document.referrer) stored.referrer = clip(document.referrer, 500);
  save(stored);

  var utm = stored.utm || {};
  var utmValue = Object.keys(utm).map(function (key) {
    return key + "=" + utm[key];
  }).join("&");
  var sourceValue = stored.referrer || utm.utm_source || "";

  document.querySelectorAll("form").forEach(function (form) {
    var utmInput = form.querySelector('input[name="utm"]');
    if (!utmInput) {
      utmInput = document.createElement("input");
      utmInput.type = "hidden";
      utmInput.name = "utm";
      form.appendChild(utmInput);
    }
    if (utmValue) utmInput.value = utmValue;
    if (!sourceValue) return;
    var sourceInput = form.querySelector('input[name="source"]');
    if (!sourceInput) {
      sourceInput = document.createElement("input");
      sourceInput.type = "hidden";
      sourceInput.name = "source";
      form.appendChild(sourceInput);
    }
    sourceInput.value = sourceValue;
  });

  var bar = document.getElementById("sticky-cta");
  if (!bar) return;

  function onScroll() {
    var doc = document.documentElement;
    var maxScroll = doc.scrollHeight - doc.clientHeight;
    var show = maxScroll > 0 && (window.scrollY / maxScroll) >= 0.4;
    bar.hidden = !show;
    document.body.classList.toggle("has-sticky", show);
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
})();
