# Aula 1 – Erros e aritmética de ponto flutuante

**Conteúdo:** fontes de erro, erro absoluto e relativo, base 2, números de ponto flutuante, arredondamento, cancelamento e o conflito entre truncamento e arredondamento.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- distinguir erro de truncamento e erro de arredondamento;
- calcular erros absolutos e relativos e contar algarismos corretos;
- explicar por que $`0{,}1+0{,}2`$ não dá exatamente $`0{,}3`$ no computador;
- reconhecer uma subtração perigosa e reescrever a conta;
- escolher um passo adequado para uma derivada numérica.

**Por que isso importa.** Digite `0.1 + 0.2` em Python. A resposta é `0.30000000000000004`. Não é defeito: é o modo como quase todos os computadores guardam números. Na maioria das vezes, o erro é inofensivo. Em algumas contas, ele cresce até destruir o resultado. Esta aula ensina a reconhecer essas contas.

## 1. De onde vêm os erros

Entre um problema real e o número na tela, há quatro fontes de erro:

1. **Modelo.** A equação simplifica a realidade: despreza o atrito, por exemplo.
2. **Dados.** Toda medida tem incerteza.
3. **Truncamento.** Trocamos um processo infinito por um finito: uma série por alguns termos, uma derivada por um quociente.
4. **Arredondamento.** O computador guarda um número limitado de algarismos.

O Cálculo Numérico cuida das duas últimas. Mas as duas primeiras dizem **quanta** precisão vale a pena buscar: não adianta calcular com 15 algarismos se o dado foi medido com 3.

## 2. Medir o erro

### Definição

Seja $`\tilde x`$ uma aproximação de $`x`$.

- **Erro absoluto:** $`|\tilde x-x|`$.
- **Erro relativo:** $`\frac{|\tilde x-x|}{|x|}`$, para $`x\ne0`$.

Errar 1 cm ao medir uma mesa é aceitável. Ao medir um parafuso, não. O erro relativo capta essa diferença, e é ele que diz quantos algarismos estão corretos.

### Regra dos algarismos

Dizemos que $`\tilde x`$ aproxima $`x`$ com $`p`$ **algarismos significativos corretos** se $`p`$ é o maior inteiro com

```math
\frac{|\tilde x-x|}{|x|}\le 5\cdot10^{-p}.
```

Exemplo: um erro relativo de $`0{,}0004=4\cdot10^{-4}`$ corresponde a 4 algarismos corretos. Os zeros à esquerda não contam: $`0{,}00512`$ tem 3 algarismos significativos.

**Casas decimais** medem erro absoluto. **Algarismos significativos** medem erro relativo.

## 3. Por que 0,1 não cabe no computador

O computador escreve os números na base 2. Assim como $`0{,}375=\frac3{10}+\frac7{10^2}+\frac5{10^3}`$,

```math
(0{,}011)_2=\frac02+\frac1{2^2}+\frac1{2^3}=0{,}375.
```

Para converter uma parte fracionária, multiplique por 2 repetidamente: a parte inteira de cada resultado é o próximo algarismo. Com $`0{,}1`$:

| Conta | Algarismo | Sobra |
|---|---|---|
| $`0{,}1\cdot2=0{,}2`$ | 0 | 0,2 |
| $`0{,}2\cdot2=0{,}4`$ | 0 | 0,4 |
| $`0{,}4\cdot2=0{,}8`$ | 0 | 0,8 |
| $`0{,}8\cdot2=1{,}6`$ | 1 | 0,6 |
| $`0{,}6\cdot2=1{,}2`$ | 1 | 0,2 |

A sobra voltou a ser $`0{,}2`$, e tudo se repete: $`0{,}1=(0{,}0\,0011\,0011\,0011\dots)_2`$. É uma dízima periódica, como $`\frac13`$ na base 10.

### Proposição 1

*Uma fração irredutível $`\frac ab`$ tem escrita finita na base 2 se, e somente se, $`b`$ é potência de 2.*

**Demonstração.** Se $`b=2^k`$, então $`\frac a{2^k}`$ é o inteiro $`a`$, escrito na base 2, com a vírgula deslocada $`k`$ casas: escrita finita. Se a escrita tem $`k`$ casas depois da vírgula, então $`2^k\cdot\frac ab`$ é inteiro, isto é, $`b`$ divide $`2^ka`$. Como $`a`$ e $`b`$ não têm fator comum, $`b`$ divide $`2^k`$, e é potência de 2. $`\blacksquare`$

