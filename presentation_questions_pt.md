# Perguntas e respostas: NHL Season Predictions (G51)

Perguntas que o professor ou a turma podem fazer, sobretudo sobre o **porquê** das nossas decisões.

- ⭐ marca as mais prováveis ou mais difíceis. Se houver pouco tempo, estudem só estas.
- As respostas estão escritas para se dizerem em voz alta, em 20 a 40 segundos.
- No fim de cada resposta está o slide a mostrar e o notebook onde está a prova.
- † marca os argumentos que não estão escritos nos notebooks. Confirmem que concordam antes de os usar.

---

## 1. Avaliação e metodologia

### ⭐ 1. Porque usaram walk-forward e não cross-validation aleatória?

Porque a pergunta é sempre sobre o futuro: na véspera de uma época, só conhecemos as anteriores. Um random split treinaria com épocas posteriores à que está a prever. Além disso, as equipas de uma mesma época não são independentes, porque competem entre si. Por isso, cada época é prevista por um modelo treinado só com as anteriores, e a época é a unidade de todas as comparações.

*Slide 8 · Notebooks 3, 4 e 5, secção 1*

### ⭐ 2. Porque começam a testar em 1985?

Não escolhemos o ano a olho. Procurámos o ponto de mudança em quatro séries: o resultado da baseline, a distância entre equipas, o peso da sorte e as trocas de treinador. As quatro mudam de forma significativa entre 1982 e 1988, e 1985 fica a menos de 8% do melhor ajuste de todas. O nosso primeiro palpite, 1990, chegava a ser 64% pior. Os anos de 1974 a 1984 servem de primeira janela de treino.

*Slide 3 · Notebook 1.3, secção 6.1*

### ⭐ 3. Porque separaram development (1985-1999) e hold-out (2000-2009)?

Porque o melhor de muitos modelos é, em parte, o que teve mais sorte. Fazemos todas as escolhas no development e depois verificamos no hold-out. Na tarefa A isto foi decisivo: a nossa melhor versão tinha 0,588 no development e caiu para 0,510 no hold-out, abaixo da baseline. Sem o hold-out, tínhamos apresentado isso como uma vitória.

*Slides 10, 16 e 22 · Notebook 3, secção 10.4*

### ⭐ 4. O hold-out é mesmo cego?

Não totalmente. Na tarefa A, a comparação dos dez algoritmos, no slide 9, usa as 24 épocas, e só os passos de melhoria foram decididos no development. Nas tarefas B e C, versões anteriores dos notebooks já tinham visto essas épocas. E na B só passámos a escolher o algoritmo em cada época depois de ver o MLP cair no hold-out. Por isso, é uma boa verificação, mas não uma prova definitiva. Uma escolha nova precisaria de épocas novas.

*Slide 24 · Notebook 3, secções 7 e 9.1, notebook 4, secção 10, e notebook 5, secção 12*

### 5. Porque usam seis épocas de validation em A e B, e só três em C?

Por causa do número de exemplos. Em A e B, cada época tem cerca de 26 equipas, e na B só há 2 a 7 trocas por época, por isso poucas épocas dariam uma escolha muito instável. Na C, cada época tem cerca de 800 jogadores, e três já dão um valor fiável: a validation fica a menos de 0,7 minutos do teste.

*Slides 8 e 20 · Notebook 5, secções 1 e 8*

### 6. Porque usam testes estatísticos, e porquê a correção de Holm?

Com 24 épocas, uma diferença pequena pode ser só sorte. Comparamos os modelos época a época, com o teste de Wilcoxon e um intervalo de bootstrap. Como testamos 8 a 10 algoritmos, a probabilidade de um parecer bom por acaso aumenta, e a correção de Holm compensa isso. Na tarefa B, o MLP tem p = 0,04 sem correção e 0,45 depois.

*Slides 9, 15 e 21 · Notebook 4, secção 7.1*

### ⭐ 7. Como garantem que não há leakage?

Com um teste direto. Substituímos por ruído tudo o que foi medido em 2009 e reconstruímos as features: nenhuma feature de 2009 mudou. Como controlo, fizemos o mesmo com 2008, e mudaram 24 das 37, o que prova que o teste consegue ver um leak.

