// Botão "Copiar" das páginas de Engenharia de Prompt.
document.querySelectorAll(".btn-copiar").forEach(function (botao) {
  botao.addEventListener("click", async function () {
    const alvo = document.querySelector(botao.dataset.alvo);
    if (!alvo) return;
    const original = botao.textContent;
    try {
      await navigator.clipboard.writeText(alvo.textContent.trim());
      botao.textContent = "Copiado!";
    } catch (erro) {
      botao.textContent = "Falhou";
    }
    setTimeout(function () { botao.textContent = original; }, 1500);
  });
});