Assim, $`0{,}5`$, $`0{,}25`$ e $`0{,}375=\frac38`$ são exatos. Já $`0{,}1`$, $`0{,}2`$ e $`0{,}3`$ são arredondados antes de qualquer conta.

## 4. Ponto flutuante

É a notação científica na base 2. Um **número de ponto flutuante** normalizado tem a forma

```math
x=\pm(1{,}b_1b_2\dots b_{t})_2\cdot2^{E},\qquad E_{\min}\le E\le E_{\max}.
```

Há um número fixo $`t`$ de algarismos depois da vírgula. O algarismo antes dela é sempre 1 e não precisa ser guardado.

O formato usual, a **precisão dupla** (`float` em Python), usa 64 bits: 1 para o sinal, 11 para o expoente e $`t=52`$ para os algarismos. Os expoentes vão de $`-1022`$ a $`1023`$, e os valores, de cerca de $`10^{-308}`$ a $`10^{308}`$. A **precisão simples** usa 32 bits, com $`t=23`$.

### Um sistema em miniatura

Com $`t=2`$ e $`E`$ de $`-1`$ a $`2`$, os positivos são só 16: $`\{1;\;1{,}25;\;1{,}5;\;1{,}75\}`$ vezes $`\frac12`$, $`1`$, $`2`$ ou $`4`$.

![Todos os números positivos do sistema em miniatura](figura-1.png)

Três fatos visíveis na figura valem em qualquer formato:

- os números **não** estão igualmente espaçados: a distância dobra a cada potência de 2;
- o espaçamento **relativo** é quase constante;
- há um maior número. Uma conta que o ultrapasse dá `inf` (*overflow*).

### Epsilon da máquina

O **epsilon da máquina** é a distância entre 1 e o próximo número: $`\varepsilon_m=2^{-t}`$. Na precisão dupla, $`\varepsilon_m=2^{-52}\approx2{,}2\cdot10^{-16}`$. A metade dele,

```math
u=\frac{\varepsilon_m}2=2^{-53}\approx1{,}1\cdot10^{-16},
```

é a **unidade de arredondamento**. (Alguns autores chamam $`u`$ de epsilon da máquina. Confira a convenção do livro.)

### Teorema 1

*Seja $`\mathrm{fl}(x)`$ o número de ponto flutuante mais próximo de $`x\neq0`$, com $`|x|`$ na faixa dos números normalizados. Então*

```math
\mathrm{fl}(x)=x(1+\delta),\qquad\text{com }|\delta|\le u.
```

**Demonstração.** Basta $`x>0`$. Escreva $`2^E\le x<2^{E+1}`$. Nesse intervalo, os números do sistema têm espaçamento $`2^{E}\cdot2^{-t}=2^E\varepsilon_m`$. O mais próximo de $`x`$ está, no máximo, à metade dessa distância: $`|\mathrm{fl}(x)-x|\le2^E u`$. Dividindo por $`x\ge2^E`$, o erro relativo é no máximo $`u`$. $`\blacksquare`$

O padrão IEEE 754, seguido por praticamente todos os computadores, garante o mesmo para as operações: o resultado de cada soma, subtração, multiplicação, divisão e raiz é o valor exato **arredondado uma vez**,

```math
\mathrm{fl}(x\circ y)=(x\circ y)(1+\delta),\qquad|\delta|\le u. \qquad (1)
```

**Leitura.** Cada operação isolada tem quase 16 algarismos corretos. Se o resultado final é ruim, a culpa é da **sequência** de contas, e muitas vezes dá para trocá-la.

## 5. Cancelamento

Subtraia, com 6 algarismos: $`1{,}23457-1{,}23421=0{,}00036`$. Os dados tinham 6 algarismos, e o resultado, 2. Os quatro primeiros eram iguais e sumiram. Os que sobraram são justamente os contaminados pelo arredondamento.

### Proposição 2

*Sejam $`\tilde x=x(1+\delta_1)`$ e $`\tilde y=y(1+\delta_2)`$, com $`|\delta_1|,|\delta_2|\le\delta`$ e $`x\ne y`$. Então*

