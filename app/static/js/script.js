document.getElementById("ano").textContent = new Date().getFullYear();

const filtro = document.getElementById("filtro");
if (filtro) {
  filtro.addEventListener("keyup", function () {
    const termo = filtro.value.toLowerCase();
    document.querySelectorAll("#tabela-modelos tbody tr").forEach(function (linha) {
      linha.style.display = linha.textContent.toLowerCase().includes(termo) ? "" : "none";
    });
  });
}

const form = document.getElementById("form-prompt");
if (form) {
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    const linguagem = document.getElementById("linguagem").value;
    const tarefa = document.getElementById("tarefa").value;
    const resultado = document.getElementById("resultado-prompt");
    resultado.textContent = 'Estou usando ' + linguagem + '. Crie um código para ' + tarefa +
      '. Explique passo a passo e inclua comentários em português.';
    resultado.classList.remove("d-none");
  });
}

const checks = document.querySelectorAll("#checklist input");
const barra = document.getElementById("barra");
checks.forEach(function (check) {
  check.addEventListener("change", function () {
    const marcados = document.querySelectorAll("#checklist input:checked").length;
    const pct = Math.round((marcados / checks.length) * 100);
    barra.style.width = pct + "%";
    barra.textContent = pct + "%";
  });
});
