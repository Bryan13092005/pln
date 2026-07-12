const chat = document.getElementById("chat");
const input = document.getElementById("mensaje");

function agregarMensaje(texto, clase){

    const div = document.createElement("div");

    div.className = clase + " mensaje";

    div.innerText = texto;

    chat.appendChild(div);

    chat.scrollTop = chat.scrollHeight;

}

async function enviarMensaje(){

    const mensaje = input.value.trim();

    if(mensaje=="") return;

    agregarMensaje(mensaje,"user");

    input.value="";

    try{

        const respuesta = await fetch("http://127.0.0.1:5001/chat",{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({

                mensaje:mensaje

            })

        });

        const datos = await respuesta.json();

        let texto = "";

        if(datos.respuesta){

            texto = datos.respuesta;

        }

        else if(datos.texto_normalizado){

            texto = datos.texto_normalizado;

        }

        else if(datos.texto_lematizado){

            texto = datos.texto_lematizado;

        }

        else if(datos.mensaje_final){

            texto = datos.mensaje_final;

        }

        else if(datos.listadoPalabras){

            texto =
            "Palabras:\n\n" +
            datos.listadoPalabras.join("\n") +
            "\n\nCantidad: " +
            datos.contador;

        }

        else{

            texto = JSON.stringify(datos,null,2);

        }

        agregarMensaje(texto,"bot");

    }

    catch(error){

        agregarMensaje("No se pudo conectar con el servidor.","bot");

    }

}

input.addEventListener("keypress",(e)=>{

    if(e.key==="Enter"){

        enviarMensaje();

    }

});