```math
\frac{|(\tilde x-\tilde y)-(x-y)|}{|x-y|}\le\delta\cdot\frac{|x|+|y|}{|x-y|}.
```

**Demonstração.** O numerador é $`|x\delta_1-y\delta_2|\le\delta(|x|+|y|)`$. $`\blacksquare`$

A fração $`\frac{|x|+|y|}{|x-y|}`$ é um **amplificador**. Se $`x`$ e $`y`$ têm o mesmo sinal e são quase iguais, ela é enorme. É o **cancelamento catastrófico**. Se têm sinais contrários, ela vale 1: somar números de mesmo sinal é seguro.

Note: a subtração em si é feita com perfeição. Ela apenas **revela** erros que já estavam nos dados.

### Como evitar

Reescreva a expressão para que a subtração suma.

| Perigosa | Quando | Equivalente segura |
|---|---|---|
| $`\sqrt{x+1}-\sqrt x`$ | $`x`$ grande | $`\frac1{\sqrt{x+1}+\sqrt x}`$ |
| $`1-\cos x`$ | $`x\approx0`$ | $`2\,\mathrm{sen}^2\frac x2`$ |
| $`e^x-1`$ | $`x\approx0`$ | função `expm1(x)` |
| $`\ln(1+x)`$ | $`x\approx0`$ | função `log1p(x)` |

![A mesma função calculada de dois modos](figura-2.png)

**Equação do 2º grau.** Em $`ax^2+bx+c=0`$, com $`b^2`$ muito maior que $`4ac`$, temos $`\sqrt\Delta\approx|b|`$, e uma das raízes de Bhaskara subtrai números quase iguais. A receita segura: calcule primeiro a raiz em que os sinais **somam**, e obtenha a outra pelo produto das raízes, $`x_1x_2=\frac ca`$:

```math
q=-\frac{b+\mathrm{sinal}(b)\sqrt\Delta}2,\qquad x_1=\frac qa,\qquad x_2=\frac cq.
```

## 6. O melhor passo de uma derivada

A definição de derivada sugere a aproximação

```math
f'(x)\approx D(h)=\frac{f(x+h)-f(x)}h.
```

Parece que quanto menor $`h`$, melhor. Não é.

**Truncamento.** Pela fórmula de Taylor, $`f(x+h)=f(x)+hf'(x)+\frac{h^2}2f''(\xi)`$. Logo, $`D(h)-f'(x)=\frac h2f''(\xi)`$: se $`|f''|\le M`$ perto de $`x`$, esse erro é no máximo $`\frac{Mh}2`$ e **diminui** com $`h`$.

**Arredondamento.** Cada valor de $`f`$ traz um erro de até cerca de $`u\,|f(x)|`$. No numerador, há até $`2u|f(x)|`$, e a divisão por $`h`$ o transforma em $`\frac{2u|f(x)|}h`$, que **cresce** quando $`h`$ diminui. É cancelamento.

### Teorema 2

*O limite de erro $`e(h)=\frac{Mh}2+\frac{2uF}h`$, com $`F=|f(x)|>0`$ e $`M>0`$, é mínimo em*

```math
h^*=2\sqrt{\frac{uF}M},\qquad\text{e}\qquad e(h^*)=2\sqrt{uFM}.
```

**Demonstração.** Pela desigualdade entre as médias, $`e(h)\ge2\sqrt{\frac{Mh}2\cdot\frac{2uF}h}=2\sqrt{uFM}`$, com igualdade quando as parcelas são iguais: $`\frac{Mh}2=\frac{2uF}h`$, ou $`h^2=\frac{4uF}M`$. $`\blacksquare`$

Se $`F`$ e $`M`$ são da ordem de 1, então $`h^*\approx2\cdot10^{-8}`$, e o melhor erro também é da ordem de $`10^{-8}`$. Perde-se **metade** dos algarismos. Na Aula 11, veremos fórmulas melhores.

![Erro da derivada de exp(x) em x = 1, conforme o passo](figura-3.png)

O gráfico em V é a marca do Cálculo Numérico: truncamento de um lado, arredondamento do outro, e o ponto de equilíbrio no meio.

