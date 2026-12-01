# Matriz de revisão bibliográfica — Chatbot AGINOV/UNEMAT

**Subprojeto:** análise de requisitos, projeto e testes  
**Etapa:** Sprint 1 — fundamentação científica  
**Data da elaboração:** 01/12/2026  
**Versão:** 0.1 — minuta para revisão pelo pesquisador e pela orientação

## 1. Objetivo e delimitação

Organizar as seis referências disponibilizadas para fundamentar a análise de requisitos, a modelagem, a implementação de referência e a avaliação de um protótipo de chatbot web voltado ao atendimento informacional da AGINOV/UNEMAT.

O corpus é uma seleção inicial dirigida de artigos, capítulo de livro, livro técnico e legislação. Não constitui revisão sistemática: não foram executadas buscas em bases bibliográficas, critérios formais de triagem ou levantamento exaustivo. As aplicações ao projeto são propostas derivadas das fontes, não resultados empíricos.

**Questão orientadora proposta:** Como especificar, modelar e avaliar um protótipo de chatbot institucional capaz de responder a dúvidas frequentes da AGINOV/UNEMAT com informações confiáveis, tratamento adequado de perguntas não reconhecidas e proteção de dados pessoais?

## 2. Matriz de síntese

| ID | Referência e natureza | Objetivo da obra | Contribuições para a pesquisa | Aplicação proposta no chatbot | Localização na fonte |
|---|---|---|---|---|---|
| B01 | Adamopoulou e Moussiades (2020) — capítulo de revisão | Apresentar conceitos, evolução, classificação e arquitetura de chatbots | Distinção entre regras, recuperação e geração; representação do conhecimento; gestão de diálogo; respostas neutras | Modelar domínio restrito, FAQ, seleção de respostas e fallback | Seções 4–6, p. 376–380 |
| B02 | Caldarini, Jaf e McGarry (2022) — revisão de literatura | Examinar implementação, conjuntos de dados, aplicações e avaliação de chatbots | Limitações de regras e modelos generativos; avaliação humana e automática; adequação da métrica ao objetivo | Avaliar correção informacional, sucesso das tarefas e satisfação; não depender apenas de similaridade lexical | Seções 4.1, 4.3, 6–7, p. 7–10, 12–14, 16–18 |
| B03 | Hevner et al. (2004) — ensaio metodológico | Estabelecer um quadro conceitual e diretrizes para DSR em sistemas de informação | Artefato, relevância, avaliação, contribuição, rigor, busca e comunicação | Vincular necessidades a artefatos e evidências; explicitar contribuição e limitações | p. 75–77, 82–85; tabela 1, p. 83 |
| B04 | Peffers et al. (2007/2008) — artigo metodológico | Propor e demonstrar um processo de DSR | Seis atividades; distinção entre demonstração e avaliação; possibilidade de iteração | Organizar o plano de trabalho, estabelecer objetivos verificáveis, demonstrar e medir o protótipo quando disponível | Figura 1 e descrição das atividades, p. 52–56 |
| B05 | Sommerville (2016) — livro técnico, 10. ed. global | Apresentar conceitos e práticas de engenharia de software | Requisitos funcionais e não funcionais, elicitação, validação, modelagem e testes | Especificação de RF/RNF, critérios de aceitação, casos de uso e testes vinculados aos requisitos | Cap. 4, p. 101–137; cap. 5, p. 138–166; cap. 8, p. 226–254 |
| B06 | Brasil (2018) — legislação | Disciplinar o tratamento de dados pessoais | Finalidade, necessidade, transparência, segurança, prevenção, bases legais e deveres do poder público | Evitar solicitação de dados pessoais; minimizar logs; definir responsabilidades e retenção com a instituição | Arts. 5º, 6º, 7º, 23 e 46; versão PDF de 24/06/2026 |

## 3. Rastreabilidade preliminar entre referências e entregas

| Entrega proposta | Fontes | Evidência esperada |
|---|---|---|
| Fundamentação teórica | B01–B06 | Texto com citações indiretas e referências |
| Levantamento de demandas e objetivos | B03, B04, B05 | Registro das fontes institucionais e necessidades validadas |
| Especificação de requisitos | B01, B05, B06 | Identificadores RF/RNF, origem, prioridade e critérios verificáveis |
| FAQ e fluxo conversacional | B01, B02, B05 | Perguntas, respostas, fontes oficiais, versões, fluxo de fallback |
| Modelagem do artefato | B01, B03, B04, B05 | Diagramas e decisões de projeto documentadas |
| Plano e casos de teste | B02, B03, B04, B05, B06 | Identificador, requisito, entrada, resultado esperado e evidência |
| Avaliação do protótipo | B02, B03, B04, B05 | Resultados observados, métricas, limitações e falhas |
| Privacidade | B06, B05 | Inventário de dados, controles propostos e análise de riscos |
| Relatório parcial/final | B03, B04 e demais | Entregas reais, versões, evidências e próximos passos |

