# Fundamentação teórica — Chatbot AGINOV/UNEMAT

**Subprojeto:** análise de requisitos, projeto e testes  
**Etapa:** Sprint 1 — fundamentação científica  
**Versão:** 0.1 | **Data:** 1º de dezembro de 2026  
**Situação:** minuta para revisão acadêmica

> Nota editorial: o texto a seguir foi elaborado para aproveitamento no relatório da IC, a partir das seis referências disponibilizadas. A numeração do capítulo é provisória. As escolhas específicas do protótipo são propostas de pesquisa, e não resultados de implementação ou avaliação.

## 2. Fundamentação teórica

O desenvolvimento de um chatbot institucional envolve a articulação entre conhecimentos sobre sistemas conversacionais, engenharia de software, avaliação de artefatos tecnológicos e proteção de dados pessoais. No contexto desta pesquisa, pretende-se investigar a especificação, a modelagem e a avaliação de um protótipo de chatbot web destinado ao apoio do atendimento informacional da Agência de Inovação da Universidade do Estado de Mato Grosso (AGINOV/UNEMAT). A fundamentação teórica reúne conceitos que orientam a delimitação do problema, a definição dos requisitos e a elaboração dos procedimentos de avaliação, considerando o escopo e a duração de uma iniciação científica tecnológica voluntária.

### 2.1 Chatbots e sistemas conversacionais

#### 2.1.1 Conceitos e evolução

Chatbots são sistemas computacionais que possibilitam a interação entre seres humanos e computadores por meio de diálogos, utilizando entradas e respostas em linguagem natural. Esses sistemas podem atender a diferentes finalidades, como orientação, recuperação de informações, suporte e entretenimento. Sua evolução está relacionada tanto às técnicas de processamento da linguagem quanto ao desenvolvimento de recursos computacionais capazes de interpretar solicitações e produzir respostas (Adamopoulou; Moussiades, 2020).

Entre os primeiros exemplos históricos encontra-se ELIZA, desenvolvido na década de 1960, cujo funcionamento se apoiava na correspondência de padrões textuais. Posteriormente, sistemas como ALICE utilizaram regras estruturadas para associar entradas a respostas. A evolução dessas abordagens incluiu métodos de aprendizagem de máquina e modelos de aprendizagem profunda, ampliando as possibilidades de interação, embora persistam desafios relacionados à compreensão do contexto e às variações da linguagem humana (Caldarini; Jaf; McGarry, 2022).

A adoção de mecanismos mais complexos, entretanto, não constitui condição necessária para que todo chatbot cumpra sua finalidade. Para esta pesquisa, interessa especialmente a capacidade de oferecer orientação inicial sobre assuntos institucionais delimitados, sem a necessidade de simular uma conversa humana irrestrita. A adequação da solução deverá ser examinada em relação às necessidades informacionais identificadas e aos resultados de sua avaliação.

#### 2.1.2 Classificação e mecanismos de resposta

Adamopoulou e Moussiades (2020, p. 378–379) classificam os chatbots segundo critérios que incluem o domínio de conhecimento, a finalidade e o método de produção das respostas. Os sistemas de domínio aberto abrangem assuntos variados, enquanto os de domínio fechado se concentram em um conjunto específico de temas. Quanto à finalidade, os chatbots informativos disponibilizam conhecimentos previamente armazenados ou obtidos de fontes determinadas.

Em relação à produção de respostas, podem ser distinguidas três estratégias: sistemas baseados em regras, sistemas de recuperação de informações e sistemas generativos. Os primeiros associam entradas a respostas predefinidas mediante regras; os de recuperação selecionam respostas disponíveis em uma coleção; os generativos produzem novos textos por meio de modelos computacionais. As estratégias apresentam requisitos e limitações distintos, especialmente quanto à flexibilidade, à disponibilidade de dados e à complexidade de implementação (Adamopoulou; Moussiades, 2020; Caldarini; Jaf; McGarry, 2022).