## 7. Somas longas

A soma de ponto flutuante é comutativa, mas **não é associativa**: a ordem muda o resultado. Aplicando (1) a cada uma das $`n-1`$ somas, e desprezando produtos de $`\delta`$, mostra-se que

```math
|\tilde S-S|\le(n-1)\,u\sum_{i=1}^n|x_i|,\qquad\text{aproximadamente.}
```

Dois recados: com parcelas de mesmo sinal, o erro relativo é pequeno, no máximo cerca de $`(n-1)u`$. E convém somar **das menores para as maiores**, para que as pequenas se acumulem antes de encontrar uma grande (Exemplo 9).

## 8. Exemplos resolvidos

**Exemplo 1 (erros).** Compare $`\frac{22}7`$ e $`\frac{355}{113}`$ como aproximações de $`\pi`$.

$`\left|\frac{22}7-\pi\right|\approx1{,}26\cdot10^{-3}`$, e o erro relativo é $`4{,}0\cdot10^{-4}`$: 4 algarismos pela regra. Para $`\frac{355}{113}`$, os erros são $`2{,}7\cdot10^{-7}`$ e $`8{,}5\cdot10^{-8}`$: 7 algarismos.

Observe: $`\frac{22}7=3{,}1428\dots`$ só coincide com $`\pi=3{,}1415\dots`$ nos três primeiros algarismos. A regra mede o tamanho do erro, e não a coincidência dos símbolos. Arredondados para 3 algarismos, ambos dão $`3{,}14`$.

**Exemplo 2 (conversão).** Escreva $`13{,}625`$ na base 2 e na forma normalizada.

$`13=8+4+1=(1101)_2`$ e $`0{,}625=\frac12+\frac18=(0{,}101)_2`$. Logo, $`13{,}625=(1101{,}101)_2=(1{,}101101)_2\cdot2^3`$. É exato na precisão dupla.

**Exemplo 3 (miniatura).** No sistema da Seção 4, calcule $`\mathrm{fl}(2{,}6)`$ e o resultado de $`2+0{,}2`$.

Entre 2 e 4, os números são $`2;\;2{,}5;\;3;\;3{,}5`$. Assim, $`\mathrm{fl}(2{,}6)=2{,}5`$, com erro relativo $`\approx3{,}8\%`$, menor que $`u=12{,}5\%`$. E $`2+0{,}2=2{,}2`$ é arredondado para 2: a parcela **sumiu**. No computador ocorre o mesmo: $`10^{16}+1`$ resulta em $`10^{16}`$.

**Exemplo 4 (comparar números).** O teste `0.1 + 0.2 == 0.3` dá falso. Como comparar?

Com uma tolerância relativa: $`|a-b|\le\tau\max(|a|,|b|)`$, por exemplo com $`\tau=10^{-9}`$. Em Python, `math.isclose(a, b)` faz isso.

**Exemplo 5 (Bhaskara).** Resolva $`x^2-10^8x+1=0`$ em precisão dupla.

As raízes são $`\approx10^8`$ e $`\approx10^{-8}`$. A fórmula usual dá, para a menor, $`7{,}45\cdot10^{-9}`$: erro de 25%. Pela receita, $`q=\frac{10^8+\sqrt\Delta}2\approx10^8`$ e $`x_2=\frac1q=10^{-8}`$, com todos os algarismos corretos.

**Exemplo 6 (raízes próximas).** Calcule $`\sqrt{x+1}-\sqrt x`$ para $`x=10^{12}`$.

A conta direta dá $`5{,}00003807\cdot10^{-7}`$. A forma segura dá $`\frac1{\sqrt{x+1}+\sqrt x}\approx5{,}00000000\cdot10^{-7}`$. A primeira tem só 5 algarismos corretos.

**Exemplo 7 (cosseno).** Quanto vale $`\frac{1-\cos x}{x^2}`$ em $`x=10^{-8}`$?

O limite é $`\frac12`$. A conta direta dá **0**: $`\cos x\approx1-5\cdot10^{-17}`$ é arredondado para 1. Com $`\frac{2\,\mathrm{sen}^2(x/2)}{x^2}`$, obtém-se $`0{,}5`$. É a situação da Figura 2.

