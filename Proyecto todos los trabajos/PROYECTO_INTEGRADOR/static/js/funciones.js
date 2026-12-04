document.addEventListener("DOMContentLoaded", function () {
  // Botón "Copiar código" de la vista de código
  var boton = document.getElementById("copiar");
  var codigo = document.getElementById("codigo");
  if (boton && codigo) {
    boton.addEventListener("click", function () {
      navigator.clipboard.writeText(codigo.textContent).then(function () {
        boton.textContent = "¡Copiado!";
        setTimeout(function () { boton.textContent = "Copiar código"; }, 1500);
      });
    });
  }

  // Al ver un resultado, bajar hasta él
  var salida = document.querySelector(".salida, .error");
  if (salida) salida.scrollIntoView({ block: "nearest" });
});
