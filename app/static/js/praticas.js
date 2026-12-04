// Barra de progresso do checklist (atualiza em tempo real).
document.addEventListener("DOMContentLoaded", function () {
  var checklist = document.getElementById("checklist");
  var barra = document.getElementById("barra");
  if (!checklist || !barra) return;

  var caixas = checklist.querySelectorAll('input[type="checkbox"]');

  function atualizar() {
    var marcadas = checklist.querySelectorAll('input[type="checkbox"]:checked').length;
    var pct = caixas.length ? Math.round((marcadas / caixas.length) * 100) : 0;
    barra.style.width = pct + "%";
    barra.textContent = pct + "%";
    barra.setAttribute("aria-valuenow", pct);
    barra.classList.toggle("bg-success", pct === 100);
    barra.classList.toggle("bg-info", pct !== 100);
  }

  caixas.forEach(function (c) { c.addEventListener("change", atualizar); });
  atualizar();
});
