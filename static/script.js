const API_URL= "/contatos"
const form= document.getElementById("form-contato");
const inputId= document.getElementById("contato_id");
const inputNome= document.getElementById("nome");
const inputTelefone= document.getElementById("telefone");
const inputEmail= document.getElementById("email");
const btnSalvar= document.getElementById("salvar");
const btnCancelar= document.getElementById("cancelar");
const inputBusca= document.getElementById("busca");
const listaEl= document.getElementById("lista-contatos");
const vazioEl= document.getElementById("vazio");

document.addEventListener("DOMContentLoaded", ()=>carregarContatos());

let timeoutBusca;
inputBusca.addEventListener("input",()=>{
    clearTimeout(timeoutBusca)
    timeoutBusca=setTimeout(()=>carregarContatos(inputBusca.value),300);
});

form.addEventListener("submit",async(evento) =>{
    evento.preventDefault();

    const contato={
        nome: inputNome.value.trim(),
        telefone: inputTelefone.value.trim(),
        email: inputEmail.value.trim(),
    };

    const id = inputId.value;
    const edit= Boolean(id);
    const resp = await fetch(edit ? `${API_URL}/${id}` : API_URL, {
        method:edit ? "PUT":"POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify(contato),});

    if (!resp.ok){
        const erro = await resp.json();
        alert(erro.erro || "Ocorreu um erro ao tentar salvar")
        return;
    }

    limparFormulario();
    carregarContatos(inputBusca.value);
});

btnCancelar.addEventListener("click", limparFormulario);

function limparFormulario(){
    inputId.value ="";
    form.reset();
    btnSalvar.textContent = "Cadastrar";
    btnCancelar.style.display ="none";
}

async function carregarContatos(termo="") {
    const url = termo?`${API_URL}?q=${encodeURIComponent(termo)}`:API_URL;
    const resp =await fetch(url);
    const contatos =await resp.json();
    desenharTabela(contatos);
}

function desenharTabela(contatos){
    listaEl.innerHTML="";

    if (contatos.length == 0){
        vazioEl.style.display = "block"
        return;
    }
    vazioEl.style.display = "none";
    contatos.forEach((contato) => {
        const linha =document.createElement("tr");
        linha.innerHTML=`
      <td>${escapeHtml(contato.nome)}</td>
      <td>${escapeHtml(contato.telefone || "-")}</td>
      <td>${escapeHtml(contato.email || "-")}</td>
      <td class="acoes">
        <button class="btn-editar" data-id="${contato.id}">Editar</button>
        <button class="btn-apagar" data-id="${contato.id}">Apagar</button>
      </td>
      `;
      listaEl.appendChild(linha);
    });

    document.querySelectorAll(".btn-editar").forEach((botao)=>{
        botao.addEventListener("click",()=> iniciarEdicao(botao.dataset.id));
    });
    document.querySelectorAll(".btn-apagar").forEach((botao)=>{
        botao.addEventListener("click",()=>apagarContato(botao.dataset.id));
    });
}

async function iniciarEdicao(id) {
    const resp =await fetch(`${API_URL}/${id}`);
    if (!resp.ok) return;
    const contato = await resp.json();

    inputId.value =contato.id;
    inputNome.value=contato.nome;
    inputTelefone.value=contato.telefone||"";
    inputEmail.value= contato.email||"";

    btnSalvar.textContent = "Atualizar";
    btnCancelar.style.display= "inline-block";
    inputNome.focus();
}

async function apagarContato(id) {
    if(!confirm("Quer apagar esse contato?")) return;

    const resp = await fetch(`${API_URL}/${id}`, {method:"DELETE"});
    if(!resp.ok){
        alert("Não foi apagar esse contato");
        return;
    }
    carregarContatos(inputBusca.value);
}

function escapeHtml(texto){
    const div = document.createElement("div");
    div.textContent = texto;
    return div.innerHTML;
}