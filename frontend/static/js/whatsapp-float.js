(() => {
  const floatingLink = document.querySelector(".whatsapp-float");
  if (!floatingLink || !("IntersectionObserver" in window)) return;

  const visibleContactLinks = new Set();
  const contactLinks = document.querySelectorAll('main a[href*="wa.link/"]');
  if (!contactLinks.length) return;

  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (entry.isIntersecting) visibleContactLinks.add(entry.target);
      else visibleContactLinks.delete(entry.target);
    }
    floatingLink.classList.toggle("is-obscured-by-contact", visibleContactLinks.size > 0);
    floatingLink.setAttribute("aria-hidden", visibleContactLinks.size > 0 ? "true" : "false");
    floatingLink.tabIndex = visibleContactLinks.size > 0 ? -1 : 0;
  }, { threshold: 0.15 });

  contactLinks.forEach((link) => observer.observe(link));
})();
