// script.js - Pequeñas mejoras de uso.
// Importante: Python (Flask) siempre vuelve a validar todo en el servidor.

// 1. Mostrar u ocultar la contraseña en el login
var botonVer = document.getElementById("ver-contrasena");
var campoContrasena = document.getElementById("contrasena");

if (botonVer && campoContrasena) {
  botonVer.addEventListener("click", function () {
    if (campoContrasena.type === "password") {
      campoContrasena.type = "text";
      botonVer.textContent = "Ocultar";
    } else {
      campoContrasena.type = "password";
      botonVer.textContent = "Mostrar";
    }
  });
}

// 2. Contador de caracteres de la descripción
var descripcion = document.getElementById("descripcion");
var contador = document.getElementById("contador");

if (descripcion && contador) {
  contador.textContent = descripcion.value.length;
  descripcion.addEventListener("input", function () {
    contador.textContent = descripcion.value.length;
  });
}

// 3. Pedir confirmación antes de marcar una mascota como adoptada
var formEstado = document.getElementById("form-estado");

if (formEstado) {
  formEstado.addEventListener("submit", function (evento) {
    var seguro = confirm("¿Seguro que quieres marcar esta mascota como adoptada?");
    if (!seguro) {
      evento.preventDefault();
    }
  });
}

// 4. Ocultar los mensajes verdes de éxito después de 5 segundos
var mensajesOk = document.querySelectorAll(".mensaje.ok");

if (mensajesOk.length > 0) {
  setTimeout(function () {
    for (var i = 0; i < mensajesOk.length; i++) {
      mensajesOk[i].style.display = "none";
    }
  }, 5000);
}