**Exemplo 8 (série que falha).** Calcule $`e^{-20}`$ pela série $`\sum\frac{(-20)^k}{k!}`$.

O valor correto é $`2{,}06\cdot10^{-9}`$. A série, somada até os termos ficarem desprezíveis, dá um número sem **nenhum** algarismo correto (rode o código para vê-lo). O motivo: os termos chegam a $`4{,}3\cdot10^7`$ e se cancelam até sobrar $`10^{-9}`$. O remédio é calcular $`e^{20}`$, com termos todos positivos, e inverter.

**Exemplo 9 (ordem da soma).** Some $`1+\frac12+\frac13+\dots+\frac1{10^6}`$ em precisão simples, nas duas ordens.

O valor é $`14{,}392727`$. Do maior para o menor termo, obtém-se $`14{,}357`$. Do menor para o maior, $`14{,}3927`$. Na primeira ordem, as últimas parcelas, da ordem de $`10^{-6}`$, encontram uma soma próxima de 14, na qual o espaçamento é quase $`10^{-6}`$, e são muito mal arredondadas.

**Exemplo 10 (um erro com consequências).** Em 25 de fevereiro de 1991, em Dhahran, na Arábia Saudita, uma bateria antimísseis Patriot não interceptou um míssil, que matou 28 militares. [O relatório oficial](https://www.gao.gov/assets/imtec-92-26.pdf) apontou uma conta do programa. O relógio contava décimos de segundo, e o tempo era multiplicado por $`0{,}1`$ cortado em 24 bits. Estime o erro no relógio após 100 horas.

Com 23 algarismos depois da vírgula, o corte de $`0{,}1=(0{,}000110011\dots)_2`$ produz um erro de cerca de $`9{,}5\cdot10^{-8}`$. Em 100 horas, há $`100\cdot3600\cdot10=3{,}6\cdot10^6`$ décimos de segundo. O erro acumulado é $`3{,}6\cdot10^6\cdot9{,}5\cdot10^{-8}\approx0{,}34`$ s. Um míssil a cerca de 1,7 km/s percorre, nesse tempo, mais de 500 m. Um erro minúsculo, **repetido sempre no mesmo sentido**, deixa de ser minúsculo.

## 9. Erros comuns

- **Testar igualdade entre números calculados** com `==`. Use uma tolerância.
- **Achar que passo menor é sempre melhor.** Veja a Figura 3.
- **Subtrair números quase iguais** sem procurar uma forma equivalente.
- **Usar só o erro absoluto.** Errar $`10^{-3}`$ em um valor de $`10^{-5}`$ é errar tudo.
- **Informar algarismos demais.** Os 16 algarismos da tela não são todos corretos.
- **Confundir $`\varepsilon_m`$ com o menor número positivo.** O primeiro vale $`\approx10^{-16}`$. O segundo é menor que $`10^{-307}`$.
- **Contar em passos de 0,1.** Use um contador inteiro $`k`$ e calcule $`\frac k{10}`$.

## 10. Resumo

- Truncamento vem do método. Arredondamento vem da máquina.
- Erro relativo até $`5\cdot10^{-p}`$ equivale a $`p`$ algarismos corretos.
- Só frações com denominador potência de 2 são exatas na base 2.
- $`\mathrm{fl}(x\circ y)=(x\circ y)(1+\delta)`$, com $`|\delta|\le u\approx1{,}1\cdot10^{-16}`$.
- Subtrair números próximos amplifica erros. Reescreva a expressão.
- Na derivada por $`\frac{f(x+h)-f(x)}h`$, o passo ideal é da ordem de $`\sqrt u\approx10^{-8}`$.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) todo erro numérico vem de um erro de programação;  
   (b) $`0{,}75`$ é representado com exatidão na base 2;  
   (c) na precisão dupla, a distância entre um número e o seguinte é sempre $`2^{-52}`$;  
   (d) $`(a+b)+c=a+(b+c)`$ vale em ponto flutuante;  
   (e) a subtração de dois números próximos é uma operação mal executada pelo computador.
