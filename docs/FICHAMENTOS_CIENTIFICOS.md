# Fichamentos científicos — Chatbot AGINOV/UNEMAT

**Etapa:** Sprint 1 — fundamentação científica  
**Data:** 01/12/2026  
**Versão:** 0.1 — fichamentos de conteúdo, para revisão acadêmica

Os seis fichamentos abaixo sintetizam seções relevantes dos materiais disponibilizados. As sínteses são paráfrases; as aplicações são propostas para a IC, não conclusões dos autores sobre a AGINOV. As páginas correspondem à numeração impressa dos trabalhos, exceto a LGPD, identificada por artigos e páginas do PDF.

## B01 — Adamopoulou e Moussiades (2020)

**Referência:** ADAMOPOULOU, Eleni; MOUSSIADES, Lefteris. An overview of chatbot technology. In: MAGLOGIANNIS, I. et al. (ed.). *Artificial Intelligence Applications and Innovations*. Cham: Springer, 2020. p. 373–383. DOI: https://doi.org/10.1007/978-3-030-49186-4_31.  
**Natureza:** capítulo de revisão introdutória.  
**Palavras-chave:** chatbot; arquitetura; inteligência artificial; NLU; aprendizagem de máquina.

### Objetivo e abordagem
O capítulo oferece uma visão histórica e conceitual dos chatbots, discute motivações de uso, apresenta classificações e descreve componentes de uma arquitetura geral. Não se trata de experimento comparativo específico sobre atendimento universitário.

### Síntese de conteúdo
Nas seções 4 e 5, os autores apresentam técnicas de correspondência de padrões, conceitos de processamento de linguagem natural e critérios de classificação, incluindo domínio e método de geração de respostas. As respostas por regras são definidas previamente e podem apresentar dificuldades diante de erros de escrita e variações de entrada. A recuperação seleciona respostas candidatas disponíveis em um índice, enquanto a abordagem generativa produz texto novo e envolve desafios de construção e treinamento (p. 376–379).

A seção 6 descreve uma arquitetura com interpretação da entrada, recuperação de dados ou execução de ações, produção da resposta e gerenciamento do diálogo. O projeto requer representação adequada do conhecimento e uma estratégia para situações em que a entrada não é compreendida (p. 379–380).

### Aplicação proposta à IC
- Delimitar o chatbot ao domínio informacional da AGINOV e manter respostas sustentadas por fontes oficiais.
- Modelar entradas, reconhecimento da intenção, consulta à FAQ, resposta e fallback.
- Testar erros de digitação, paráfrases e perguntas fora do escopo.

### Análise crítica
A classificação oferece um referencial para escolhas arquiteturais, mas não determina a tecnologia ideal nem comprova a eficácia do nosso protótipo. A seleção de mecanismos simples é uma decisão de viabilidade do projeto.

**Entregas relacionadas:** requisitos, base FAQ, fluxo conversacional e casos de teste.  
**Leitura de referência:** seções 4–6, p. 376–380.

## B02 — Caldarini, Jaf e McGarry (2022)

**Referência:** CALDARINI, Guendalina; JAF, Sardar; MCGARRY, Kenneth. A literature survey of recent advances in chatbots. *Information*, v. 13, n. 1, art. 41, 2022. DOI: https://doi.org/10.3390/info13010041.  
**Natureza:** artigo de revisão de literatura.  
**Palavras-chave:** agentes conversacionais; modelagem de diálogos; avaliação; processamento de linguagem natural.

### Objetivo e abordagem
O estudo examina métodos de implementação, conjuntos de dados, aplicações e avaliação de chatbots. Os autores relatam a revisão de 316 artigos selecionados e agrupam os temas em categorias de análise (seção 3 e p. 7).

### Síntese de conteúdo
A revisão distingue abordagens baseadas em regras das abordagens baseadas em inteligência artificial, subdividindo estas últimas em recuperação de informações e geração de respostas. Identifica limitações de dependência de domínio, necessidade de dados e complexidade dos modelos (seção 4.1).

A seção 4.3 destaca que a avaliação depende da finalidade do chatbot. A avaliação humana pode considerar efetividade, eficiência, clareza e satisfação, mas exige recursos e está sujeita a vieses. Medidas automáticas, como F-score e métricas de sobreposição textual, capturam aspectos específicos e podem não refletir adequadamente a qualidade de respostas semanticamente equivalentes (p. 12–14). Na discussão e conclusão, a falta de um quadro comum de avaliação é apresentada como limitação da literatura examinada (p. 16–18).

### Aplicação proposta à IC
- Elaborar um conjunto de perguntas com respostas esperadas verificadas em fontes oficiais.
- Definir critérios de correção, cobertura, encaminhamento seguro e tempo de resposta.
- Planejar avaliação de usabilidade e satisfação, se houver autorização e condições.

