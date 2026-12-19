/* Call-back form: sends to Netlify Forms without leaving the page, then shows a thank-you message.
   Without JavaScript the form still posts normally and Netlify shows /call-back-requested/. */
(function () {
  document.querySelectorAll('form[name="callback"]').forEach(function (form) {
    form.addEventListener("submit", function (e) {
      if (!window.fetch || !window.URLSearchParams) return;
      e.preventDefault();
      var btn = form.querySelector('button[type="submit"]'), status = form.querySelector(".cb-status");
      btn.disabled = true; status.textContent = "Sending…";
      fetch("/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: new URLSearchParams(new FormData(form)).toString() })
        .then(function (r) {
          if (!r.ok) throw new Error(r.status);
          if (window.mbTrackCallback) window.mbTrackCallback();
          var done = document.createElement("div");
          done.className = "cb-done"; done.setAttribute("role", "status"); done.tabIndex = -1;
          done.innerHTML = "<p><strong>Thank you. Your request has been sent.</strong></p><p>Daniela will call you back during working hours. If you would rather speak to her now, call <a href=\"tel:+441473279148\">01473 279148</a>.</p>";
          form.replaceWith(done); done.focus();
        })
        .catch(function () {
          btn.disabled = false;
          status.innerHTML = "Sorry, that did not send. Please try again, or call Daniela on <a href=\"tel:+441473279148\">01473 279148</a>.";
        });
    });
  });
})();