2. Calcule os erros absoluto e relativo de $`\tilde x=0{,}005`$ para $`x=0{,}00512`$ e de $`\tilde y=2\,500\,100`$ para $`y=2\,500\,000`$. Qual é a melhor aproximação?
3. Escreva na base 2: (a) $`0{,}6875`$; (b) $`19{,}25`$; (c) $`\frac13`$.
4. No sistema em miniatura da Seção 4, calcule $`\mathrm{fl}(5{,}4)`$, o menor e o maior números positivos e o resultado de $`(4+0{,}4)+0{,}4`$. Compare o último com $`4+(0{,}4+0{,}4)`$, sabendo que cada soma é arredondada e que $`0{,}4+0{,}4`$ resulta em $`0{,}75`$.

**Nível 2: aplicação**

5. Reescreva para evitar cancelamento: (a) $`\sqrt{x^2+1}-x`$, com $`x`$ grande; (b) $`\ln(x+1)-\ln x`$, com $`x`$ grande; (c) $`\frac{1-\cos x}{\mathrm{sen}\,x}`$, com $`x\approx0`$.
6. Resolva $`x^2-80x+1=0`$ arredondando **cada resultado intermediário** para 4 algarismos significativos, pela fórmula usual e pela receita da Seção 5. A menor raiz exata é $`0{,}0125020\dots`$ Compare.
7. A **diferença centrada** $`\frac{f(x+h)-f(x-h)}{2h}`$ tem erro de truncamento até $`\frac{Mh^2}6`$, com $`M`$ limite de $`|f'''|`$, e erro de arredondamento até $`\frac{uF}h`$. Ache o passo que minimiza a soma dos dois e avalie-o para $`F=M=1`$. Compare com o Teorema 2.
8. O programa abaixo nunca termina. Explique e corrija.

   ```python
   x = 0
   while x != 1:
       x = x + 0.1
   ```
9. Em precisão dupla, quanto dá $`(10^{16}+1)-10^{16}`$? E $`(10^{16}-10^{16})+1`$? Explique pelo espaçamento dos números perto de $`10^{16}`$. Use $`2^{53}\approx9{,}007\cdot10^{15}`$.

**Nível 3: demonstração**

