# Desafio Rocketseat: Calculadoras

Este projeto contém uma API Flask com quatro diferentes calculadoras, cada uma com sua própria lógica de negócio. A estrutura do projeto é organizada em torno do padrão de design Factory para a criação de instâncias de cada calculadora.

A pasta `src/calculators` contém a lógica de cada calculadora, enquanto a pasta `src/main/factories` utiliza o padrão Factory para instanciar as calculadoras e a pasta `src/main/routes` define as rotas da API. Os testes para cada calculadora estão localizados em `tests/`.

## Descrição das Calculadoras

O projeto possui quatro calculadoras, cada uma acessível através de um endpoint POST:

### Calculadora 1: `/calculator/1`

Esta calculadora processa um único número, dividindo-o em três partes iguais. A lógica de cálculo é a seguinte:

* **Primeira parte**: dividida por 4, o resultado é somado a 7, elevado ao quadrado e, por fim, multiplicado por 0.257.
* **Segunda parte**: elevada à potência de 2.121, dividida por 5 e somada a 1.
* **Terceira parte**: permanece com seu valor original.
O resultado final é a soma desses três valores.

### Calculadora 2: `/calculator/2`

Esta calculadora recebe múltiplos números (N números). Cada número é multiplicado por 11 e elevado à potência de 0.95. O resultado final é o inverso do desvio padrão desses resultados (1/resultado). A biblioteca `Numpy` é utilizada para calcular o desvio padrão.

### Calculadora 3: `/calculator/3`

Esta calculadora recebe N números como entrada. A variância de todos os números é calculada usando o método `var` da biblioteca `Numpy`. Se a variância for menor que a multiplicação de todos os números, uma mensagem de sucesso é apresentada. Caso contrário, uma mensagem de falha é retornada.

### Calculadora 4: `/calculator/4`

Esta calculadora retorna a média de uma lista de números fornecida.

## Dependências

As dependências do projeto estão listadas no arquivo `requirements.txt`:

* `Flask`: Utilizado para criar a API.
* `pytest`: Utilizado para o framework de testes.
* `numpy`: Utilizado para cálculos matemáticos, como variância e desvio padrão.

Para instalar as dependências, execute o seguinte comando:

```bash
pip install -r requirements.txt
```

Para rodar o projeto, na raiz do projeto execute o seguinte comando:

```bash
python3 run.py 
```

Para rodar os testes, na pasta tests execute o seguinte comando:

```bash
pytest -s -v
```