O teste tem um limite: mantém quem jogou, e o número de jogadores usados depende das lesões dessa época. Por isso, na tarefa A, a feature do plantel conta só os 18 melhores skaters. Na B ficou a soma de todos, que é quase igual, com uma correlação de 0,99.

*Slide 7 · Notebook 2.2, secções 5.3 e 6*

### 8. Porque não usaram dados externos, como lesões ou contratos?

Foi um pressuposto do projeto: prever só com os dados fornecidos e com o que se sabe na véspera. Sabemos que tem um custo. O contrato do treinador, as lesões e o plantel real do primeiro jogo provavelmente ajudariam, e estão no trabalho futuro.

*Slides 2 e 24 · Notebook 1.1, secção 1*

### 9. Porque escolheram o CRISP-DM?

Porque obriga a começar pelo problema e não pelo modelo. † No nosso caso, isso decidiu as métricas: foi o custo dos erros para o utilizador que nos levou ao MAE na C e à PR-AUC na B. Os notebooks seguem as fases, da compreensão do negócio até à deployment para 2010.

*README · Notebook 1.1, secção 1*

---

## 2. Dados e preparação

### 10. Porque só usam a NHL, e só a partir de 1974?

As outras ligas têm equipas e regras próprias. E 1974 é o primeiro ano com conferências, que são a base do target da tarefa A. As épocas anteriores entram só como histórico, por exemplo na carreira de um treinador. A tarefa B podia usar épocas mais antigas, mas mantivemos as mesmas para as tarefas serem comparáveis, e porque as trocas eram mais raras antes de 1970.

*Slide 6 · Notebook 1.1, secção 4*

### 11. Porque não removeram os outliers?

Porque são reais: os enforcers, as equipas de expansão, as grandes dinastias. Fazem parte do que temos de prever, e removê-los do teste só esconderia erros. Só encontrámos um que era ruído: um guarda-redes com um único minuto jogado na época anterior, que parecia o melhor da liga. Corrigimos isso com shrinkage, que puxa para a média as taxas medidas em poucos minutos.

*Slide 7 · Notebook 2.2, secção 8*

### 12. Porque não preencheram os missing values logo na preparação?

Porque preencher com a média de todas as épocas levaria informação do teste para o treino. A imputation é aprendida só nas épocas de treino de cada split. Além disso, os missing values são estruturais: uma franchise nova não tem passado, e 13% dos treinadores estão no primeiro emprego na NHL. Uma flag guarda esse significado, e o valor preenchido quase não importa.

*Slides 7 e 13 · Notebook 2.2, secção 9, e notebook 4, secção 5.1*

### 13. Porque usam z-scores dentro de cada época?

Porque a liga mudou muito, e o que interessa é se uma equipa foi boa em relação às outras desse ano. Misturar as épocas engana. Com todas juntas, golos marcados e sofridos têm uma correlação de +0,40, como se quem marca mais sofresse mais. Dentro de cada época é -0,32. É um paradoxo de Simpson.

*Slide 6 · Notebook 1.3, secção 6.1*

### 14. Porque fizeram a integração duas vezes, em pandas e em SQL?

Como verificação. São duas implementações independentes e os resultados têm de ser iguais, por isso um erro numa delas aparece. Também confirmou que a época anterior nem sempre é o ano menos um: isso falha em 31 casos, quase todos por causa do lockout de 2004.

*Slide 6 · Notebook 2.1, secção 3.4*

### 15. Porque seguem a franchise e não o código da equipa?

Porque as equipas mudam de cidade e de nome. Há 55 códigos, mas só 36 franchises. Se seguíssemos o código, os Colorado Avalanche pareciam uma equipa nova, quando são os antigos Quebec Nordiques, e perdíamos o histórico.

*Slide 6 · Notebook 1.1, secção 3*

---

## 3. Tarefa A: classificação final

### 16. Porque preveem a percentagem de pontos e não o rank?

Porque o rank depende das outras equipas e do tamanho da conferência, que varia entre 8 e 15. A percentagem de pontos descreve uma só equipa, e como z-score dentro da época é comparável entre anos. Os pontos brutos não são, porque mudaram o número de jogos e o sistema de pontos. Depois ordenamos as previsões, e é o rank que avaliamos.

*Slide 5 · Notebook 1.1, secção 1*

### 17. Porque reconstruíram o rank, se havia uma coluna rank?