O artefato proposto nesta IC caracteriza-se, inicialmente, como um chatbot informativo de domínio fechado. Recomenda-se que a primeira versão utilize uma base estruturada de perguntas frequentes (FAQ), associada a mecanismos simples de correspondência ou recuperação de respostas. Trata-se de uma decisão proposta para limitar a complexidade do protótipo e facilitar a rastreabilidade do conteúdo. Sua eficácia diante de diferentes formulações de perguntas precisará ser verificada por testes.

A utilização de modelos generativos ou de recuperação aumentada por geração (RAG) não integra o escopo mínimo desta etapa. Essas abordagens poderão ser estudadas em trabalhos futuros, caso os resultados e as necessidades institucionais justifiquem a ampliação tecnológica. Não se pressupõe que o sistema baseado em FAQ seja superior em todos os contextos.

#### 2.1.3 Arquitetura e fluxo conversacional

A arquitetura geral apresentada por Adamopoulou e Moussiades (2020, p. 379–380) contempla componentes responsáveis pela análise das mensagens, recuperação de informações, geração ou seleção de respostas e gerenciamento do diálogo. Esses componentes articulam a entrada do usuário, a interpretação da solicitação e o acesso às fontes de conhecimento necessárias à produção da resposta.

Para o protótipo da AGINOV/UNEMAT, essa arquitetura conceitual pode ser simplificada em uma interface web, um componente de processamento das perguntas e uma base de conhecimento institucional. O fluxo previsto inicia-se com a recepção da mensagem, seguida da identificação de uma resposta pertinente e de sua apresentação ao usuário. Quando não houver correspondência suficientemente confiável, deverá ser acionado um mecanismo de fallback, entendido neste projeto como uma resposta de contingência que informa a limitação do sistema e, quando cabível, indica um canal oficial.

A base de conhecimento deverá permitir a associação entre perguntas, categorias, respostas, fontes institucionais e informações de atualização. Essa organização é uma proposta do projeto destinada a apoiar a manutenção e a verificação do conteúdo. A representação da arquitetura e do fluxo conversacional deverá permanecer coerente com as decisões técnicas registradas pela equipe, sem pressupor que os componentes planejados estejam implementados.

#### 2.1.4 Atendimento informacional institucional

A aplicação de chatbots em atividades de suporte e orientação possibilita o acesso automatizado a informações e a realização simultânea de interações. Entretanto, a adequação desses sistemas depende de sua finalidade, do conhecimento disponível e da capacidade de lidar com solicitações que não se enquadram nas situações previstas (Caldarini; Jaf; McGarry, 2022).

No contexto da AGINOV/UNEMAT, a proposta é oferecer um recurso complementar aos canais institucionais, direcionado a dúvidas frequentes e à orientação inicial. O chatbot não deverá substituir decisões administrativas, interpretar situações individuais como autoridade institucional nem fornecer informações sem respaldo nas fontes aprovadas. Questões envolvendo editais, prazos, documentos ou procedimentos sujeitos a alteração deverão ser tratadas com atenção à atualidade da informação e, quando necessário, encaminhadas aos canais oficiais.

A existência, a frequência e a natureza das demandas a serem atendidas deverão ser caracterizadas no levantamento de requisitos. A eventual contribuição do chatbot para o acesso à informação ou para a redução de demandas repetitivas constitui uma possibilidade a ser investigada, e não um benefício já demonstrado.

### 2.2 Engenharia de software

#### 2.2.1 Engenharia de requisitos

A engenharia de requisitos compreende atividades voltadas à identificação, análise, especificação, validação e gestão das necessidades e restrições de um sistema. Sommerville (2016, p. 105–111) distingue requisitos funcionais, relacionados aos serviços e comportamentos esperados do software, de requisitos não funcionais, que expressam restrições e propriedades associadas à solução.

A especificação do chatbot deverá estabelecer, por exemplo, os comportamentos esperados para o recebimento de perguntas, a consulta à base de conhecimento, a apresentação de respostas, a sugestão de categorias e o encaminhamento de solicitações não atendidas. Entre as preocupações não funcionais encontram-se usabilidade, desempenho, manutenibilidade e segurança. A distinção não é absoluta: uma restrição de privacidade, por exemplo, pode originar funcionalidades concretas de proteção ou descarte de dados.

