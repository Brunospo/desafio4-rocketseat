# 🚀 Desafio Rocketseat: Calculadoras  

Este projeto implementa uma **API Flask** com quatro calculadoras independentes, cada uma com sua própria lógica de negócio.  
A arquitetura segue o padrão **Factory**, responsável pela criação das instâncias das calculadoras.  

## 📂 Estrutura do Projeto  

- `src/calculators/` → Implementação da lógica de cada calculadora.  
- `src/main/factories/` → Fábricas responsáveis por instanciar as calculadoras.  
- `src/main/routes/` → Definição das rotas da API.  
- `tests/` → Testes automatizados de cada calculadora.  

---

## 🧮 Calculadoras Disponíveis  

Cada calculadora é acessível via um **endpoint POST** em:  
👉 `http://127.0.0.1:3000/calculator/{id}`  

### 🔹 Calculadora 1 → `/calculator/1`  

Recebe um único número e o divide em três partes iguais:  

- **Parte 1**: `(parte ÷ 4 + 7)² × 0.257`  
- **Parte 2**: `(parte ^ 2.121 ÷ 5) + 1`  
- **Parte 3**: valor original da parte.  

➡️ O resultado final é a **soma das três partes**.  

---

### 🔹 Calculadora 2 → `/calculator/2`  

- Entrada: **N números**.  
- Operações: cada número é multiplicado por 11 e elevado a `0.95`.  
- Resultado: **inverso do desvio padrão** desses valores.  

📌 Usa `NumPy` para o cálculo do desvio padrão.  

---

### 🔹 Calculadora 3 → `/calculator/3`  

- Entrada: **N números**.  
- Operações: calcula a **variância** com `numpy.var`.  
- Resultado:  
  - ✅ **Sucesso** → se `variância < produto dos números`.  
  - ❌ **Falha** → caso contrário.  

---

### 🔹 Calculadora 4 → `/calculator/4`  

- Entrada: **N números**.  
- Resultado: **média aritmética** da lista.  

---

## ⚙️ Instalação  

Clone o repositório e instale as dependências:  

```bash
pip install -r requirements.txt
```

## ▶️ Executando o projeto

Na raiz do projeto:

```bash
python3 run.py
```

As rotas ficarão disponíveis em:
👉 <http://127.0.0.1:3000/>

## 🧪 Executando os testes

Dentro da pasta ``tests``:

```bash
pytest -s -v
```

## 📦 Dependências

``Flask`` → criação da API.

``pytest`` → execução de testes.

``NumPy`` → cálculos matemáticos.

## 📌 Observações

O projeto segue uma arquitetura modular e escalável.

Novas calculadoras podem ser adicionadas facilmente seguindo o padrão Factory.