Porque essa coluna é o rank da divisão. Só coincide com o da conferência em 14% das linhas. Nos empates seguimos a NHL: vitórias, confronto direto e diferença de golos. O confronto direto decide 12 posições, e a diferença de golos nunca chegou a ser precisa.

*Slide 6 · Notebook 1.3, secção 6.1*

### 18. Porque é que o rank da época anterior é a baseline certa?

Porque é o que qualquer pessoa já tem sem um modelo. Se não o batermos, o modelo não serve para nada. É uma baseline forte, com um Spearman de 0,527. Juntámos a B2, que também põe as franchises novas em último, para separar o que o modelo aprende do que uma regra simples já sabe. E a B2 chega a 0,547.

*Slides 5 e 9 · Notebook 3, secções 4 e 7*

### ⭐ 19. Se o ganho não é significativo, porque ficaram com o Ridge?

Porque é a melhor opção que temos, e não dizemos que é mais do que isso. Tem a melhor média, 0,553, e no hold-out manteve-se acima das duas baselines: 0,540, contra 0,522 e 0,532. Também é simples, estável e fácil de explicar. O sinal é fraco e quase linear, por isso os modelos mais flexíveis só acrescentam variância.

*Slides 9 e 10 · Notebook 3, secções 7 e 10.4*

### ⭐ 20. Porque usa 12 features, se a preparação criou 24?

Porque o resto não se confirmou. As 24 ganham só 0,006 em média, e as seleções feitas a partir delas falharam no hold-out. As 12 são o histórico da equipa e foram definidas antes da regra de redundância. Por isso, três delas repetem informação de outras. Num modelo linear normal isso seria um problema, mas a penalização do Ridge lida com features correlacionadas.

*Slides 7 e 10 · Notebook 2.3, secção 11, e notebook 3, secção 9*

### 21. Porque é que a feature selection falhou no hold-out?

Porque ficava, em média, com só 3,8 features, escolhidas em seis épocas com muito ruído. A percentagem de pontos da época anterior era escolhida quase sempre, mas a maioria das outras mudava de época para época. Cada seleção ajustou-se às épocas que a escolheram. Foi overfitting na escolha, não no modelo.

*Slide 10 · Notebook 3, secções 9.3 e 10.4*

### 22. Porque testaram também classification?

Para ver se prever a metade de cima da conferência, uma pergunta mais simples, dava um ranking melhor. Não deu: o melhor regressor fica 0,010 acima do melhor classificador, sem significância. Ficámos com a regression, que também dá uma estimativa dos pontos.

*Slide 9 · Notebook 3, secção 7*

### 23. Porque é tão difícil bater a baseline?

Porque há muita sorte no hóquei. A sorte explica cerca de um quarto da variância entre equipas, e 46% entre 2005 e 2009. Mesmo quem soubesse a força exata de cada equipa só chegaria a uma correlação de cerca de 0,74 nessas épocas. E as equipas estão cada vez mais equilibradas.

*Slides 4 e 25 (anexo A1) · Notebook 1.2, secção 5.4*

### 24. Porque não testaram random forest ou SVM na tarefa A?

Testámos cinco famílias: linear, árvore, boosting, k-NN e neural network. Não há diferença significativa entre os dez modelos, com p = 0,46 no teste de Friedman. † Por isso não esperávamos que mais um mudasse a conclusão. Está no trabalho futuro do notebook, e usámos os dois na tarefa B.

*Slide 8 · Notebook 3, secções 5, 7 e 12*

---

## 4. Tarefa B: trocas de treinador

### 25. Porque só contam uma troca com mais de dez jogos?

Porque nem toda a mudança é uma substituição. O treinador pode estar ausente durante poucos jogos, e alguém o substitui. Das 167 vezes em que uma equipa teve mais de um treinador numa época, 23 ficam nos dez jogos ou menos, e sobram 144 trocas. O limite de dez jogos é uma escolha do grupo, e está assumida nas limitações do notebook.

*Slide 12 · Notebook 1.2, secção 5.4, e notebook 2.1, secção 4.2*

### 26. Porque não contam as trocas feitas no verão?

Porque na véspera da época já se sabe quem é o treinador, por isso não há nada para prever. Essa informação entra como feature: se o treinador é novo na equipa.

*Slides 11 e 12 · Notebook 1.3, secção 6.2*

### ⭐ 27. Porque usam a PR-AUC e não accuracy ou ROC-AUC?

