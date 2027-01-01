# Cálculo Numérico

Curso em 16 aulas, com uma publicação a cada dois dias, às 20h, alternando com o curso de [Cálculo Vetorial](https://github.com/WandersonManhaes/calculo-vetorial). Começa pelos erros do computador e segue com equações, sistemas lineares, interpolação, ajuste de curvas, derivação, integração, equações diferenciais e autovalores. Cada aula tem teoria com demonstrações, exemplos resolvidos, erros comuns, resumo, questões em três níveis com **gabarito comentado** e um código em Python que confere as contas e gera as figuras.

## Parte 1 – Erros

| Aula | Assunto | Publicação |
|---|---|---|
| 1 | [Erros e aritmética de ponto flutuante](aula-01-erros-ponto-flutuante) | disponível |
| 2 | Condicionamento e estabilidade | prevista para 03/01/2027, 20h |

## Parte 2 – Equações e sistemas lineares

| Aula | Assunto | Publicação |
|---|---|---|
| 3 | Zeros de funções: bissecção e ponto fixo | prevista para 05/01/2027, 20h |
| 4 | Zeros de funções: Newton e secante | prevista para 07/01/2027, 20h |
| 5 | Sistemas lineares: eliminação de Gauss e pivoteamento | prevista para 09/01/2027, 20h |
| 6 | Fatorações LU e de Cholesky | prevista para 11/01/2027, 20h |
| 7 | Normas e métodos iterativos: Jacobi e Gauss-Seidel | prevista para 13/01/2027, 20h |

## Parte 3 – Aproximação de funções

| Aula | Assunto | Publicação |
|---|---|---|
| 8 | Interpolação polinomial | prevista para 15/01/2027, 20h |
| 9 | Splines cúbicos | prevista para 17/01/2027, 20h |
| 10 | Ajuste de curvas por mínimos quadrados | prevista para 19/01/2027, 20h |

## Parte 4 – Derivação, integração e equações diferenciais

| Aula | Assunto | Publicação |
|---|---|---|
| 11 | Derivação numérica e extrapolação | prevista para 21/01/2027, 20h |
| 12 | Integração numérica: trapézio e Simpson | prevista para 23/01/2027, 20h |
| 13 | Integração numérica: Romberg e quadratura de Gauss | prevista para 25/01/2027, 20h |
| 14 | Equações diferenciais: método de Euler | prevista para 27/01/2027, 20h |
| 15 | Equações diferenciais: Runge-Kutta e rigidez | prevista para 29/01/2027, 20h |

## Parte 5 – Autovalores

| Aula | Assunto | Publicação |
|---|---|---|
| 16 | Autovalores: método da potência e algoritmo QR | prevista para 31/01/2027, 20h |

## Como estudar

1. Leia a teoria com lápis e papel e refaça as contas sem olhar.
2. Refaça os exemplos.
3. Resolva as questões e só depois abra o **Gabarito comentado**, no fim da aula.

As fórmulas aparecem formatadas na página do GitHub, no navegador.

## Como rodar os códigos

Com Python 3.9 ou mais novo, instale as bibliotecas uma única vez e rode a aula desejada:

```
pip install -r requirements.txt
python aula-01-erros-ponto-flutuante/aula01.py
```

O programa para com um aviso se algum resultado não coincidir com o do texto. As demonstrações não são conferidas pelo código.

## Material de referência

O roteiro dos temas segue dois cursos abertos, bons para quem quer se aprofundar (em inglês):

- MIT OpenCourseWare, [18.330 Introduction to Numerical Analysis](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/);
- Harvard, [AM205 Advanced Scientific Computing: Numerical Methods](https://pkarnakov.com/am205/).

Os textos, as figuras, os exemplos e as questões deste repositório são originais e escritos em português: não são uma tradução literal desses cursos.
