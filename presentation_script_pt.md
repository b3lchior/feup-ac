# Guião da apresentação: NHL Season Predictions (G51)

15 minutos, slides 1 a 24 de `slides.pptx`. Os slides 25 a 33 são anexos, só para perguntas.

| Parte | Slides | Tempo | Termina aos |
|---|---|---|---|
| Introdução | 1-4 | 2:00 | 2:00 |
| Tarefa A, classificação final | 5-10 | 3:50 | 5:50 |
| Tarefa B, trocas de treinador | 11-16 | 3:50 | 9:40 |
| Tarefa C, minutos de penalização | 17-22 | 3:50 | 13:30 |
| Previsões para 2010, as três tarefas | 23 | 0:30 | 14:00 |
| Conclusão | 24 | 1:00 | 15:00 |

Como usar:

- O tempo em cada título é quando o slide começa e acaba.
- O texto em *itálico* são ações, não é para dizer.
- As frases entre [parênteses retos] podem ser saltadas se estiverem atrasados.
- Os números estão arredondados para a fala. Os slides têm os valores exatos.

---

## Introdução (0:00 - 2:00)

### Slide 1 · Capa (0:00 - 0:15)

Olá, somos o grupo G51: João Belchior, Rodrigo Leite e Tomás Esteves. O nosso projeto prevê três coisas sobre uma época da NHL antes de ela começar.

### Slide 2 · A NHL (0:15 - 0:50)

A NHL é a liga norte-americana de hóquei no gelo. As equipas jogam uma época regular dentro de conferências, e as melhores de cada uma vão aos playoffs.

Temos cem anos de dados e três perguntas: a classificação final de cada conferência, que equipas vão trocar de treinador durante a época, e quantos minutos de penalização vai ter cada jogador. Respondemos na véspera do primeiro jogo, sem dados externos.

### Slide 3 · Dados limpos, e porquê 1985 (0:50 - 1:20)

Os dados estão limpos. Os missing values têm uma razão e os outliers são reais, por isso não eliminámos nenhuma linha.

O que muda é a liga. *Apontar para os gráficos de cima.* As linhas laranja são as médias antes e depois de 1985. A partir daí, as equipas estão mais equilibradas e há menos trocas de treinador. Por isso, testamos todos os modelos a partir dessa época.

### Slide 4 · O que influencia os três targets (1:20 - 2:00)

Nos três targets, o que mais conta é o passado.

A classificação de uma equipa segue a época anterior, com uma correlação de 0,6. Mas as equipas tendem a voltar ao meio da tabela, por isso só esperamos um pequeno ganho.

Nos treinadores, o fator mais forte é o próprio currículo. Quem já ganhou um prémio é substituído em 8% das épocas, os outros em 20%.

Nos minutos de penalização, é o passado do próprio jogador, com uma correlação de 0,72.

---

## Tarefa A: classificação final (2:00 - 5:50)

### Slide 5 · Definição do problema (2:00 - 2:40)

Tarefa A: em que lugar vai ficar cada equipa na sua conferência? Os erros grandes custam mais. Terceiro em vez de quarto não faz mal, primeiro em vez de décimo segundo já faz.

Não prevemos o rank diretamente, porque as conferências têm entre 8 e 15 equipas. Prevemos a percentagem de pontos e depois ordenamos as equipas. A métrica é a correlação de Spearman entre o rank previsto e o real. A nossa baseline, B0, é simplesmente o rank da época anterior, e já chega a 0,53.

### Slide 6 · Integração e target (2:40 - 3:15)

Ligámos pessoas, equipas e franchises entre as tabelas, e todas as ligações bateram certo. Fizemos isto duas vezes, em pandas e em SQL, com resultados iguais.

Usamos só épocas da NHL a partir de 1974. A coluna rank dos dados era afinal o rank da divisão, por isso reconstruímos o rank da conferência. [Desempatamos como a NHL: vitórias, confronto direto e diferença de golos.]

### Slide 7 · Features (3:15 - 4:00)

Cada feature usa só o que se sabe na véspera da época: os resultados passados da equipa, o plantel inicial, o treinador e a franchise. Uma vem do conhecimento do hóquei: a sorte, ou seja, os pontos que os golos não explicam.

Para testar o leakage, substituímos por ruído tudo o que foi medido em 2009. Nenhuma feature de 2009 mudou, portanto não há leakage.

Também removemos features redundantes. Os missing values têm significado: por exemplo, uma franchise nova não tem época anterior. Por isso usamos flags, e a imputation é feita só dentro dos dados de treino.

### Slide 8 · Experimental setup (4:00 - 4:40)

Este é o setup das três tarefas. *Apontar para o diagrama.* Cada linha prevê uma época, o quadrado preto, só com as épocas anteriores. Um random split treinaria com o futuro. Os quadrados claros são as últimas seis épocas de treino, e escolhem os hyperparameters.

Fazemos as escolhas de 1985 a 1999, e depois verificamos de 2000 a 2009, o hold-out.