Porque só cerca de 15% das equipas trocam de treinador. Um modelo que dissesse sempre "ninguém troca" teria 85% de accuracy e não servia para nada. A ROC-AUC também parece boa mesmo quando o topo da lista é mau, e é o topo que um clube ou um jornalista lê. A PR-AUC mede exatamente isso.

*Slide 11 · Notebook 4, secção 1*

### 28. Porque assinalam quatro equipas, e não todas acima de 50%?

Porque quatro é o número médio de trocas por época. Com um limite de 50%, o modelo diria que ninguém troca: em 2010, a equipa com mais risco tem um score de 0,315.

*Slides 11 e 23 · Notebook 6.3, secção 2*

### 29. Porque escolheram o SMOTE-NC, e não SMOTE ou class weights?

O SMOTE normal criaria valores impossíveis nas features binárias, como 0,4 de treinador novo. O SMOTE-NC resolve isso. No development foi o que ganhou mais, embora sem significância depois da correção. As class weights quase não mudam a ordem das equipas, e o under-sampling deita fora cerca de três quartos dos negativos. É aplicado só no treino, dentro de cada fold. Mas é uma opção da grid, e o modelo final de 2010 acabou por não o usar.

*Slide 13 · Notebook 4, secção 5.3, e notebook 6.3, secção 2*

### 30. Porque escolhem o algoritmo em cada época?

Porque escolher uma vez só correu mal. O MLP era o melhor no development, com 0,407, e caiu para 0,312 no hold-out. Ao escolher em cada época o que tem os melhores resultados até aí, a própria escolha passa a ser testada no walk-forward. O resultado é mais baixo, mas mantém-se: 0,374 e 0,358.

*Slides 14 a 16 · Notebook 4, secção 7*

### ⭐ 31. Se a regra B1 é melhor no hold-out, porque usam a random forest para 2010?

Porque aplicámos a mesma regra do walk-forward: usar o candidato com a melhor média nas épocas anteriores. Nas 24 épocas, a random forest tem 0,390 e a B1 tem 0,363. Trocar para a B1 depois de ver o hold-out seria repetir o erro que criticamos. E a diferença entre a B1 e o nosso modelo no hold-out não é significativa. Mesmo assim, mostramos as duas listas no slide 23, porque a B1 é a referência certa para verificar o modelo.

*Slides 16 e 23 · Notebook 4, secções 7.2 e 10*

### 32. Porque treinam com todas as épocas, se oito davam melhor resultado?

No gráfico, oito épocas dão 0,385 e todas dão 0,323, mas a diferença não é significativa: p = 0,21, melhor em 9 de 15 épocas. Escolher oito seria ir atrás do ruído. Ficámos com a opção mais simples, que usa mais dados.

*Slide 12 · Notebook 4, secção 4*

### 33. Podemos dizer que ganhar um prémio protege o treinador?

Como associação, sim: quem já ganhou um prémio é substituído em 8% das épocas, contra 20% dos outros. O efeito mantém-se com os outros fatores fixos. Mas como causa, não: pode haver razões que os dados não têm, como o contrato ou a direção do clube. O modelo ajuda a perceber o risco, e ninguém deve ser despedido por causa dele.

*Slides 4 e 16 · Notebook 1.1, secção 1, e notebook 1.3, secção 6.2*

---

## 5. Tarefa C: minutos de penalização

### ⭐ 34. Porque usam o MAE e não o RMSE?

Porque o custo cresce com o tamanho do erro e é parecido nos dois sentidos. O RMSE eleva os erros ao quadrado, e meia dúzia de enforcers com mais de 200 minutos decidiria tudo. O MAE também se lê em minutos. Reportamos o RMSE e o Spearman como verificação.

*Slide 17 · Notebook 5, secção 1*

### 35. Porque é que a loss importa mais do que o algoritmo?

Porque a nossa métrica é o MAE, e o valor que minimiza o MAE é a mediana. A absolute loss prevê uma mediana, e a squared loss prevê uma média. Com uma long tail, a média é puxada para cima pelos enforcers. No gradient boosting, a absolute loss ganha 1,3 minutos à squared loss, e a complexidade do modelo muda menos de 0,3.

*Slide 21 · Notebook 5, secção 8*

### 36. A Poisson regression é feita para contagens. Porque foi pior?