10. O produto $`x_1x_2\cdots x_n`$ de números de ponto flutuante é calculado com $`n-1`$ multiplicações. Prove que o erro relativo é no máximo $`(1+u)^{n-1}-1`$ (sem *overflow* nem *underflow*). Por que multiplicar é mais seguro do que somar números de sinais variados?
11. Prove que, se $`x`$ e $`y`$ são números de ponto flutuante normalizados com $`y\le x\le2y`$, então $`x-y`$ é representado com exatidão (suponha que não há *underflow*). *Sugestão:* todo número de $`[2^E,2^{E+1})`$ é múltiplo inteiro de $`q=2^{E-t}`$.
12. Na série de $`e^{-x}`$, com $`x`$ inteiro positivo, o maior termo em módulo é $`\frac{x^x}{x!}`$. Use a fórmula de Stirling, $`x!\approx\sqrt{2\pi x}\,\left(\frac xe\right)^x`$, para mostrar que o erro relativo causado só pelo arredondamento desse termo pode chegar a cerca de $`\frac{u\,e^{2x}}{\sqrt{2\pi x}}`$. Avalie em $`x=20`$ e explique o Exemplo 8.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: truncamento e arredondamento existem em programas corretos. (b) Verdadeira: $`\frac34`$, denominador potência de 2. (c) Falsa: isso vale só entre 1 e 2. Em $`[2^E,2^{E+1})`$, a distância é $`2^{E-52}`$. (d) Falsa: veja a Questão 9. (e) Falsa: a operação tem erro relativo até $`u`$. O problema são os erros já presentes nos dados.
2. Para $`x`$: $`1{,}2\cdot10^{-4}`$ e $`\frac{0{,}00012}{0{,}00512}\approx2{,}3\%`$. Para $`y`$: $`100`$ e $`0{,}004\%`$. A segunda é melhor, apesar do erro absoluto quase um milhão de vezes maior.
3. (a) $`\frac12+\frac18+\frac1{16}`$: $`(0{,}1011)_2`$. (b) $`16+2+1+\frac14`$: $`(10011{,}01)_2`$. (c) $`\frac13\cdot2=\frac23`$ (algarismo 0), $`\frac23\cdot2=\frac43`$ (algarismo 1, sobra $`\frac13`$), e repete: $`(0{,}010101\dots)_2`$.
4. Entre 4 e 8, o espaçamento é 1: $`\mathrm{fl}(5{,}4)=5`$. O menor é $`0{,}5`$, e o maior é 7. Em $`(4+0{,}4)+0{,}4`$, a primeira soma, $`4{,}4`$, vai para 4, e a segunda também: resultado 4. Na outra ordem, $`4+0{,}75=4{,}75`$ vai para 5. O exato é $`4{,}8`$: juntar antes as parcelas pequenas foi melhor.
5. (a) $`\frac1{\sqrt{x^2+1}+x}`$. (b) $`\ln\left(1+\frac1x\right)`$, calculado com `log1p(1/x)`. (c) $`\frac{2\,\mathrm{sen}^2(x/2)}{2\,\mathrm{sen}(x/2)\cos(x/2)}=\mathrm{tg}\,\frac x2`$.
6. $`\Delta=6396`$ e $`\sqrt\Delta\approx79{,}97`$. Pela fórmula: $`\frac{80-79{,}97}2=0{,}015`$, com erro de 20%. Pela receita: $`80+79{,}97`$ vai para $`160{,}0`$, $`q=80{,}00`$ e $`x_2=\frac1{80{,}00}=0{,}0125`$, com erro de $`0{,}02\%`$.
7. $`e(h)=\frac{Mh^2}6+\frac{uF}h`$. De $`e'(h)=\frac{Mh}3-\frac{uF}{h^2}=0`$, vem $`h=\sqrt[3]{\frac{3uF}M}`$. Com $`F=M=1`$, $`h\approx6{,}9\cdot10^{-6}`$ e $`e\approx2{,}4\cdot10^{-11}`$. O passo é **maior** que o da outra fórmula, e o erro, cerca de mil vezes menor.
8. A soma de dez parcelas $`0{,}1`$ arredondadas dá $`0{,}9999999999999999`$, e não 1. O teste `x != 1` nunca falha. Correção: `for k in range(11): x = k / 10`.
9. $`0`$ e $`1`$. Para $`2^{53}\le x<2^{54}`$, o espaçamento é 2, e $`10^{16}`$ está nessa faixa. Por isso, $`10^{16}+1`$ fica no meio de dois números e é arredondado para o par, $`10^{16}`$. Na outra ordem, não há perda.
10. Cada multiplicação introduz um fator $`1+\delta_i`$, com $`|\delta_i|\le u`$. O resultado é $`x_1\cdots x_n\prod_{i=1}^{n-1}(1+\delta_i)`$. O produto dos fatores está entre $`(1-u)^{n-1}`$ e $`(1+u)^{n-1}`$, e sua distância a 1 é no máximo $`(1+u)^{n-1}-1`$, porque $`1-(1-u)^{m}\le mu\le(1+u)^m-1`$. O limite não depende dos valores $`x_i`$. Na soma, ele depende da razão entre $`\sum|x_i|`$ e $`|\sum x_i|`$, que pode ser enorme.
11. Seja $`y\in[2^E,2^{E+1})`$ e $`q=2^{E-t}`$. Então $`y`$ é múltiplo inteiro de $`q`$, e $`x\ge y`$ também, porque o seu espaçamento é $`q`$ ou um múltiplo de $`q`$. Logo, $`x-y=mq`$, com $`m`$ inteiro. Além disso, $`0\le x-y\le y<2^{E+1}=2^{t+1}q`$, e $`m<2^{t+1}`$. Um inteiro menor que $`2^{t+1}`$ tem no máximo $`t+1`$ algarismos binários, e cabe no formato.
12. Por Stirling, $`\frac{x^x}{x!}\approx\frac{e^x}{\sqrt{2\pi x}}`$. O arredondamento desse termo causa erro absoluto de até $`u\frac{e^x}{\sqrt{2\pi x}}`$. Dividindo por $`e^{-x}`$, sai a fórmula. Em $`x=20`$: $`1{,}1\cdot10^{-16}\cdot\frac{2{,}35\cdot10^{17}}{11{,}2}\approx2{,}3`$, isto é, erro de até 230% só com um termo. Nenhum algarismo está garantido.

</details>

## No computador

[`aula01.py`](aula01.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Início](../README.md)