## 4. Indicadores candidatos à avaliação

| Indicador | Definição operacional proposta |
|---|---|
| Correção das respostas | Perguntas respondíveis com resposta correta segundo fonte oficial / total de perguntas respondíveis testadas × 100 |
| Cobertura de respostas | Perguntas respondíveis que receberam resposta substantiva / total de perguntas respondíveis testadas × 100 |
| Fallback adequado | Perguntas fora do escopo ou sem fonte suficiente que receberam encaminhamento adequado / total de perguntas desse grupo × 100 |
| Tempo médio de resposta | Soma dos tempos medidos / número de interações medidas |
| Satisfação | Média das notas em escala a definir, se houver avaliação com participantes autorizada |
| Cobertura de requisitos por testes | Requisitos verificáveis com pelo menos um caso de teste associado / total de requisitos verificáveis × 100 |

As fórmulas constituem operacionalizações propostas para a IC, não fórmulas atribuídas diretamente aos autores. Não há valores medidos nesta entrega. Definir previamente critérios de correção, amostra, condições de execução e tratamento dos casos ambíguos. Quando o denominador for zero, registrar o indicador como não aplicável.

## 5. Síntese para a fundamentação do relatório

Chatbots são sistemas conversacionais capazes de processar solicitações em linguagem natural e devolver respostas por meio de estratégias que incluem regras, recuperação de informações e geração de texto. A arquitetura e o método de resposta devem ser selecionados considerando o domínio e a finalidade da aplicação (ADAMOPOULOU; MOUSSIADES, 2020). No atendimento informacional institucional, a revisão de Caldarini, Jaf e McGarry (2022) oferece subsídios para a escolha de mecanismos de resposta e para a definição de avaliações coerentes com as tarefas do usuário. Para o protótipo proposto, recomenda-se iniciar com uma base de conhecimento delimitada e respostas rastreáveis às fontes oficiais, reconhecendo as limitações de cobertura e interpretação.

A pesquisa será orientada pela Design Science Research, abordagem que articula a construção e a avaliação de artefatos voltados a problemas relevantes. Hevner et al. (2004) destacam o rigor, a relevância e a contribuição verificável, enquanto Peffers et al. (2008) propõem seis atividades que abrangem a identificação do problema, os objetivos, o projeto e desenvolvimento, a demonstração, a avaliação e a comunicação. A engenharia de requisitos, a modelagem e os testes apoiarão a especificação e a verificação do artefato (SOMMERVILLE, 2016). A proteção de dados deverá ser considerada desde o planejamento, observando os princípios e as obrigações da Lei Geral de Proteção de Dados Pessoais (BRASIL, 2018).

## 6. Pendências e limites

- Validar com a AGINOV as demandas, respostas, fontes oficiais e escopo do protótipo.
- Validar com a orientação a questão de pesquisa, os critérios de avaliação e a bibliografia complementar de usabilidade.
- Confirmar a disponibilidade do protótipo e as versões dos documentos da equipe antes da execução dos testes.
- Definir com a instituição as responsabilidades, base legal, retenção e eventual avaliação com participantes, antes de coletar dados reais.
- Verificar a legislação vigente antes da implantação; a fonte legislativa disponível é uma cópia datada de junho de 2026.
- Esta matriz não comprova desenvolvimento, testes ou aprovação institucional. Após revisão, registrar a contribuição no Git e no relatório.

## Referências

ADAMOPOULOU, Eleni; MOUSSIADES, Lefteris. An overview of chatbot technology. In: MAGLOGIANNIS, I. et al. (ed.). *Artificial Intelligence Applications and Innovations*. Cham: Springer, 2020. p. 373–383. DOI: https://doi.org/10.1007/978-3-030-49186-4_31.

BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD). Brasília, DF: Presidência da República, 2018. Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm. Cópia disponibilizada com data de 24 jun. 2026.

CALDARINI, Guendalina; JAF, Sardar; MCGARRY, Kenneth. A literature survey of recent advances in chatbots. *Information*, v. 13, n. 1, art. 41, 2022. DOI: https://doi.org/10.3390/info13010041.

HEVNER, Alan R.; MARCH, Salvatore T.; PARK, Jinsoo; RAM, Sudha. Design science in information systems research. *MIS Quarterly*, v. 28, n. 1, p. 75–105, 2004.

PEFFERS, Ken; TUUNANEN, Tuure; ROTHENBERGER, Marcus A.; CHATTERJEE, Samir. A design science research methodology for information systems research. *Journal of Management Information Systems*, v. 24, n. 3, p. 45–77, inverno 2007–2008. DOI: https://doi.org/10.2753/MIS0742-1222240302. Neste documento, a chamada de autoria adota 2008, conforme o copyright da cópia.

SOMMERVILLE, Ian. *Software engineering*. 10. ed. global. Harlow: Pearson Education, 2016.
