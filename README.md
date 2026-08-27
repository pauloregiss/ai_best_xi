# ⚽ AI Best XI

### Sistema inteligente para montagem e otimização de escalações de futebol

O **AI Best XI** é um sistema desenvolvido em Python para selecionar e otimizar escalações de futebol com base em **atributos individuais dos jogadores, posição, custo e desempenho**, buscando encontrar a melhor composição possível de um elenco dentro de critérios definidos pelo usuário.

O projeto utiliza técnicas de **análise de dados, normalização de atributos, criação de scores e otimização matemática** para transformar os dados dos jogadores em uma avaliação quantitativa capaz de auxiliar na montagem de um time competitivo.

---

## 🎯 Objetivo

O objetivo do projeto é responder a uma pergunta simples:

> **Qual é a melhor escalação possível utilizando os jogadores disponíveis?**

Para isso, o sistema considera diferentes fatores, permitindo comparar jogadores de maneira quantitativa e selecionar aqueles que apresentam maior valor para cada posição.

Entre os critérios utilizados estão:

* Avaliação individual do jogador;
* Adequação à posição;
* Atributos técnicos;
* Atributos físicos;
* Atributos específicos por posição;
* Custo/valor do jogador;
* Relação custo-benefício;
* Formação tática;
* Score individual;
* Composição geral do elenco.

---

## 🧠 Como funciona

O sistema utiliza uma abordagem baseada em **Score Individual** e **Custo-Benefício**.

### 1. Score Individual

Cada jogador recebe uma pontuação calculada a partir dos seus atributos.

O peso de cada atributo pode variar de acordo com a posição do jogador.

Por exemplo, um atacante pode receber maior peso para:

* Finalização;
* Posicionamento;
* Velocidade;
* Drible;
* Controle de bola.

Enquanto um zagueiro pode receber maior peso para:

* Marcação;
* Interceptação;
* Força;
* Posicionamento defensivo;
* Desarme.

---

### 2. Custo-Benefício

Além de analisar simplesmente quem possui o maior overall, o projeto busca identificar jogadores que apresentam **maior valor em relação ao seu custo**.

A ideia é evitar uma seleção baseada exclusivamente nos jogadores mais caros.

Um jogador com um score ligeiramente menor pode ser considerado uma opção melhor quando apresenta um custo significativamente inferior.

De forma simplificada:

```text
Custo-Benefício = Valor Esportivo / Custo
```

A implementação utilizada pelo projeto pode considerar outros fatores e normalizações para evitar distorções causadas pela escala dos valores.

---

### 3. Formação

O sistema permite trabalhar com diferentes formações táticas.

Exemplo:

```text
4-2-3-1
```

A formação determina a quantidade de jogadores necessária para cada posição e influencia o processo de seleção.

Exemplo:

```text
                ATA

       MEI       MEI       MEI

             VOL     VOL

LAT       ZAG       ZAG       LAT

                GOL
```

---

## 🚀 Principais funcionalidades

* ⚽ Seleção automática de jogadores;
* 📊 Cálculo de Score Individual;
* 💰 Análise de Custo-Benefício;
* 🧮 Otimização matemática da escalação;
* 🧠 Pesos diferentes para cada posição;
* 📋 Processamento de datasets de jogadores;
* 🔎 Comparação entre jogadores;
* 🏆 Montagem automática do Best XI;
* 📐 Suporte a diferentes formações;
* 📈 Possibilidade de evolução das estratégias de avaliação.

---

## 🛠️ Tecnologias utilizadas

* **Python**
* **Pandas**
* **NumPy**
* **Scikit-learn**
* **Algoritmos de otimização**
* **CSV / Data Processing**

---

## 📁 Estrutura do projeto

```text
AI-Best-XI/
│
├── app.py
├── optimizer.py
├── strategies.py
├── teste_optimizer.py
│
├── data/
│   └── datasets/
│
├── results/
│   └── ...
│
├── requirements.txt
├── README.md
└── .gitignore
```

> A estrutura pode variar conforme a versão do projeto.

---

## 💻 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/AI-Best-XI.git
```

Entre na pasta:

```bash
cd AI-Best-XI
```

---

### 2. Crie um ambiente virtual

No Windows:

```bash
python -m venv venv
```

Ative o ambiente:

```bash
venv\Scripts\activate
```

No Linux/macOS:

```bash
source venv/bin/activate
```

---

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

## ▶️ Executando o projeto

Depois de instalar as dependências, execute o programa principal:

```bash
python app.py
```

Caso queira executar os testes do otimizador:

```bash
python teste_optimizer.py
```

---

## 📊 Exemplo de utilização

Uma execução pode receber uma formação e uma estratégia:

```text
AI BEST XI OPTIMIZER
====================

Formação: 4-2-3-1
Estratégia: Custo-benefício
```

O sistema então processa os jogadores disponíveis e calcula os melhores candidatos para cada posição.

Exemplo conceitual:

```text
=============================
       BEST XI
=============================

GOL  → Jogador A

LAT  → Jogador B
ZAG  → Jogador C
ZAG  → Jogador D
LAT  → Jogador E

VOL  → Jogador F
VOL  → Jogador G