### Análise crítica
O artigo sintetiza o cenário da literatura até sua publicação em 2022; não deve ser tratado como levantamento atualizado de tecnologias em 2026. Métricas de modelos generativos não precisam ser adotadas indistintamente para um chatbot de FAQ. O instrumento de avaliação local deverá ser definido e justificado.

**Entregas relacionadas:** fundamentação, plano de testes e avaliação.  
**Leitura de referência:** seções 3, 4.1, 4.3 e 6–7.

## B03 — Hevner et al. (2004)

**Referência:** HEVNER, Alan R.; MARCH, Salvatore T.; PARK, Jinsoo; RAM, Sudha. Design science in information systems research. *MIS Quarterly*, v. 28, n. 1, p. 75–105, 2004.  
**Natureza:** ensaio metodológico com exemplos de pesquisas.  
**Palavras-chave:** design science; artefato; rigor; relevância; avaliação.

### Objetivo e abordagem
O artigo apresenta um quadro conceitual para a Design Science em sistemas de informação e estabelece diretrizes para a construção e avaliação de artefatos. Os artefatos podem assumir a forma de construtos, modelos, métodos ou instanciações (p. 77).

### Síntese de conteúdo
A DSR procura adquirir conhecimento sobre problemas e soluções pela construção e aplicação de artefatos. As sete diretrizes apresentadas na tabela 1 (p. 83) são:

1. Design como artefato.
2. Relevância do problema.
3. Avaliação do artefato.
4. Contribuições da pesquisa.
5. Rigor da pesquisa.
6. Design como processo de busca.
7. Comunicação da pesquisa.

O rigor exige métodos adequados de construção e avaliação; a relevância conecta a solução a um problema organizacional. A contribuição deve ser demonstrável, e a avaliação deve produzir evidências de utilidade, qualidade ou eficácia.

### Aplicação proposta à IC
Documentar o problema institucional com evidências; vincular os requisitos aos objetivos; construir modelos e, quando disponível, avaliar a instanciação do chatbot; registrar a contribuição, as decisões e as limitações; comunicar os resultados em relatório.

### Análise crítica
Um protótipo funcional não equivale automaticamente a uma contribuição científica. É necessário justificar o problema, as escolhas de projeto e os procedimentos de avaliação. Os autores não exigem que o artefato seja um sistema institucional completo em produção (p. 83).

**Entregas relacionadas:** metodologia, requisitos, modelos, evidências de avaliação e relatório.  
**Leitura de referência:** p. 75–77, 82–85; tabela 1.

## B04 — Peffers et al. (2007/2008)

**Referência:** PEFFERS, Ken; TUUNANEN, Tuure; ROTHENBERGER, Marcus A.; CHATTERJEE, Samir. A design science research methodology for information systems research. *Journal of Management Information Systems*, v. 24, n. 3, p. 45–77, inverno 2007–2008. DOI: https://doi.org/10.2753/MIS0742-1222240302.  
**Natureza:** artigo metodológico com demonstração por casos.  
**Palavras-chave:** DSRM; artefato; metodologia; demonstração; avaliação.

### Objetivo e abordagem
O estudo propõe uma metodologia de pesquisa em Design Science com um modelo de processo e uma estrutura de comunicação. Os autores demonstram sua aplicação em quatro estudos de caso.

### Síntese e adaptação ao projeto

| Atividade DSRM | Aplicação proposta à IC |
|---|---|
| Identificação do problema e motivação | Registrar necessidades informacionais da AGINOV e justificar o chatbot |
| Definição dos objetivos da solução | Estabelecer funcionalidades, restrições e critérios de avaliação |
| Projeto e desenvolvimento | Especificar requisitos, modelar interações e colaborar com o protótipo |
| Demonstração | Executar cenários representativos no artefato disponível |
| Avaliação | Comparar resultados observados aos objetivos e critérios definidos |
| Comunicação | Registrar evidências, contribuições e limitações no relatório |

A demonstração evidencia a aplicação do artefato a instâncias do problema; a avaliação mede em que grau ele atende aos objetivos. O processo admite pontos de entrada e iterações, não impondo uma sequência rígida (p. 52–56).

### Análise crítica
O modelo oferece uma estrutura para organizar a IC, mas o cronograma mensal e o conjunto de entregas precisam ser definidos conforme o contexto. Elaborar testes não comprova sua execução; a avaliação empírica permanece condicionada à disponibilidade do artefato.

**Entregas relacionadas:** plano de pesquisa, critérios de aceitação, demonstração, avaliação e relatório.  
**Leitura de referência:** figura 1 e p. 52–56.  
**Nota bibliográfica:** a edição é identificada como inverno 2007–2008; a matriz utiliza a chamada Peffers et al. (2008), de acordo com o copyright do PDF.

## B05 — Sommerville (2016)

**Referência:** SOMMERVILLE, Ian. *Software engineering*. 10. ed. global. Harlow: Pearson Education, 2016.  
**Natureza:** livro de engenharia de software; fichamento temático de capítulos selecionados.  
**Palavras-chave:** engenharia de requisitos; modelagem; arquitetura; verificação; validação; testes.