Pela mesma razão: prevê uma média, e o MAE recompensa a mediana. Na preparação, foi pior do que o Ridge nas 15 épocas, em cerca de 1,9 minutos. Continua a ser útil para interpretar: mostra, por exemplo, que um guarda-redes tem 0,28 vezes os minutos de um skater com o mesmo passado.

*Slides 19, 21 e 22 · Notebook 5, secções 5.2 e 11.2*

### ⭐ 37. O modelo erra muito nos enforcers. Porque o aceitam?

Porque é o preço de prever uma mediana: acertamos melhor no jogador típico, mas quem passa dos 200 minutos fica cerca de 106 minutos abaixo do real. Em vez de esconder isso, juntámos uma segunda previsão, o quantile 0,8. Apanha cerca de 80% dos jogadores que passam dos 100 minutos, contra cerca de metade com a mediana.

*Slides 21 e 22 · Notebook 5, secções 7 e 10*

### 38. Porquê o quantile 0,8 e não 0,9?

É um compromisso. O 0,9 apanha mais jogadores, cerca de 90%, mas no hold-out só 28% das flags estão certas. Com o 0,8 são 40%. Para um treinador que não quer falhar um jogador de risco, o 0,8 é mais útil. Os quantiles foram fixados antes, não escolhidos pelos resultados.

*Slide 22 · Notebook 5, secção 10*

### 39. Porque não ficaram com os passos de melhoria?

Porque o ganho não se confirmou. O último passo, prever a taxa por jogo e os jogos em separado, ganhou só 0,04 minutos no development, e no hold-out perdeu 0,69 para o modelo original. Só mantivemos o ajuste ao número de jogos da época. Só faz diferença numa época invulgar, como a de 1994, com 48 jogos, onde ganha 9,8 minutos.

*Slide 22 · Notebook 5, secções 9.3 e 9.4*

### 40. O que falta para prever melhor?

Saber quantos jogos cada jogador vai fazer. Com os jogos reais, o erro no development desceria de 23,7 para 16,1 minutos. Mas lesões, transferências e descidas de equipa não se sabem na véspera. Por isso, prever primeiro os jogos está no trabalho futuro.

*Slide 24 · Notebook 5, secções 9.3 e 12*

### 41. Porque só mostram os jogadores de Philadelphia?

Porque foi a lista pedida para a apresentação. O modelo prevê todos os 979 jogadores que começam a época de 2010, e a tabela completa está em `predictions_2010/task_c_penalty_minutes.csv`.

*Slide 23 · Notebook 6.4, secções 2 e 3*

---

## 6. Conclusões

### 42. Porque é que a tarefa C funciona e as outras duas não?

Por duas razões. O passado de um jogador é mais estável do que o de uma equipa: os minutos têm uma correlação de 0,72 com os da época anterior, e a percentagem de pontos 0,60. E há muito mais dados: cerca de 800 jogadores por época, em vez de 26 equipas.

*Slides 4 e 24 · Notebook 1.3, secções 6.1 e 6.5, e notebook 5, secção 12*

### ⭐ 43. Se os modelos não batem as regras simples, o projeto falhou?

Não. Na tarefa C há um ganho claro, em todas as nove épocas do hold-out. Nas tarefas A e B, o resultado útil é saber que uma regra simples chega, e que um modelo complexo não compensa. Também sabemos porquê: a sorte, poucas épocas, e acontecimentos que só surgem durante a época. Seria pior apresentar um ganho que não se repete.

*Slide 24*

### 44. Recomendavam o uso destes modelos?

Na C, sim, com a estimativa alta para os enforcers e voltando a treinar em cada época. Na A, o Ridge serve como previsão de base, sabendo que vale quase o mesmo que a B2. Na B, só como lista de risco, ao lado da regra B1. Em todos os casos, para informar uma decisão, nunca para a tomar.

*Slides 11, 23 e 24*

### 45. O que fariam de diferente com mais tempo?

A maior melhoria está na tarefa B: atualizar o risco durante a época, depois de 10 ou 20 jogos. A troca mediana acontece ao fim de 36 jogos, muitas vezes depois de um mau início que ninguém vê na véspera. † E definiríamos o hold-out logo no primeiro dia, para ser totalmente cego.

*Slide 24 · Notebook 1.3, secção 6.2*
