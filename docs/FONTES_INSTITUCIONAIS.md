# Levantamento de fontes institucionais — Chatbot AGINOV

| Campo | Informação |
| --- | --- |
| Versão | 0.1 — minuta para validação |
| Data da consulta documental | 01/12/2026 |
| Projeto | Chatbot AGINOV/UNEMAT |
| Subprojeto | Chatbot AGINOV — Análise de requisitos, projeto e testes |
| Etapa | Sprint 2 — Requisitos e fontes institucionais |
| Documento de referência | [REQUISITOS.md, main, versão 0.1](https://github.com/walkermooore/chatbot-aginov/blob/main/docs/REQUISITOS.md) |
| Situação | Inventário preliminar; nenhuma resposta ou canal está aprovado para operação por esta entrega |

## 1. Objetivo

Identificar fontes públicas oficiais para subsidiar a base de conhecimento do protótipo, estabelecer a origem verificável das informações e reduzir o risco de respostas sem fundamento ou desatualizadas. O levantamento complementa a especificação de requisitos publicada no repositório e prepara a modelagem e a avaliação do artefato. Na perspectiva da Design Science Research (Peffers et al., 2007/2008), trata-se de insumo para a definição da solução e seu projeto, não de demonstração ou avaliação concluída.

O inventário cobre informações gerais da agência, proteção de criações, transferência de tecnologia, empreendedorismo, serviços, parcerias, editais e canais de atendimento. Não demonstra a frequência das perguntas dos usuários: os temas são demandas candidatas derivadas de análise documental, ainda não confirmadas por entrevistas ou registros de atendimento.

## 2. Procedimento de levantamento

1. Consultar a especificação de requisitos na branch `main` e identificar as regras de origem, revisão, elegibilidade e encaminhamento.
2. Localizar páginas em `aginov.unemat.br` e `unemat.br`, priorizando conteúdo institucional com assunto explícito.
3. Abrir as páginas localizadas, examinar o conteúdo textual acessível e registrar URL, título, tema, escopo útil e restrições.
4. Comparar páginas sobre o mesmo assunto quando disponíveis; registrar divergências e lacunas, sem corrigi-las por suposição.
5. Classificar as páginas por uso pretendido e relacioná-las aos requisitos.
6. Submeter as respostas derivadas e os canais de atendimento à revisão institucional antes de autorizar sua utilização.

**Critérios de inclusão:** domínio institucional, pertinência ao escopo, conteúdo identificável e possibilidade de rastrear o assunto até a página original. **Critérios de exclusão:** conteúdo de preenchimento, página sem descrição suficiente ou informação sem suporte verificável. Fontes oficiais com conteúdo histórico, normativo ou volátil podem ser mantidas somente para consulta e encaminhamento.

A consulta utilizou as versões textuais disponibilizadas pela busca e abertura das páginas, que podem estar indexadas em datas anteriores. Não foi feita verificação operacional de formulários, teste de entrega de e-mail, ligação telefônica, download de todos os anexos ou auditoria jurídica. A data de consulta não é a data de atualização da fonte e não substitui a revisão institucional.

## 3. Inventário de fontes

Todos os registros abaixo foram consultados em **01/12/2026**. A classificação é proposta pelo levantamento:

- **C — candidata:** conteúdo substantivo para redigir FAQ preliminar; exige revisão antes de publicação.
- **E — encaminhamento:** uso prioritário como referência documental, histórica ou de navegação; não copiar regras, prazos ou detalhes sem conferir documentos vigentes.
- **X — excluída:** não utilizar como suporte factual no estado observado.

O código `FI` identifica a fonte de modo estável, sem substituir a URL. Todos os itens de FAQ derivados começam em `draft`, inclusive aqueles baseados em fontes C.

| ID | Fonte e URL | Tema | Evidência documental resumida | Classe | Restrição / ação necessária |
| --- | --- | --- | --- | --- | --- |
| FI01 | [AGINOV — página inicial](https://aginov.unemat.br/) | Institucional; eixos | Missão e três eixos de atuação; acesso aos canais da agência. | C | Usar para orientação geral; não copiar indicadores sem período de referência. |
| FI02 | [Sobre a AGINOV](https://aginov.unemat.br/sobre) | Institucional; público | Identifica a agência como NIT da UNEMAT, vinculada à PRPPG, e descreve apoio à comunidade acadêmica e externa. | C | Não converter a menção histórica à resolução em afirmação de vigência atual. |
| FI03 | [Contato](https://aginov.unemat.br/contato) | Atendimento | Publica e-mail institucional e telefone de contato, além de formulário externo. | C | E-mail corroborado em outros portais; confirmar telefone e canal de fallback com a AGINOV. |
| FI04 | [O que fazemos](https://unemat.br/site/aginov/o-que-fazemos) | Serviços; empreendedorismo | Descreve atribuições de proteção de criações, apoio a projetos, parcerias, incubação e empresas juniores. | C | Atribuição geral não implica concessão automática de serviço. |
| FI05 | [Propriedade intelectual](https://aginov.unemat.br/propriedade-intelectual) | PI | Apresenta as atividades de proteção de ativos intelectuais e sua relação com a transferência de tecnologia. | C | Limitar a orientação introdutória; não julgar titularidade ou direito a benefícios. |
| FI06 | [Patentes](https://unemat.br/site/aginov/propriedade-intelectual) | PI; patentes | Distingue patente de invenção e modelo de utilidade. | C | Não reproduzir prazos legais nem avaliar patenteabilidade sem revisão específica. |
| FI07 | [Programa de computador](https://unemat.br/site/aginov/inventores-independentes) | PI; software | Descreve registro de software perante o INPI e menciona o sistema e-Software. | C | URL com nome diferente do título exibido; não presumir fluxo para inventor independente. |
| FI08 | [Marca](https://unemat.br/site/aginov/marca) | PI; marcas | Explica a função distintiva da marca. | C | Não informar taxas, prazos ou elegibilidade de registro sem validação específica. |
| FI09 | [Formulários](https://unemat.br/site/aginov/formularios) | Documentos; PI | Lista formulários para invenção, modelo de utilidade, software, marca, cultivar, desenho industrial e requerimentos. | C | Listagem consultada; anexos não inspecionados; datas de 2021 e 2023 exigem confirmação de versão. |
| FI10 | [Transferência de tecnologia](https://unemat.br/site/aginov/transferencia-de-tecnologia) | Tecnologia | Apresenta a possibilidade de licenciamento de ativos da UNEMAT mediante negociação com a agência. | C | Não prometer disponibilidade, exclusividade ou condições comerciais. |
| FI11 | [Portfólio de tecnologias](https://aginov.unemat.br/portfolio-tecnologico) | Tecnologia; portfólio | Permite localizar tecnologias por áreas de aplicação. | C | Verificar cada ativo e sua disponibilidade antes de responder sobre licenciamento específico. |
| FI12 | [Vitrine tecnológica](https://unemat.br/site/aginov/vitrine-tecnologica) | Tecnologia; portfólio | Lista edições do portfólio, incluindo a edição 2024–2025, publicada em 11/09/2025. | C | Apenas a página de listagem foi examinada; PDFs não analisados. |
| FI13 | [Serviços técnicos especializados](https://unemat.br/site/aginov/servicos-tecnicos-especializados) | Serviços | Prevê possibilidade de prestação de serviços técnicos e apoio a criadores independentes. | C | Não garantir atendimento, gratuidade, prazo ou disponibilidade. |
| FI14 | [Alianças estratégicas](https://aginov.unemat.br/aliancas-estrategicas) | Parcerias; inovação | Descreve cooperação da universidade com organizações e apoio à formalização de parcerias. | C | Não apresentar parcerias específicas como aprovadas. |
| FI15 | [Pesquisa, Desenvolvimento e Inovação — PD&I](https://unemat.br/site/aginov/pesquisa-desenvolvimento-e-inovacao-pdi) | Parcerias; inovação | Indica instrumentos de cooperação para PD&I, como acordos e convênios. | C | Encaminhar a análise de instrumentos à equipe competente. |
| FI16 | [Ecossistema de inovação](https://unemat.br/site/aginov/ecossistema-de-inovacao) | Empreendedorismo | Descreve ambientes de inovação, incubadoras, laboratórios e empresas vinculadas ao ecossistema universitário. | C | Não afirmar vagas, locais ou programas em funcionamento sem confirmação. |
| FI17 | [Editais da UNEMAT](https://unemat.br/editais) | Editais | Portal institucional para localizar processos seletivos e chamadas. | E | Não reproduzir prazos ou status de inscrições em FAQ estática. |
| FI18 | [Editais e chamadas internas — PRPPG 2026](https://unemat.br/pro-reitoria/prppg/ano-2026) | Editais; bolsas | Listagem anual com publicações de pesquisa e inovação. | E | Conferir edital integral, retificações e calendário; não usar selo da listagem como prova de inscrição aberta. |
| FI19 | [Iniciação em inovação tecnológica — PRPPG](https://unemat.br/pro-reitoria/prppg/iniciacao-em-desenvolvimento-tecnologico-e-inovacao) | Bolsas; histórico | Reúne chamadas, anexos e resultados de anos anteriores. | E | Usar apenas como referência histórica ou navegação; não inferir regras de 2026. |
| FI20 | [Normativas e resoluções](https://unemat.br/site/aginov/normativas-e-resolucoes) | Normas | Indexa a Resolução 043/2019–CONSUNI e legislação relativa a inovação e PI. | E | Não houve auditoria de vigência, alterações ou revogações; documentos integrais não examinados. |
| FI21 | [Documentos — portal AGINOV](https://aginov.unemat.br/documentos) | Documentos | Exibe formulário de desenho industrial na listagem consultada. | E | Cobertura parcial em relação a FI09; não presumir inexistência dos demais formulários. |
| FI22 | [Inovação e empreendedorismo — portal AGINOV](https://aginov.unemat.br/inovacao-empreendedorismo) | Empreendedorismo | Página apresenta texto provisório de preenchimento (Lorem ipsum). | X | Excluir como fonte factual; utilizar FI01, FI04 e FI16. |
| FI23 | [Serviços — portal AGINOV](https://aginov.unemat.br/servicos) | Serviços | A representação textual consultada não trouxe descrição substantiva de serviços. | X | Não utilizar para fatos; consultar FI04 e FI13 e pedir confirmação institucional. |

**Resultado documental:** 23 páginas catalogadas, sendo 16 candidatas à redação, 5 de encaminhamento e 2 excluídas como fonte factual. Nenhuma equivale a um item `approved` da FAQ.

## 4. Achados e divergências

| Registro | Evidência observada | Tratamento proposto |
| --- | --- | --- |
| D01 — contatos | FI01 e FI03 apresentam `aginov@unemat.br` e `(65) 98120-0203`. Páginas do portal geral, como FI10 e FI13, apresentam o mesmo e-mail, mas outros números, com formatação divergente. | Priorizar e-mail e link FI03 como candidatos a encaminhamento. Confirmar os telefones com a agência antes de incluí-los na FAQ. Não identificar automaticamente o número como WhatsApp. |
| D02 — formulários | FI09 lista documentos publicados em 2021 e 2023; FI21 apresenta uma listagem mais limitada. | Usar FI09 como referência de localização; confirmar os arquivos e versões em vigor, sem criar checklist de documentos obrigatórios. |
| D03 — conteúdo provisório | FI22 contém texto de preenchimento; FI23 não oferece conteúdo suficiente na versão textual examinada. | Excluir ambas da base factual. Não inferir que a agência deixou de oferecer serviços; usar fontes alternativas. |
| D04 — normas | FI02 menciona criação em 2019; FI20 referencia a Resolução 043/2019–CONSUNI e legislação setorial. | Registrar como evidência histórica ou índice. Confirmar versão vigente e eventuais alterações antes de responder sobre direitos, obrigações ou prazos. |
| D05 — editais | FI17–FI19 têm informações temporais, incluindo registros históricos. | Encaminhar à publicação oficial. Se futuramente forem incluídas respostas sobre edital específico, revisar documento integral, anexos, retificações e data-limite. |
| D06 — portfólio | FI11 é catálogo navegável; FI12 lista edições datadas. | Não assumir que tecnologia listada permanece disponível; encaminhar a negociação à agência. |
| D07 — indicadores e públicos | FI01 divulga indicadores e FI02 apresenta públicos e áreas de apoio, mas isso não constitui levantamento de frequência das dúvidas. | Não usar contagens institucionais como métricas do chatbot ou evidência de demanda específica. |

## 5. Matriz de temas e rastreabilidade

Os identificadores de requisito abaixo preservam os do `REQUISITOS.md` v0.1. A matriz estabelece relações propostas de conteúdo; não comprova que os requisitos já foram implementados.

| Tema candidato | Fontes | Requisitos diretamente apoiados | Evidência futura |
| --- | --- | --- | --- |
| Institucional e público atendido | FI01, FI02, FI04 | RF02, RF03, RF10, RF11 | FAQ com definição da agência e limites de atuação |
| Atendimento e encaminhamento | FI03, FI01 | RF05, RF06, RF10, RF11 | Canal validado e cenário CT-RF06 |
| Propriedade intelectual e modalidades | FI05–FI09, FI20 | RF02, RF03, RF10, RF11 | Perguntas revisadas sobre PI, marca, software e patente |
| Formulários e documentos | FI09, FI21 | RF02, RF06, RF10, RF11 | Links de referência e controle de versão |
| Transferência e licenciamento | FI10–FI12 | RF02, RF03, RF06, RF10, RF11 | Orientações gerais sem decisão comercial |
| Serviços e parcerias | FI04, FI13–FI15 | RF02, RF03, RF06, RF10, RF11 | Informações de escopo e encaminhamento |
| Empreendedorismo e inovação | FI01, FI04, FI16 | RF02, RF03, RF10, RF11 | Categoria de inovação e empreendedorismo |
| Editais e bolsas | FI17–FI19 | RF05, RF06, RF10, RF11 | Encaminhamento e testes de conteúdo temporal |

### 5.1 Controles transversais

| Requisito / regra | Aplicação no inventário | Teste previsto (não executado) |
| --- | --- | --- |
| RF02, RN01 | Restringir respostas a itens aprovados e sustentados por fontes pertinentes. | CT-RF02 |
| RF03 | Usar categorias candidatas, sujeitas à validação. | CT-RF03 |
| RF05, RN02–RN03 | Empregar fallback quando faltar suporte ou houver ambiguidade. | CT-RF05 |
| RF06, RN03 | Utilizar apenas canal de encaminhamento validado. | CT-RF06 |
| RF07, RN05 | Revisão e manutenção por responsáveis autorizados. | CT-RF07 |
| RF10, RN06 | Guardar título, URL e data efetiva de revisão; exibir origem na resposta. | CT-RF10 |
| RF11, RN01 | Impedir recuperação de rascunhos, expirados e arquivados. | CT-RF11 |
| RF12 | Detectar falta de metadados e possíveis duplicidades. | CT-RF12 |
| RNF06 | Avaliar adequação das respostas por gabarito e protocolo aprovados. | CT-RNF06 |
| RNF09 | Identificar versão da base e vínculo item–fonte. | CT-RNF09 |
| RNF01, RNF10, RN04 | Não coletar dados pessoais nem armazenar texto bruto no levantamento ou na FAQ. | CT-RNF01, CT-RNF10 |
| RN09–RN10 | Separar corpus de ajuste e avaliação e obter autorizações pertinentes. | Plano de testes |

Os requisitos de interface, disponibilidade, desempenho, acessibilidade, segurança técnica e feedback não podem ser comprovados por páginas institucionais. Serão tratados nos artefatos e testes correspondentes.

## 6. Insumos para a primeira FAQ

A tabela apresenta 24 intenções candidatas, não perguntas frequentes observadas empiricamente. Cada linha orienta a futura redação; não é resposta final. `Q` é identificador provisório de intenção, distinto dos IDs do banco e dos casos de teste.

| ID | Categoria proposta | Pergunta candidata | Fonte(s) | Estratégia inicial |
| --- | --- | --- | --- | --- |
| Q01 | Institucional | O que é a AGINOV? | FI02 | Definição geral |
| Q02 | Institucional | Qual é a missão da agência? | FI01, FI02 | Síntese institucional |
| Q03 | Institucional | Quais são os eixos de atuação? | FI01, FI02 | Apresentar eixos |
| Q04 | Institucional | A comunidade externa pode procurar a AGINOV? | FI02 | Orientação geral, sem promessa de elegibilidade |
| Q05 | Atendimento | Como entrar em contato? | FI03 | Canal validado antes de uso |
| Q06 | Propriedade intelectual | O que é propriedade intelectual? | FI05 | Conceito introdutório |
| Q07 | Propriedade intelectual | Que tipos de criação podem receber orientação? | FI05 | Tipos citados na fonte |
| Q08 | Propriedade intelectual | O que é uma patente? | FI06 | Conceito geral |
| Q09 | Propriedade intelectual | Qual a diferença entre invenção e modelo de utilidade? | FI06 | Distinção geral |
| Q10 | Propriedade intelectual | O que é registro de software? | FI07 | Conceito e encaminhamento |
| Q11 | Propriedade intelectual | O que é uma marca? | FI08 | Conceito geral |
| Q12 | Documentos | Onde encontro o formulário de software? | FI09 | Link da listagem, sem presumir versão vigente |
| Q13 | Documentos | Onde encontro os formulários de invenção e modelo de utilidade? | FI09 | Link da listagem |
| Q14 | Documentos | Onde encontro o formulário de marca? | FI09 | Link da listagem |
| Q15 | Documentos | Onde encontro formulários de cultivar e desenho industrial? | FI09, FI21 | Link da listagem |
| Q16 | Tecnologia | Como uma empresa pode procurar tecnologias da UNEMAT? | FI10, FI11 | Orientação sobre catálogo e negociação |
| Q17 | Tecnologia | Onde consultar o portfólio tecnológico? | FI11, FI12 | Link institucional |
| Q18 | Tecnologia | Como solicitar licenciamento de uma tecnologia? | FI10, FI03 | Encaminhar à agência |
| Q19 | Serviços | A universidade oferece serviços técnicos especializados? | FI13 | Possibilidade, sem garantia de prestação |
| Q20 | Serviços | Inventores independentes podem buscar apoio? | FI13, FI03 | Orientação e encaminhamento |
| Q21 | Parcerias | Como buscar parceria de PD&I com a UNEMAT? | FI14, FI15, FI03 | Orientação e encaminhamento |
| Q22 | Empreendedorismo | A AGINOV apoia incubação, startups ou empresas juniores? | FI04, FI16 | Atribuição geral |
| Q23 | Empreendedorismo | O que é o ecossistema de inovação da UNEMAT? | FI16 | Explicação geral |
| Q24 | Editais | Onde consultar oportunidades e editais de inovação? | FI17, FI18 | Links oficiais, sem afirmar inscrições abertas |

Para perguntas sobre situação individual, custos, concessão de direitos, exigências específicas, inscrições abertas, documentos confidenciais ou datas de processos, aplicar encaminhamento humano ou fallback até que exista fonte adequada e conteúdo aprovado.

## 7. Controle de revisão e atualização

O fluxo abaixo detalha uma proposta compatível com o modelo de conhecimento descrito no `REQUISITOS.md`, seção 7.

| Campo | Finalidade |
| --- | --- |
| `source_id` | Identificador FI estável no inventário |
| `source_title`, `source_url` | Título e URL institucional |
| `accessed_at` | Data em que a fonte foi consultada |
| `source_locator` | Seção, subtítulo ou localização textual da evidência |
| `category`, `question`, `answer` | Conteúdo candidato da FAQ |
| `reviewed_at`, `reviewed_by` | Data e responsável pela revisão efetivamente realizada; vazios enquanto pendentes |
| `status` | `draft`, `approved`, `expired` ou `archived` |
| `valid_until` | Prazo de validade, quando definido |
| `notes` | Restrições, divergências e justificativa da decisão |

Os nomes dos campos são uma proposta de intercâmbio documental, não uma alteração do contrato da API ou do esquema do banco. Para múltiplas fontes, guardar os vínculos em registro associado ou conforme a arquitetura aprovada. O responsável institucional ainda deverá ser designado; não preencher sua identificação ficticiamente.

**Fluxo proposto:** `draft` → revisão de conteúdo e fonte → `approved` somente após autorização e campos completos → `expired` quando perder validade → nova revisão ou `archived`. Ao detectar link indisponível, divergência relevante ou mudança de procedimento, bloquear o uso da resposta até nova revisão, mesmo que a periodicidade programada ainda não tenha vencido.

Periodicidade sugerida (a aprovar): conteúdos estáveis a cada 90 dias; canais e formulários a cada 30 dias; editais específicos antes de qualquer publicação ou atualização, respeitando datas e retificações. No MVP, privilegiar links de encaminhamento em vez de armazenar prazos de editais. Nenhuma periodicidade substitui revisão quando surgir evidência de alteração.

O formulário externo da AGINOV (FI03) solicita campos de identificação. O chatbot não deve replicar esses campos, nem receber ou transmitir documentos do usuário; poderá apenas direcioná-lo ao canal oficial validado. Evitar guardar dados pessoais, credenciais, documentos de invenções ou informações não públicas no Git.

## 8. Validação e avaliação previstas

Antes de aprovar o conteúdo, o responsável institucional deve confirmar o texto, sua fonte, a atualidade, o público aplicável e o canal de encaminhamento. Registrar parecer, data e eventuais correções. A ausência de parecer mantém o item em `draft`.

| Cenário documental ou técnico | Resultado esperado | Rastreabilidade |
| --- | --- | --- |
| Pergunta suportada por item aprovado e vigente | Resposta consistente com a fonte, título, referência e revisão | CT-RF02, CT-RF10 |
| Resposta candidata ainda em rascunho | Item não retornado como resposta institucional | CT-RF11 |
| Item vencido ou arquivado | Item não elegível | CT-RF11 |
| Fonte ausente ou divergência não resolvida | Bloquear aprovação ou uso conforme política | CT-RF11, CT-RNF09 |
| Solicitação de prazo ou taxa não verificados | Fallback ou encaminhamento validado | CT-RF05, CT-RF06 |
| Pergunta que exige decisão individual | Não decidir; encaminhar | CT-RF05, CT-RF06 |
| Cadastro com campos de origem faltantes | Impedir aprovação; sinalizar inconsistência | CT-RF11, CT-RF12 |

Esses cenários são propostas para detalhamento posterior; nenhum teste funcional foi executado. O indicador de rastreabilidade previsto na seção 8 dos requisitos é a proporção de itens ativos com fonte e revisão válidas, com meta preliminar de 100%. Como não há itens aprovados neste levantamento, o indicador não é aplicável neste momento; não confundir ausência de itens com alcance da meta.

## 9. Pendências e próximos passos

- Confirmar com a AGINOV os canais oficiais, o responsável pela revisão e os procedimentos atuais de proteção de ativos.
- Validar as categorias e as intenções candidatas com a equipe; levantar frequência real das demandas apenas se autorizado.
- Elaborar `FAQ.csv` com conteúdo redigido em linguagem acessível, vínculo FI, URL e estado `draft`.
- Revisar e aprovar uma amostra mínima de itens antes de disponibilizar o protótipo ao público; tamanho e protocolo ainda a definir.
- Elaborar casos de teste e corpus final independente do material utilizado para ajustar o chatbot.
- Versionar este documento e registrar a revisão posterior com evidências no relatório.

## 10. Síntese para o relatório parcial

Em 1º de dezembro de 2026, foi realizado levantamento documental de páginas oficiais da AGINOV e da UNEMAT, articulado à especificação preliminar de requisitos do chatbot. Foram catalogadas 23 páginas, das quais 16 apresentaram conteúdo candidato à elaboração de respostas, 5 foram destinadas à consulta ou ao encaminhamento e 2 foram excluídas como fontes factuais. A análise resultou em uma matriz temática e 24 intenções candidatas para a futura base de conhecimento. Identificaram-se divergências de contatos, limitações de atualização e conteúdo provisório. Os resultados correspondem à fase de levantamento e projeto da solução; a aprovação institucional da FAQ, a implementação e a avaliação experimental permanecem pendentes.

## 11. Referências e registro de consulta

As referências institucionais abaixo correspondem às URLs do inventário. Para páginas sem data de publicação identificada na consulta, utiliza-se `[s. d.]`; datas específicas de documentos listados não foram atribuídas à página que os referencia.

- **FI01.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. AGINOV — página inicial. [S. l.], [s. d.]. Disponível em: <https://aginov.unemat.br/>. Acesso em: 1 dez. 2026.
- **FI02.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Sobre a AGINOV. [S. l.], [s. d.]. Disponível em: <https://aginov.unemat.br/sobre>. Acesso em: 1 dez. 2026.
- **FI03.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Contato. [S. l.], [s. d.]. Disponível em: <https://aginov.unemat.br/contato>. Acesso em: 1 dez. 2026.
- **FI04.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. O que fazemos. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/o-que-fazemos>. Acesso em: 1 dez. 2026.
- **FI05.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Propriedade intelectual. [S. l.], [s. d.]. Disponível em: <https://aginov.unemat.br/propriedade-intelectual>. Acesso em: 1 dez. 2026.
- **FI06.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Patentes. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/propriedade-intelectual>. Acesso em: 1 dez. 2026.
- **FI07.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Programa de computador. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/inventores-independentes>. Acesso em: 1 dez. 2026.
- **FI08.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Marca. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/marca>. Acesso em: 1 dez. 2026.
- **FI09.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Formulários. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/formularios>. Acesso em: 1 dez. 2026.
- **FI10.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Transferência de tecnologia. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/transferencia-de-tecnologia>. Acesso em: 1 dez. 2026.
- **FI11.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Portfólio de tecnologias. [S. l.], [s. d.]. Disponível em: <https://aginov.unemat.br/portfolio-tecnologico>. Acesso em: 1 dez. 2026.
- **FI12.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Vitrine tecnológica. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/vitrine-tecnologica>. Acesso em: 1 dez. 2026.
- **FI13.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Serviços técnicos especializados. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/servicos-tecnicos-especializados>. Acesso em: 1 dez. 2026.
- **FI14.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Alianças estratégicas. [S. l.], [s. d.]. Disponível em: <https://aginov.unemat.br/aliancas-estrategicas>. Acesso em: 1 dez. 2026.
- **FI15.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Pesquisa, Desenvolvimento e Inovação — PD&I. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/pesquisa-desenvolvimento-e-inovacao-pdi>. Acesso em: 1 dez. 2026.
- **FI16.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Ecossistema de inovação. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/ecossistema-de-inovacao>. Acesso em: 1 dez. 2026.
- **FI17.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Editais da UNEMAT. [S. l.], [s. d.]. Disponível em: <https://unemat.br/editais>. Acesso em: 1 dez. 2026.
- **FI18.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Editais e chamadas internas — PRPPG 2026. [S. l.], [s. d.]. Disponível em: <https://unemat.br/pro-reitoria/prppg/ano-2026>. Acesso em: 1 dez. 2026.
- **FI19.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Iniciação em inovação tecnológica — PRPPG. [S. l.], [s. d.]. Disponível em: <https://unemat.br/pro-reitoria/prppg/iniciacao-em-desenvolvimento-tecnologico-e-inovacao>. Acesso em: 1 dez. 2026.
- **FI20.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Normativas e resoluções. [S. l.], [s. d.]. Disponível em: <https://unemat.br/site/aginov/normativas-e-resolucoes>. Acesso em: 1 dez. 2026.
- **FI21.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Documentos — portal AGINOV. [S. l.], [s. d.]. Disponível em: <https://aginov.unemat.br/documentos>. Acesso em: 1 dez. 2026.
- **FI22.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Inovação e empreendedorismo — portal AGINOV. [S. l.], [s. d.]. Disponível em: <https://aginov.unemat.br/inovacao-empreendedorismo>. Acesso em: 1 dez. 2026.
- **FI23.** UNIVERSIDADE DO ESTADO DE MATO GROSSO. Serviços — portal AGINOV. [S. l.], [s. d.]. Disponível em: <https://aginov.unemat.br/servicos>. Acesso em: 1 dez. 2026.

- CHATBOT AGINOV. Especificação de requisitos — Chatbot AGINOV. Versão 0.1. GitHub, 1 dez. 2026. Disponível em: <https://github.com/walkermooore/chatbot-aginov/blob/main/docs/REQUISITOS.md>. Acesso em: 1 dez. 2026. Branch `main`; hash do commit não confirmado.
- PEFFERS, Ken; TUUNANEN, Tuure; ROTHENBERGER, Marcus A.; CHATTERJEE, Samir. A Design Science Research Methodology for Information Systems Research. *Journal of Management Information Systems*, v. 24, n. 3, p. 45–77, 2007/2008. DOI: 10.2753/MIS0742-1222240302.

## Histórico de versões

| Versão | Data | Alteração | Situação |
| --- | --- | --- | --- |
| 0.1 | 01/12/2026 | Levantamento inicial, classificação, rastreabilidade e intenções candidatas | Pendente de revisão e aprovação institucional |
