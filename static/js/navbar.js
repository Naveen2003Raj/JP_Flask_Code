// Navbar line on scroll. Adds .scrolled and fills the thin progress line.
(function () {
  function update() {
    var navbar = document.querySelector(".navbar");
    if (!navbar) return;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    navbar.classList.toggle("scrolled", window.scrollY > 30);
    navbar.style.setProperty("--scroll-progress", max > 0 ? window.scrollY / max : 0);
  }
  window.addEventListener("scroll", update, { passive: true });
  document.addEventListener("DOMContentLoaded", update);
  update();
})();