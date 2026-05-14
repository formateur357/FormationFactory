(function () {
  const isSlideDeck = document.body.classList.contains("slide-deck");
  if (!isSlideDeck) {
    return;
  }

  document.addEventListener("keydown", (event) => {
    if (event.key === "Home") {
      window.location.hash = "";
    }
  });
})();
