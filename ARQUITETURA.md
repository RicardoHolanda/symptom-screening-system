# Arquitetura da Solução

## Diagrama

```text
Usuário
   │
   ▼
Frontend (HTML/CSS/JS)
   │
   ▼
FastAPI REST API
   │
   ▼
Predictor Service
   │
   ▼
Decision Tree (Scikit-Learn)
   │
   ▼
Classificação de Urgência
```

## Justificativa Tecnológica

### FastAPI
Escolhida por simplicidade, desempenho e documentação automática.

### Decision Tree
Escolhida pela interpretabilidade, facilidade de treinamento e adequação ao escopo do MVP.

### Dados Sintéticos
Utilizados para fins acadêmicos e demonstração da solução.

## Técnicas de IA Aplicadas

O projeto utiliza Machine Learning supervisionado.

Não utiliza:
- LLM
- RAG
- Fine-Tuning
- Engenharia de Prompt

A classificação é realizada por uma Árvore de Decisão treinada para identificar níveis de urgência a partir dos sintomas informados.