Sommerville (2016, p. 129–130) destaca que a validação dos requisitos deve examinar sua validade, consistência, completude, realismo e verificabilidade. Para aplicar esses critérios, recomenda-se identificar cada requisito por um código, registrar sua origem e prioridade, definir critérios de aceitação e indicar sua situação de validação. Os requisitos derivados do planejamento inicial deverão ser confrontados com fontes institucionais e com as necessidades reconhecidas pela equipe e pelos responsáveis da AGINOV.

A documentação deverá permitir a rastreabilidade entre a demanda identificada, o requisito correspondente, o modelo produzido e o caso de teste associado. Essa relação contribuirá para identificar lacunas de especificação e para organizar as evidências das entregas do subprojeto.

#### 2.2.2 Modelagem e projeto de software

A modelagem permite representar diferentes perspectivas de um sistema, incluindo seu contexto, suas interações, sua estrutura e seu comportamento. Segundo Sommerville (2016, cap. 5), os modelos favorecem a compreensão das necessidades e a comunicação entre os envolvidos no desenvolvimento, permitindo examinar aspectos que não são necessariamente contemplados por uma única representação.

Nesta pesquisa, a modelagem de casos de uso poderá representar as principais interações entre usuário e chatbot. O fluxo conversacional, por sua vez, deverá descrever a sequência de ações e as alternativas decorrentes de perguntas reconhecidas, ambiguidades e solicitações fora do escopo. Um modelo de dados simplificado poderá documentar a organização da FAQ e das informações operacionais estritamente necessárias.

A escolha de representações simples está associada ao objetivo de produzir um protótipo mínimo viável no período inicial da IC. Os modelos deverão apoiar a especificação e os testes, não constituindo apenas ilustrações desvinculadas do funcionamento esperado. A atualização dos diagramas diante de mudanças nos requisitos favorecerá a coerência entre documentação e implementação.

#### 2.2.3 Verificação, validação e testes

Os testes de software possuem dois propósitos complementares: demonstrar que o sistema atende aos requisitos e identificar comportamentos incorretos ou indesejados. Sommerville (2016, p. 227) distingue os testes orientados à validação, que verificam comportamentos esperados em condições representativas de uso, dos testes voltados à identificação de defeitos, que podem explorar entradas incomuns e situações inadequadamente tratadas.

Para o chatbot institucional, recomenda-se combinar testes de unidade, integração e funcionamento do sistema. Os testes de unidade poderão verificar componentes isolados, como o processamento de perguntas; os de integração poderão examinar a comunicação entre a interface, o processamento e a base de conhecimento; os testes funcionais deverão verificar os comportamentos estabelecidos nos requisitos.

Os casos de teste deverão contemplar perguntas previstas, reformulações, erros de digitação, entradas vazias, consultas fora do domínio e situações que envolvam o envio indevido de dados pessoais. Cada caso deverá registrar o requisito associado, as precondições, a entrada, o resultado esperado e, após execução, o resultado observado e as evidências. A elaboração de um caso de teste não comprova a aprovação da funcionalidade correspondente.

A matriz de rastreabilidade entre requisitos e testes permitirá acompanhar a cobertura da avaliação técnica. Eventuais correções deverão ser acompanhadas de testes de regressão proporcionais ao escopo, de modo a investigar se alterações introduziram problemas em comportamentos previamente verificados. A execução dependerá da disponibilidade de uma versão identificável do protótipo.

### 2.3 Design Science Research

#### 2.3.1 Fundamentos da abordagem

A Design Science Research (DSR) constitui uma abordagem de pesquisa em sistemas de informação orientada à construção e à avaliação de artefatos voltados à solução de problemas relevantes. Hevner et al. (2004, p. 75–77) explicam que o conhecimento sobre um problema e sua solução pode ser desenvolvido mediante a construção e aplicação de artefatos, que podem assumir a forma de construtos, modelos, métodos ou instanciações.

