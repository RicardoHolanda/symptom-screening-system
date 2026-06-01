# Sistema de Triagem Inteligente de Sintomas

## 📌 Sobre o Projeto

O Sistema de Triagem Inteligente de Sintomas é uma aplicação web desenvolvida com foco em impacto social, permitindo que usuários informem sintomas básicos e recebam uma classificação preliminar de urgência.

O objetivo é auxiliar na orientação inicial do paciente, fornecendo uma recomendação educacional baseada em um modelo de Inteligência Artificial treinado para classificar níveis de urgência.

⚠️ Este sistema não realiza diagnósticos médicos e não substitui avaliação profissional.

---

# 🎯 Problema Social

Muitas pessoas possuem dificuldade em identificar a gravidade inicial de seus sintomas e decidir quando procurar atendimento médico.

O sistema busca fornecer uma orientação preliminar simples e acessível.

---

# 🤖 Solução de Inteligência Artificial

O projeto utiliza Machine Learning supervisionado através de uma Árvore de Decisão (Decision Tree) implementada com Scikit-Learn.

Entradas:
- Febre
- Tosse
- Dor de cabeça
- Falta de ar
- Dor de garganta

Saídas:
- Urgência Baixa
- Urgência Média
- Urgência Alta

---

# 🏗 Arquitetura da Solução

Usuário → Frontend → FastAPI → Serviço de Predição → Modelo ML → Resultado

---

# 🛠 Tecnologias Utilizadas

## Frontend
- HTML5
- CSS3
- JavaScript

## Backend
- Python
- FastAPI
- Uvicorn
- Pydantic

## IA
- Scikit-Learn
- DecisionTreeClassifier
- Pandas
- NumPy
- Joblib

---

# 🚀 Execução

## Backend

```bash
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

## Frontend

```bash
cd frontend
python -m http.server 3000
```

Acesse:

http://localhost:3000

---

# 🧪 Testes

```bash
pytest
```

---

# 🔒 Limitações

- Não substitui consulta médica.
- Utiliza dados sintéticos.
- Finalidade acadêmica.
