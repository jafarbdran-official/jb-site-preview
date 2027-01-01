// language + theme for the static preview
(function () {
  var root = document.documentElement;
  var LKEY = "jb_preview_lang", TKEY = "jb_preview_theme";

  function applyLang(l) {
    root.setAttribute("data-lang", l);
    root.setAttribute("lang", l);
    root.setAttribute("dir", l === "ar" ? "rtl" : "ltr");
    var b = document.getElementById("langBtn");
    if (b) b.textContent = l === "ar" ? "EN" : "ع";
    try { localStorage.setItem(LKEY, l); } catch (e) {}
  }
  function applyTheme(t) {
    root.setAttribute("data-theme", t);
    try { localStorage.setItem(TKEY, t); } catch (e) {}
  }

  var lang = "ar", theme = "dark";
  try {
    lang = localStorage.getItem(LKEY) || "ar";
    theme = localStorage.getItem(TKEY) || "dark";
  } catch (e) {}
  applyLang(lang);
  applyTheme(theme);

  document.addEventListener("click", function (e) {
    var t = e.target.closest ? e.target.closest("button,a") : null;
    if (!t) return;
    if (t.id === "langBtn") {
      applyLang(root.getAttribute("data-lang") === "ar" ? "en" : "ar");
      e.preventDefault();
      return;
    }
    if (t.id === "themeBtn") {
      applyTheme(root.getAttribute("data-theme") === "dark" ? "light" : "dark");
      e.preventDefault();
      return;
    }
    if (t.getAttribute && t.getAttribute("data-soon")) {
      e.preventDefault();
      var ar = root.getAttribute("data-lang") === "ar";
      var msg = ar ? "معاينة: هذه الصفحة غير مبنية بعد" : "Preview: this page is not built yet";
      var n = document.createElement("div");
      n.textContent = msg;
      n.style.cssText = "position:fixed;inset-inline:0;bottom:24px;margin:auto;width:max-content;max-width:90%;" +
        "background:var(--acc);color:var(--inv);padding:10px 18px;font-size:14px;z-index:99";
      document.body.appendChild(n);
      setTimeout(function () { n.remove(); }, 2200);
    }
  });

  window.previewSubmit = function (ev) {
    ev.preventDefault();
    var ar = root.getAttribute("data-lang") === "ar";
    var box = document.getElementById("formMsg");
    if (box) {
      box.style.display = "block";
      box.textContent = ar
        ? "هذه معاينة فقط: النموذج غير موصول بلوحة القضايا، وما انبعت شي."
        : "This is a preview only: the form is not connected to the case system and nothing was sent.";
    }
    return false;
  };
})();