Os autores estabelecem sete diretrizes para pesquisas dessa natureza: produção de um artefato, relevância do problema, avaliação, contribuição científica, rigor, projeto como processo de busca e comunicação dos resultados (Hevner et al., 2004, p. 83). Tais diretrizes evidenciam que a simples construção de software não é suficiente para caracterizar uma pesquisa científica: é necessário justificar o problema, fundamentar as escolhas e apresentar evidências adequadas sobre a solução.

A adoção da DSR nesta IC justifica-se pelo propósito de investigar uma solução computacional para um problema informacional em contexto institucional. O protótipo constitui a instanciação pretendida, enquanto os requisitos, modelos e procedimentos de teste constituem produtos técnicos associados ao processo de pesquisa. A contribuição de cada produto deverá ser explicitada e avaliada de acordo com sua natureza e com os objetivos do subprojeto.

#### 2.3.2 Metodologia DSRM

Peffers et al. (2008, p. 52–56) propõem a Design Science Research Methodology (DSRM), organizada em seis atividades: identificação do problema e motivação; definição dos objetivos da solução; projeto e desenvolvimento; demonstração; avaliação; e comunicação. O modelo admite iterações, permitindo o retorno ao projeto quando a avaliação indicar a necessidade de aperfeiçoamentos.

No contexto da presente pesquisa, essas atividades podem ser operacionalizadas da seguinte forma:

| Atividade da DSRM | Aplicação proposta na IC | Evidência pretendida |
|---|---|---|
| Identificação do problema e motivação | Caracterizar as demandas informacionais | Registro de demandas e justificativa |
| Definição dos objetivos | Delimitar funcionalidades, restrições e critérios | Objetivos e requisitos verificáveis |
| Projeto e desenvolvimento | Modelar a solução e colaborar com a construção do protótipo | Diagramas, documentação e versão do artefato |
| Demonstração | Aplicar o protótipo a cenários representativos | Registros de cenários executados |
| Avaliação | Comparar o comportamento observado com os objetivos definidos | Resultados de testes e análise das limitações |
| Comunicação | Sistematizar e divulgar as contribuições | Relatório da IC e documentação versionada |

*Fonte: elaboração própria, com base em Peffers et al. (2008, p. 52–56). A tabela descreve atividades propostas, não etapas comprovadamente concluídas.*

A organização da pesquisa em ciclos permite incorporar ajustes decorrentes da análise dos requisitos, da modelagem e dos resultados de avaliação. O cronograma deverá ser compatibilizado com a duração da IC voluntária e com o planejamento coletivo do chatbot.

#### 2.3.3 Demonstração e avaliação do artefato

Peffers et al. (2008, p. 55–56) distinguem a demonstração, que evidencia a utilização do artefato em uma ou mais instâncias do problema, da avaliação, que observa e mede em que grau a solução atende aos objetivos estabelecidos. A avaliação pode incluir medidas quantitativas, informações de usuários, comparações funcionais e outras evidências adequadas à natureza do artefato.

A avaliação prevista nesta IC deverá considerar tanto o cumprimento dos requisitos quanto a pertinência das respostas informacionais. Os resultados deverão ser associados à versão testada, aos procedimentos adotados e às limitações do conjunto de perguntas utilizado. Na ausência de uma versão executável, a pesquisa poderá registrar a avaliação documental dos requisitos e modelos, quando efetivamente realizada, sem apresentá-la como substituta da demonstração ou da avaliação empírica do chatbot.

### 2.4 Usabilidade e qualidade das respostas

A avaliação dos sistemas conversacionais é condicionada à sua finalidade. Caldarini, Jaf e McGarry (2022, seção 4.3) distinguem avaliações realizadas por pessoas de métricas automatizadas e discutem limitações de ambas. Enquanto avaliações humanas podem examinar aspectos como efetividade, eficiência e satisfação, medidas de sobreposição de palavras nem sempre refletem a equivalência de sentido entre duas respostas.