Aqui comparamos dez algoritmos de cinco famílias, com regression e classification, e testamos as diferenças estatisticamente.

### Slide 9 · Resultados (4:40 - 5:15)

*Apontar para o gráfico da esquerda.* Cada ponto é o ganho face à baseline, e a linha é a incerteza. O Ridge é o melhor: 0,55 contra 0,53. Mas todas as linhas passam pelo zero, por isso nenhum modelo é significativamente melhor.

A segunda baseline, B2, também põe as franchises novas em último. Fica quase igual ao Ridge, sem modelo nenhum. Ou seja, a maior parte do ganho vem daí.

### Slide 10 · Verificação no hold-out (5:15 - 5:50)

Depois tentámos melhorar. O azul é o development, o laranja é o hold-out. A nossa melhor versão, o último par de barras, usa feature selection. Chegou a 0,59 no development, mas só a 0,51 no hold-out, abaixo da baseline. Fez overfitting às poucas épocas que escolheram as features.

Por isso, ficamos com o Ridge simples. Aprendeu que cerca de metade do nível de uma equipa passa para a época seguinte.

---

## Tarefa B: trocas de treinador (5:50 - 9:40)

### Slide 11 · Definição do problema (5:50 - 6:35)

Tarefa B: que equipas vão trocar de treinador durante a época? Os dois erros são diferentes. Um falso alarme pode prejudicar a reputação de um treinador, e uma falha deixa uma troca por assinalar. Por isso, isto é uma lista de risco, não uma decisão.

Assinalamos quatro equipas por época, tantas como as trocas de uma época média. Só 17% dos casos são positivos, por isso usamos a PR-AUC, que olha para o topo da lista. As regras a bater são a B0, as piores equipas da época anterior, e a B1, os treinadores com o pior currículo.

### Slide 12 · Preparação dos dados (6:35 - 7:10)

Só contamos uma troca quando os outros treinadores fazem mais de dez jogos. Isso dá 144 trocas. As features novas descrevem o treinador: tempo na equipa, vitórias na carreira, prémios e idade.

*Apontar para o gráfico da esquerda.* Com cerca de cinco épocas de treino, o modelo fica claramente acima da baseline. A partir daí, as diferenças estão dentro da incerteza, por isso treinamos com todas as épocas anteriores.

### Slide 13 · Preparação dentro dos folds (7:10 - 7:45)

Testámos cada passo da preparação dentro dos folds. À direita do zero é melhor do que a opção simples.

Tratar os missing values e os outliers não faz diferença significativa. No class imbalance, o SMOTE-NC é o que ganha mais. Cria trocas sintéticas, só nos dados de treino. Na feature selection, um filter mantém o resultado com cerca de dez features, mas o wrapper faz overfitting. [As melhores opções entram na grid de todos os algoritmos.]

### Slide 14 · Experimental setup (7:45 - 8:05)

O setup é igual ao da tarefa A, agora com oito algoritmos. Testamos também uma segunda estratégia: em vez de fixar um algoritmo, escolhemos em cada época o que tem os melhores resultados até aí.

### Slide 15 · Resultados nas épocas de development (8:05 - 8:50)

No development, o MLP, uma neural network, e a random forest vão à frente, com uma PR-AUC de cerca de 0,4, contra 0,29 da B0. As quatro flags do MLP apanham 39% das trocas, e as da baseline 24%.

Ambos batem a B0 em dez de 15 épocas. Mas experimentámos muitos modelos e, depois da correção estatística, o ganho não é significativo.

Escolher o algoritmo em cada época dá 0,37. É um pouco mais baixo, mas mais fiável, como mostra o próximo slide.

### Slide 16 · Verificação no hold-out (8:50 - 9:40)

Este é o hold-out, a laranja. O MLP, o nosso melhor modelo, cai de 0,41 para 0,31, abaixo das duas regras simples.

O modelo escolhido em cada época mantém o nível, com 0,36, mas só empata com a B0. A melhor é a B1, o currículo do treinador, com 0,43. Com apenas nove épocas, a diferença não é significativa, mas não podemos dizer que um modelo bate uma regra simples.

O que os modelos aprenderam faz sentido. Um prémio protege o treinador, e uma troca recente também. Uma equipa em queda põe o treinador em risco.

---

## Tarefa C: minutos de penalização (9:40 - 13:30)

### Slide 17 · Definição do problema (9:40 - 10:15)

Tarefa C: quantos minutos de penalização vai ter cada jogador na época regular? Ajuda os treinadores a planear a equipa, e as fantasy leagues contam estes minutos.

É uma regression com uma long tail. O jogador mediano tem 28 minutos, mas os enforcers, os mais físicos, passam dos 200. Por isso usamos o MAE, o erro absoluto médio, que não é dominado por poucos enforcers. A baseline, os minutos da época anterior, erra cerca de 27 minutos.

### Slide 18 · Preparação dos dados (10:15 - 10:50)

A tabela tem 27 mil linhas, uma por jogador e época. Se um jogador mudou de equipa a meio, somamos os minutos de todas.

