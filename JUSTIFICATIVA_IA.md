# Justificativa da Inteligência Artificial

## Visão Geral

O projeto utiliza técnicas de Machine Learning supervisionado para auxiliar na classificação preliminar do nível de urgência de pacientes a partir da presença ou ausência de sintomas previamente definidos.

A solução foi concebida para atuar como uma ferramenta educacional de apoio à decisão, permitindo que o usuário receba uma orientação inicial sobre a gravidade potencial de sua situação clínica.

É importante destacar que o sistema não realiza diagnósticos médicos e não substitui avaliação profissional.

---

# Problema Social Atacado

Muitas pessoas enfrentam dificuldades para interpretar seus sintomas e decidir quando procurar atendimento médico.

Em diversos casos, pacientes procuram serviços de emergência para situações de baixa gravidade, enquanto outros deixam de buscar ajuda mesmo apresentando sinais de alerta.

O projeto busca reduzir essa dificuldade por meio de uma triagem preliminar automatizada.

---

# Abordagem de Inteligência Artificial Escolhida

Foi adotado um modelo de Machine Learning supervisionado baseado em Árvore de Decisão (Decision Tree Classifier).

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

# Por Que Foi Escolhida uma Árvore de Decisão?

## 1. Interpretabilidade

Permite compreender quais sintomas influenciaram cada classificação.

## 2. Baixa Complexidade Computacional

Treinamento rápido, inferência rápida e baixo consumo de recursos.

## 3. Adequação ao Problema

As regras de decisão são simples e transparentes para o contexto do MVP.

---

# Dados Utilizados

Foram utilizados dados sintéticos gerados programaticamente para fins acadêmicos.

---

# Processo de Treinamento

Geração de Dados Sintéticos
↓
Criação do Dataset
↓
Separação Treino/Teste
↓
Treinamento da Árvore de Decisão
↓
Avaliação da Acurácia
↓
Persistência do Modelo (.joblib)

---

# Processo de Inferência

Frontend
↓
API FastAPI
↓
Validação dos Dados
↓
Serviço de Predição
↓
Modelo Treinado
↓
Classificação da Urgência
↓
Resposta ao Usuário

---

# Técnicas de IA Aplicadas

Utiliza:
- Machine Learning Supervisionado
- Classificação Multiclasse
- Árvore de Decisão

Não utiliza:
- LLMs
- RAG
- Fine-Tuning
- Engenharia de Prompt

---

# Arquitetura da Solução

Usuário
↓
Frontend (HTML/CSS/JS)
↓
FastAPI
↓
Predictor Service
↓
Decision Tree
↓
Resultado

---

# Limitações

- Não utiliza dados clínicos reais.
- Não realiza diagnóstico médico.
- Possui finalidade acadêmica.
- Utiliza conjunto reduzido de sintomas.

---

# Conclusão

O projeto demonstra a aplicação prática de Inteligência Artificial em um contexto de impacto social, utilizando Machine Learning supervisionado para automatizar um processo inicial de triagem de sintomas.