Para um chatbot informativo de domínio restrito, a análise deverá privilegiar a correção do conteúdo em relação às fontes institucionais, a capacidade de atender a perguntas previstas e o tratamento adequado das solicitações não reconhecidas. Uma resposta com redação diferente da esperada poderá ser considerada correta se preservar o significado relevante e não introduzir informações indevidas. Os critérios de julgamento devem ser definidos antes da execução dos testes.

Propõem-se, para operacionalizar a avaliação, a taxa de respostas corretas, a cobertura das perguntas respondíveis, a adequação do fallback e o tempo médio de resposta. A satisfação e a facilidade de uso poderão ser examinadas por meio de tarefas e questionários simples, caso existam condições e autorizações institucionais para envolver participantes. Esses indicadores são escolhas metodológicas propostas para a IC; não constituem resultados medidos nem fórmulas extraídas diretamente dos autores.

A avaliação inicial de usabilidade deverá considerar, entre outros aspectos, a clareza das instruções, a facilidade de formular perguntas, a compreensão das respostas e a identificação dos encaminhamentos. Uma amostra reduzida de participantes, se utilizada, deverá ser caracterizada no relatório, evitando generalizações para toda a comunidade universitária. A bibliografia específica de usabilidade e qualidade de software poderá ser complementada em etapa posterior.

### 2.5 Segurança, privacidade e proteção de dados pessoais

A Lei Geral de Proteção de Dados Pessoais (LGPD), instituída pela Lei nº 13.709, de 14 de agosto de 2018, disciplina o tratamento de dados pessoais, inclusive em meios digitais. O artigo 6º estabelece princípios que incluem finalidade, adequação, necessidade, transparência, segurança e prevenção. O artigo 46 prevê medidas técnicas e administrativas destinadas à proteção dos dados pessoais (Brasil, 2018, arts. 6º e 46).

Embora o protótipo tenha finalidade informacional, o recebimento de mensagens em texto livre cria a possibilidade de envio espontâneo de dados pessoais. A ausência de campos destinados à identificação não elimina esse risco. Assim, recomenda-se que a interface informe que não é necessário fornecer CPF, RG, senhas, dados bancários ou outras informações pessoais para consultas gerais.

O registro de perguntas sem resposta, previsto como recurso para identificar lacunas na base de conhecimento, deverá ser planejado de forma a limitar a coleta ao mínimo necessário. Recomenda-se evitar a persistência indiscriminada das mensagens originais, avaliar mecanismos de filtragem e descarte de identificadores e restringir o acesso aos registros. A remoção de identificadores diretos, isoladamente, não garante a anonimização dos dados.

Considerando o contexto de uma universidade pública, a definição da finalidade, das hipóteses legais de tratamento, das responsabilidades e dos procedimentos de segurança deverá ser discutida com os responsáveis institucionais, observando-se as condições legais aplicáveis ao poder público (Brasil, 2018, arts. 7º, 11 e 23). O tratamento para fins exclusivamente acadêmicos possui disciplina específica no art. 4º, inciso II, alínea b, que também remete aos arts. 7º e 11. A definição do enquadramento jurídico depende das atividades efetivamente desenvolvidas.

Durante os testes técnicos iniciais, recomenda-se o uso de dados sintéticos, evitando a utilização desnecessária de informações pessoais reais. A adoção das medidas propostas deverá ser registrada e avaliada, sem que a sua mera previsão seja interpretada como comprovação de conformidade legal. Qualquer avaliação com participantes ou disponibilização institucional do protótipo dependerá da análise das exigências éticas, administrativas e legais pertinentes.

### 2.6 Síntese da fundamentação teórica

Os referenciais examinados oferecem fundamentos complementares para a pesquisa. Adamopoulou e Moussiades (2020) e Caldarini, Jaf e McGarry (2022) sustentam a compreensão dos sistemas conversacionais e de suas alternativas de implementação e avaliação. Sommerville (2016) oferece subsídios para a engenharia de requisitos, a modelagem e os testes. Hevner et al. (2004) e Peffers et al. (2008) fundamentam a construção e a avaliação do artefato como processo de pesquisa. A LGPD orienta a consideração de requisitos de privacidade e segurança (Brasil, 2018).

