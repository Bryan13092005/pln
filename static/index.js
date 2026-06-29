const lblResultado = document.getElementById("resultado");
const inputTexto = document.getElementById("inputText");

function tokenizar() {
    // Agrega la URL completa de tu backend Flask (puerto 5000)
    fetch('http://127.0.0.1:5000/tokenizar', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            texto: inputTexto.value
        })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`Error en el servidor: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        lblResultado.innerHTML = `<p>Palabras encontradas: ${data.contador}</p>
        <p>Listado de palabras: ${data.listadoPalabras.join(', ')}</p>`;
        //lblResultado.textContent = `Palabras encontradas: ${data.contador}\nListado de palabras: ${data.listadoPalabras.join(', ')}`;
    })
    .catch(error => {
        console.error("Hubo un problema con la petición:", error);
    });
    //inputTexto.value = "";
}

function normalizar(){
    fetch('http://127.0.0.1:5000/normalizar', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            texto: inputTexto.value
        })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`Error en el servidor: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        lblResultado.textContent = `Texto normalizado: ${data.texto_normalizado}`;
    })
    .catch(error => {
        console.error("Hubo un problema con la petición:", error);
    });
    //inputTexto.value = "";
}

function lematizar(){
    fetch('http://127.0.0.1:5000/lematizar', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            texto: inputTexto.value
        })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`Error en el servidor: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        lblResultado.textContent = `Texto lematizado: ${data.texto_lematizado}`;
    })
    .catch(error => {
        console.error("Hubo un problema con la petición:", error);
    });
}

function stemming(){
    fetch('http://127.0.0.1:5000/stemming', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            texto: inputTexto.value
        })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`Error en el servidor: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        lblResultado.innerHTML = `<p>Listado de raíces: ${data.listadoRaices.join(', ')}</p>`;
        lblResultado.innerHTML += `<p>Mensaje final: ${data.mensaje_final}</p>`;
    })
    .catch(error => {
        console.error("Hubo un problema con la petición:", error);
    });
}