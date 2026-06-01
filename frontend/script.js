const API_URL = "http://127.0.0.1:8000/api/v1/triagem";
const API_BASE_URL = "http://127.0.0.1:8000";


// Gerenciamento do Modal Ético
const modal = document.getElementById('disclaimer-modal');
const mainContent = document.getElementById('main-content');
const btnAceitar = document.getElementById('btn-aceitar');

btnAceitar.addEventListener('click', () => {
    modal.style.display = 'none';
    mainContent.classList.remove('blurred');
});

// Envio do Formulário para o Backend
document.getElementById('symptom-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    const formData = new FormData(e.target);

    const payload = {
        febre: formData.get('febre') ? 1 : 0,
        tosse: formData.get('tosse') ? 1 : 0,
        dor_cabeca: formData.get('dor_cabeca') ? 1 : 0,
        falta_ar: formData.get('falta_ar') ? 1 : 0,
        dor_garganta: formData.get('dor_garganta') ? 1 : 0
    };

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error("Erro na comunicação com a API de triagem.");
        }

        const data = await response.json();

        exibirResultado(data.resultado);

    } catch (error) {
        alert("Não foi possível processar a triagem. Verifique se o servidor backend está rodando.");
        console.error(error);
    }
});

function exibirResultado(res) {
    const container = document.getElementById('result-container');
    const status = document.getElementById('result-status');
    const text = document.getElementById('result-text');

    status.innerText = res.classificacao;
    status.style.color = res.cor;
    text.innerText = res.recomendacao;

    container.classList.remove('hidden');
    container.scrollIntoView({
        behavior: 'smooth'
    });
}