A integração desses fundamentos permite orientar a elaboração dos artefatos técnicos do subprojeto, especialmente o documento de requisitos, os modelos conversacionais, a base de conhecimento, o plano de testes e a matriz de rastreabilidade. A contribuição científica esperada deverá ser examinada por meio das evidências produzidas ao longo da pesquisa, respeitando as limitações de escopo e os recursos disponíveis. Não se pretende, nesta etapa, afirmar a eficácia de uma solução cuja implementação e avaliação ainda necessitam de comprovação.

## Referências

ADAMOPOULOU, Eleni; MOUSSIADES, Lefteris. An overview of chatbot technology. In: MAGLOGIANNIS, I. et al. (ed.). *Artificial intelligence applications and innovations*. Cham: Springer, 2020. p. 373–383. DOI: https://doi.org/10.1007/978-3-030-49186-4_31.

BRASIL. *Lei nº 13.709, de 14 de agosto de 2018*. Lei Geral de Proteção de Dados Pessoais (LGPD). Brasília, DF: Presidência da República, 2018. Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm. Cópia do texto compilado disponibilizada com data de 24 jun. 2026.

CALDARINI, Guendalina; JAF, Sardar; MCGARRY, Kenneth. A literature survey of recent advances in chatbots. *Information*, [s. l.], v. 13, n. 1, art. 41, 2022. DOI: https://doi.org/10.3390/info13010041.

HEVNER, Alan R.; MARCH, Salvatore T.; PARK, Jinsoo; RAM, Sudha. Design science in information systems research. *MIS Quarterly*, [s. l.], v. 28, n. 1, p. 75–105, 2004.

PEFFERS, Ken; TUUNANEN, Tuure; ROTHENBERGER, Marcus A.; CHATTERJEE, Samir. A design science research methodology for information systems research. *Journal of Management Information Systems*, [s. l.], v. 24, n. 3, p. 45–77, 2008. DOI: https://doi.org/10.2753/MIS0742-1222240302.

SOMMERVILLE, Ian. *Software engineering*. 10. ed. global. Harlow: Pearson Education, 2016.

---

## Notas de controle da documentação (não integrar ao capítulo do relatório)

- Base documental: `MATRIZ_BIBLIOGRAFICA.md`, `FICHAMENTOS_CIENTIFICOS.md` e os seis materiais bibliográficos em PDF disponibilizados. Trata-se de fundamentação narrativa preliminar, não de revisão sistemática nem de levantamento exaustivo da literatura atual.
- As citações são indiretas, no sistema autor-data. A apresentação das referências segue o padrão ABNT em Markdown; a diagramação e eventuais particularidades do modelo institucional devem ser revisadas antes da submissão.
- A chamada Peffers et al. (2008) utiliza o ano de copyright do PDF, cuja edição é inverno 2007–2008, mantendo consistência com os fichamentos.
- A fonte da LGPD é uma cópia local datada de 24/06/2026. Não houve consulta online nesta entrega; conferir a redação vigente e inserir a data real de acesso à fonte oficial quando consultada.
- Os mecanismos de resposta, critérios de avaliação e controles de privacidade são propostas que devem ser validadas com a orientação e a equipe.
- A seção de usabilidade utiliza o referencial de avaliação de Caldarini et al. (2022); recomenda-se complementar com bibliografia específica após leitura das fontes pertinentes.
- A numeração do capítulo e a descrição do subprojeto deverão ser ajustadas ao modelo oficial do relatório.
- A elaboração deste documento não demonstra aprovação institucional, implementação do chatbot, execução dos testes ou publicação de commits no GitHub.
- Próxima entrega sugerida: `REQUISITOS.md`, com identificação, origem, prioridade, critérios de aceitação e situação de validação dos requisitos.