### Objetivo e abordagem
Os capítulos selecionados apresentam conceitos e práticas de especificação, modelagem e testes de software, aplicáveis a diferentes sistemas e processos de desenvolvimento.

### Síntese de conteúdo
No capítulo 4, requisitos descrevem serviços e restrições de um sistema. Os funcionais especificam serviços, reações a entradas e comportamentos; os não funcionais expressam restrições e propriedades do sistema. A engenharia de requisitos envolve descoberta, análise, especificação, validação e gestão de mudanças. A validação busca identificar requisitos inadequados antes que gerem retrabalho (p. 102, 105–111, 129–130).

O capítulo 5 aborda modelos de contexto, interação, estrutura e comportamento. Os modelos servem para representar aspectos do sistema e facilitar a compreensão e a comunicação (p. 138–166).

No capítulo 8, os testes buscam demonstrar atendimento aos requisitos e encontrar defeitos. O autor discute testes durante o desenvolvimento, testes de versão, testes com usuários e regressão. Para software sob encomenda, indica a necessidade de pelo menos um teste associado a cada requisito (p. 227).

### Aplicação proposta à IC
- Identificar RF e RNF, origem, prioridade, critérios de aceitação e situação de validação.
- Construir casos de uso e fluxo comportamental.
- Vincular requisitos a casos de teste, registrar resultados esperados e, quando executados, resultados observados.
- Usar entradas sintéticas para testar respostas, fallback e restrições de privacidade.

### Análise crítica
O livro oferece técnicas gerais de engenharia de software, não um método específico de avaliação de chatbots. Os testes devem combinar esses fundamentos com métricas informacionais e critérios locais.

**Entregas relacionadas:** requisitos, modelagem, plano de testes, matriz de rastreabilidade e relatório de testes.  
**Leitura de referência:** capítulos 4, 5 e 8; especialmente p. 102, 105, 129 e 227.

## B06 — Brasil (2018): Lei Geral de Proteção de Dados Pessoais

**Referência:** BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD). Brasília, DF: Presidência da República, 2018. Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm. Cópia disponibilizada com data de 24 jun. 2026.  
**Natureza:** fichamento normativo.  
**Palavras-chave:** dados pessoais; finalidade; necessidade; transparência; segurança; poder público.

### Objeto e síntese normativa
A lei disciplina o tratamento de dados pessoais, inclusive em meios digitais (art. 1º). O art. 5º define conceitos como dados pessoais, dados sensíveis, anonimização e agentes de tratamento. O art. 6º estabelece princípios, entre eles finalidade, adequação, necessidade, transparência, segurança, prevenção e responsabilização. O art. 7º trata das hipóteses de tratamento; o art. 23 dispõe sobre condições do tratamento pelo poder público. O art. 46 estabelece a adoção de medidas técnicas e administrativas de proteção dos dados pessoais.

### Aplicação proposta à IC
- Não exigir CPF, RG, senha ou dados bancários para consultas informacionais.
- Exibir orientação para que o usuário não envie informações pessoais.
- Evitar armazenar mensagens brutas desnecessárias. Se houver registro de perguntas sem resposta, propor filtragem ou descarte de identificadores, controle de acesso e retenção limitada.
- Definir com os responsáveis institucionais finalidade, base legal aplicável, responsabilidades e descarte antes de tratar dados reais.
- Utilizar entradas sintéticas nos testes técnicos iniciais.

### Análise crítica
Não solicitar dados não elimina o risco de recebimento espontâneo de informações pessoais. A anonimização exige cuidado: remover apenas o nome não garante a impossibilidade de identificação. A adoção das medidas propostas não constitui certificação de conformidade. A legislação vigente e os procedimentos institucionais devem ser confirmados antes de coleta e implantação. O tratamento para fins exclusivamente acadêmicos possui disciplina específica no art. 4º, II, b, sem dispensar a análise dos arts. 7º e 11 conforme o texto disponibilizado.

**Entregas relacionadas:** RNF de privacidade, regras de registro, análise de riscos e casos de teste.  
**Leitura de referência:** arts. 1º, 4º–7º, 11, 23 e 46; especialmente p. 1–4, 10 e 14 do PDF.

## Síntese integradora e próximos passos

As fontes se complementam: B01 e B02 fundamentam o domínio e a avaliação conversacional; B03 e B04 fundamentam a pesquisa tecnológica; B05 oferece os instrumentos de engenharia de software; B06 orienta o tratamento de dados. A etapa seguinte é converter essas contribuições em requisitos verificáveis e relacioná-los às fontes institucionais, à modelagem e ao plano de testes.

**Limite desta entrega:** estes fichamentos são minutas produzidas a partir de seções relevantes dos seis materiais. Não representam leitura integral do livro de Sommerville, revisão sistemática, validação da orientação, execução de testes ou entrega já registrada no Git.
