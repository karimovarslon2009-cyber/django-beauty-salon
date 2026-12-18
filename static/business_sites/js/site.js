document.querySelector(".mirror")?.addEventListener("pick", (event) => {
  const button = event.currentTarget.querySelector(`[data-pick="${event.detail}"]`);
  event.currentTarget.style.setProperty("--polish", button.style.getPropertyValue("--c"));
});
