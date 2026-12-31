(() => {
  document.querySelectorAll("[data-plan-selector]").forEach((selector) => {
    const groupContainer = document.getElementById(selector.getAttribute("aria-controls"));
    if (!groupContainer) return;

    const groups = [...groupContainer.querySelectorAll("[data-plan-group]")];
    const update = () => {
      const selected = selector.value;
      groups.forEach((group) => {
        group.hidden = group.dataset.planGroup !== selected;
      });
    };

    update();
    selector.addEventListener("change", update);
  });
})();
