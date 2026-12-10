// Skill filter for the project board. Progressive enhancement: without JS every panel shows.
(function () {
  document.querySelectorAll(".filters").forEach(function (bar) {
    var board = bar.nextElementSibling;
    if (!board || !board.classList.contains("board")) return;
    var chips = bar.querySelectorAll(".chip");
    bar.hidden = false;
    bar.addEventListener("click", function (ev) {
      var chip = ev.target.closest(".chip");
      if (!chip) return;
      var f = chip.dataset.filter;
      chips.forEach(function (c) { c.setAttribute("aria-pressed", String(c === chip)); });
      board.querySelectorAll(".panel").forEach(function (p) {
        p.hidden = f !== "all" && p.dataset.cats.split(" ").indexOf(f) === -1;
      });
    });
  });
})();