MEI  → Jogador H
MEI  → Jogador I
MEI  → Jogador J

ATA  → Jogador K
```

---

# 📐 Estratégias

O projeto foi desenvolvido de forma modular para permitir a criação e comparação de diferentes estratégias.

Entre elas:

### Score Individual

Avalia a qualidade esportiva individual do jogador.

```text
Score = Σ (Atributo × Peso)
```

### Custo-Benefício

Busca jogadores que ofereçam maior desempenho relativo ao seu custo.

```text
Custo-Benefício = Score / Custo
```

### Estratégias futuras

O projeto pode ser expandido para incluir:

* Potencial de crescimento;
* Idade;
* Salário;
* Valor de mercado;
* Características físicas;
* Sinergia entre jogadores;
* Adequação tática;
* Flexibilidade posicional;
* Probabilidade de desenvolvimento;
* Restrição de orçamento;
* Diferentes estilos de jogo.

---

# 🔬 Evolução do projeto

O AI Best XI está sendo desenvolvido de maneira incremental.

### V1

Primeira versão do sistema de seleção.

### V2

Introdução de estratégias específicas para avaliação dos jogadores.

### V3

Refinamento do processo de pontuação e análise de custo-benefício.

### V3.1

Introdução/refinamento do **Score Individual**, buscando uma avaliação mais adequada às características específicas de cada posição.

### Próximas versões

Possíveis evoluções:

* Otimização multiobjetivo;
* Score por posição;
* Ajuste automático dos pesos;
* Machine Learning;
* Otimização sob restrição de orçamento;
* Análise de sinergia;
* Interface gráfica;
* Dashboard estatístico;
* Comparação entre diferentes formações.

---

# 📈 Possibilidades de expansão

O projeto pode evoluir de um simples sistema de seleção para uma plataforma completa de análise futebolística.

Possíveis funcionalidades:

```text
Dataset
   ↓
Pré-processamento
   ↓
Score Individual
   ↓
Avaliação por posição
   ↓
Custo-Benefício
   ↓
Otimização
   ↓
Formação
   ↓
Best XI
```

Também é possível futuramente utilizar algoritmos de **Machine Learning** para aprender quais combinações de atributos estão associadas a jogadores de maior desempenho.

---

# 🧪 Testes

Os testes podem ser executados através de:

```bash
python teste_optimizer.py
```

O objetivo dos testes é verificar:

* Carregamento do dataset;
* Processamento dos jogadores;
* Cálculo dos scores;
* Aplicação das estratégias;
* Seleção por posição;
* Funcionamento do otimizador;
* Geração da escalação final.

---

# 📚 Dataset

O projeto utiliza dados estruturados de jogadores de futebol.

Os dados podem conter informações como:

* Nome;
* ID;
* Posição;
* Overall;
* Atributos técnicos;
* Atributos físicos;
* Valor de mercado;
* Salário;
* Idade;
* Características individuais.

Caso o dataset utilizado possua restrições de distribuição, recomenda-se manter apenas o código e disponibilizar instruções para que o usuário obtenha os dados de forma legítima.

---

# ⚠️ Observações

Este projeto possui finalidade **educacional, experimental e de análise de dados**.

O resultado gerado pelo sistema representa uma avaliação quantitativa baseada nos critérios implementados e não deve ser interpretado como uma previsão absoluta de desempenho real.

A qualidade da escalação depende diretamente da qualidade, atualização e estrutura dos dados utilizados.

---

# 🔮 Roadmap

* [x] Importação dos jogadores
* [x] Sistema de seleção
* [x] Estratégias de avaliação
* [x] Score Individual
* [x] Estratégia de Custo-Benefício
* [ ] Score específico por posição
* [ ] Otimização multiobjetivo
* [ ] Restrição de orçamento
* [ ] Análise de sinergia
* [ ] Interface gráfica
* [ ] Dashboard
* [ ] Machine Learning
* [ ] Sistema de comparação entre formações

---

# 🤝 Contribuições

Contribuições são bem-vindas.

Para contribuir:

```bash
git clone https://github.com/SEU-USUARIO/AI-Best-XI.git
```

Crie uma branch:

```bash
git checkout -b feature/nova-funcionalidade
```

Faça suas alterações, depois:

```bash
git add .
git commit -m "Adiciona nova funcionalidade"
git push origin feature/nova-funcionalidade
```

Depois, abra um Pull Request no GitHub.

---

# 👨‍💻 Autor

**Paulo Régis Pereira Lima**

Projeto desenvolvido como estudo e aplicação prática de:

* Python;
* Inteligência Artificial;
* Otimização;
* Análise de dados;
* Machine Learning;
* Estatística aplicada ao futebol.

---

# 📄 Licença

Este projeto ainda não possui uma licença definida.

Caso o projeto seja disponibilizado publicamente, recomenda-se adicionar um arquivo `LICENSE` especificando as condições de uso e distribuição.

---

## ⭐ Se este projeto for útil

Considere deixar uma ⭐ no repositório e acompanhar a evolução do projeto.

**AI Best XI — Transformando dados de jogadores em decisões de escalação.** ⚽📊