Ficamos com 13 features: os minutos, jogos e pontos passados, a posição, a idade, o peso, a altura e a equipa. Também passam no teste de leakage.

*Apontar para o gráfico.* Uma época de treino já iguala a baseline, e a partir de cinco o erro quase não muda. Por isso, treinamos com todas as épocas anteriores.

### Slide 19 · Preparação dentro dos folds (10:50 - 11:25)

Testámos outra vez um passo de cada vez, e à direita do zero é melhor. Quase nada bate a opção simples.

Os missing values são sobretudo jogadores novos, sem passado, por isso basta uma flag. O logaritmo comprime a long tail, mas com um modelo linear o erro sobe quase três minutos. Remover features também não ajuda. [Por isso, mantemos todos os jogadores, e o tuning escolhe entre o target original e o logaritmo.]

### Slide 20 · Experimental setup (11:25 - 11:45)

O setup é o mesmo, mas bastam três épocas de validation, porque cada uma tem cerca de 800 jogadores. Comparamos oito algoritmos, e as grids também escolhem a loss, o tipo de erro que o modelo minimiza.

### Slide 21 · Resultados nas épocas de development (11:45 - 12:35)

Este é o nosso resultado mais claro. O gradient boosting erra 24,5 minutos, contra 26,7 da baseline. É melhor em 14 de 15 épocas e, desta vez, é significativo, mesmo depois da correção.

O que mais importa é a loss, não o algoritmo. Com a absolute loss, o modelo prevê uma mediana, e é isso que a nossa métrica recompensa. [O target e a loss mudam o erro até 11 minutos, e a complexidade do modelo menos de 0,3.]

Também tem um ponto fraco. A mediana puxa todos para o jogador típico, por isso a previsão dos enforcers fica cerca de 100 minutos abaixo do real.

### Slide 22 · Hold-out e uma estimativa alta (12:35 - 13:30)

E desta vez o resultado mantém-se. No hold-out, o gradient boosting erra 16,6 minutos, contra 18,4 da baseline, e ganha nas nove épocas. Os passos extra, em baixo, ajudaram no development, mas aqui não. Por isso, ficamos com o modelo do tuning, só ajustado ao número de jogos da época.

Para os enforcers, juntamos uma estimativa alta, o quantile 0,8. Apanha cerca de 80% dos jogadores que passam dos 100 minutos, mas cerca de metade das flags está errada.

O que mais pesa são os minutos da época anterior e a média da carreira. Os jogadores mais pesados e os defesas têm mais minutos, e os mais velhos têm menos.

---

## Previsões para 2010 (13:30 - 14:00)

### Slide 23 · A época de teste

Estas são as nossas previsões para 2010. Washington e San Jose voltam a ficar em primeiro nas suas conferências.

Nos treinadores, o modelo assinala Atlanta, Toronto, Anaheim e Minnesota. A regra simples só concorda em Atlanta.

Nos minutos de penalização, mostramos os jogadores de Philadelphia. Daniel Carcillo lidera com 209, e uma estimativa alta de 282.

---

## Conclusão (14:00 - 15:00)

### Slide 24 · Conclusões, limitações e trabalho futuro

Para concluir. Na classificação, o Ridge é um pouco melhor do que o rank da época anterior, mas não significativamente, e a sorte limita qualquer previsão. Nos treinadores, nenhum modelo bate as regras simples. Nos minutos de penalização, o modelo ganha claramente, porque o passado de um jogador é mais estável do que o de uma equipa.

A principal lição é que o hold-out nos protegeu. Sem ele, teríamos escolhido modelos que só pareciam melhores.

A maior limitação é termos poucas épocas para testar. Além disso, o hold-out da tarefa B não é totalmente cego, porque uma versão anterior já o tinha visto. E a maioria dos treinadores sai depois de um mau início, que ninguém conhece na véspera. Por isso, o próximo passo é atualizar o risco durante a época.

Agradecemos a vossa atenção. Estamos disponíveis para perguntas.

---

## Se alguém perguntar sobre um gráfico

Três sítios onde um gráfico pode parecer contradizer o que dizemos:

- **Slide 12, learning curve.** O resultado desce de 0,39 com oito épocas para 0,32 com todas, mas treinamos com todas. A diferença não é significativa (p = 0,21, melhor em 9 de 15 épocas), por isso ficámos com a escolha mais simples, que usa mais dados.
- **Slide 13, outliers.** A linha de "clip at ±3" não toca no zero, mas dizemos que não há diferença significativa. O teste de Wilcoxon dá p = 0,07, e 0,15 depois da correção de Holm. Só é melhor em 8 de 15 épocas.
- **Slide 22, modelo para 2010.** Os 16,6 minutos são do gradient boosting com tuning. As previsões para 2010 juntam a regra do número de jogos, que dá 16,7 no hold-out. Só faz diferença numa época de duração invulgar, como 1994, com 48 jogos, onde ganha 9,8 minutos.
