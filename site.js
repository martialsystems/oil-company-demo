(function () {
  var head = document.querySelector(".site-head");
  var btn = document.querySelector(".menu-btn");
  var nav = document.getElementById("nav");
  var localeBtn = document.querySelector(".locale");
  var localePanel = document.querySelector(".locale-panel");

  function setHeadH() {
    if (head) var h = head.offsetHeight;
    document.documentElement.style.setProperty("--head-h", h + "px");
    document.documentElement.style.setProperty("--header-h", (h + 8) + "px");
  }
  setHeadH();
  window.addEventListener("resize", setHeadH);

  function closeAllMega() {
    document.querySelectorAll(".nav-item.open").forEach(function (el) {
      el.classList.remove("open");
      var t = el.querySelector(".nav-top");
      if (t && t.tagName === "BUTTON") t.setAttribute("aria-expanded", "false");
    });
  }

  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? "Close" : "Menu";
      if (!open) closeAllMega();
    });
  }

  document.querySelectorAll(".nav-item > .nav-top").forEach(function (top) {
    if (top.tagName !== "BUTTON") return;
    top.addEventListener("click", function (e) {
      var item = top.parentElement;
      var was = item.classList.contains("open");
      closeAllMega();
      if (!was) {
        item.classList.add("open");
        top.setAttribute("aria-expanded", "true");
      }
      e.preventDefault();
    });
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      closeAllMega();
      if (localePanel) localePanel.classList.remove("open");
      if (localeBtn) localeBtn.setAttribute("aria-expanded", "false");
      if (document.body.classList.contains("nav-open") && btn) btn.click();
    }
  });

  document.addEventListener("click", function (e) {
    if (!e.target.closest(".nav-item")) closeAllMega();
    if (localePanel && localeBtn && !e.target.closest(".head-tools")) {
      localePanel.classList.remove("open");
      localeBtn.setAttribute("aria-expanded", "false");
    }
  });

  if (localeBtn && localePanel) {
    localeBtn.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = localePanel.classList.toggle("open");
      localeBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  function pathOf(href) {
    try {
      var u = new URL(href, location.href);
      var path = u.pathname.replace(/\/+$/, "") || "/";
      if (path.endsWith("/index.html")) path = path.slice(0, -11).replace(/\/+$/, "") || "/";
      return { origin: u.origin, path: path, search: u.search, hash: u.hash };
    } catch (err) {
      return null;
    }
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[href]");
    if (!a || a.target === "_blank" || a.hasAttribute("download")) return;
    var to = pathOf(a.getAttribute("href"));
    if (!to || to.origin !== location.origin) return;
    var here = pathOf(location.href);
    if (to.path === here.path && to.search === here.search) {
      e.preventDefault();
      if (to.hash && to.hash !== location.hash) {
        location.hash = to.hash;
      } else if (!to.hash) {
        // Same page, no fragment (the logo): scroll to the top and drop any #fragment.
        if (location.hash) history.replaceState(null, "", location.pathname + location.search);
        window.scrollTo({ top: 0, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
      }
    }
  });
  document.querySelectorAll("[data-copy-link]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var url = location.href;
      var done = function () { btn.textContent = "Link copied"; };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(done).catch(function () { btn.textContent = url; });
      } else {
        done();
      }
    });
  });

  document.querySelectorAll("form[data-demo-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      form.hidden = true;
      var ok = form.parentElement.querySelector(".ok");
      if (ok) ok.style.display = "block";
    });
  });
})();
