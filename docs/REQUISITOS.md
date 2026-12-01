# Especificação de requisitos — Chatbot AGINOV

| Campo | Informação |
| --- | --- |
| Versão | 0.1 — minuta para validação |
| Data | 01/12/2026 |
| Projeto | Chatbot AGINOV/UNEMAT |
| Subprojeto | Chatbot AGINOV — Análise de requisitos, projeto e testes |
| Etapa | Sprint 2 — Requisitos e fontes institucionais |
| Situação | Especificação preliminar; não constitui aceite institucional nem evidência de implementação |

## 1. Objetivo e origem dos requisitos

Especificar o comportamento esperado e os atributos de qualidade de um protótipo web de atendimento informacional, com critérios verificáveis que subsidiem a modelagem e a avaliação científica. A especificação adota a distinção entre funcionalidades e restrições de qualidade discutida por Sommerville (2016, cap. 4), e se insere na definição de objetivos e no projeto do artefato da Design Science Research Methodology (Peffers et al., 2007/2008).

A minuta resulta de análise documental do planejamento, da arquitetura de referência e da fundamentação disponível. Não foram realizadas entrevistas, observações de atendimento ou validação de conteúdo com a AGINOV para esta entrega. Os requisitos e critérios a seguir são uma proposta de especificação, não uma transcrição dos documentos do GitHub. Os identificadores RF01–RF08 preservam a convenção inicial da IC; os demais são extensões propostas. A priorização preserva a intenção do backlog US-01 a US-11; a classificação de requisitos técnicos novos é proposta nesta versão.

## 2. Escopo e restrições

**Incluído:** atendimento web local sem cadastro público, consulta a informações previamente revisadas, categorias, fallback, fonte, manutenção autorizada pelo Django Admin e avaliação inicial. O núcleo obrigatório deve ser priorizado; feedback, validações cadastrais complementares e exportação agregada são desejáveis.

**Restrições de projeto confirmadas nos documentos de referência:** Python/Django, PostgreSQL, Django Templates e JavaScript sem SPA; aplicação monolítica modular; uso do Django Admin. Não depender de serviços externos pagos.

**Fora do MVP:** WhatsApp, geração livre por LLM, RAG, painel editorial próprio, perfis públicos, implantação oficial e decisões administrativas automatizadas. Eventual piloto ou expansão exige nova análise de risco e aprovação.

A versão de dependências, técnica de similaridade, limiares, conteúdo e parâmetros de retenção permanecem em aberto. A responsabilidade do chatbot é informar, não decidir, aprovar inscrições ou interpretar casos administrativos individuais.

## 3. Atores e jornadas candidatas

| Ator | Interesse / responsabilidade | Jornada essencial |
| --- | --- | --- |
| Visitante (estudante, servidor, pesquisador ou público externo) | Obter orientação sem identificação | Abrir → compreender limites → escolher categoria opcional → perguntar → consultar resposta/fonte ou encaminhamento |
| Visitante com tecnologia assistiva | Interagir sem depender exclusivamente de mouse ou cor | Percorrer controles por teclado → enviar pergunta → perceber estado e resposta |
| Mantenedor autorizado | Gerir base e revisar conteúdo conforme permissão | Autenticar-se → cadastrar ou atualizar → revisar status e fonte → verificar disponibilidade |
| Pesquisador da IC | Avaliar qualidade e lacunas | Preparar casos sintéticos → executar testes → agregar indicadores → documentar resultados |
| Orientadora | Revisar escopo, método e entregas | Analisar especificação → indicar correções → aprovar protocolo quando cabível |
| Representante da AGINOV (a designar) | Verificar conteúdo, validade e encaminhamento | Revisar fontes e respostas → registrar parecer e responsável |

Os dois últimos são partes interessadas; não se presume que tenham conta no sistema. Os perfis de visitante são hipóteses e devem ser confirmados no levantamento institucional. Categorias candidatas: inovação, tecnologia, propriedade intelectual e empreendedorismo, conforme o README; subdivisões e perguntas frequentes dependem do inventário de fontes.

## 4. Requisitos funcionais

Priorização MoSCoW: **Must** = indispensável; **Should** = desejável, passível de adiamento justificado; **Won't no MVP** = excluído neste ciclo. A coluna US vincula os requisitos ao backlog do planejamento. CT indica um identificador reservado para caso de teste, ainda não executado.

| ID | Requisito | Prioridade | História | Ator | Especificação | Critério de aceitação | Teste previsto |
| --- | --- | --- | --- | --- | --- | --- | --- |

| RF01 | Enviar pergunta | Must | US-03 | Visitante | Receber texto livre sem exigir cadastro; validar a entrada antes da busca. | Com pergunta válida, acionar o serviço e apresentar resposta ou fallback; entrada vazia ou acima do limite não inicia busca. | CT-RF01 |
| RF02 | Recuperar resposta revisada | Must | US-03 | Visitante | Selecionar uma resposta da base elegível por correspondência textual e política de confiança. | Com item aprovado, vigente e correspondência suficiente e inequívoca, retornar o conteúdo cadastrado; não gerar texto livre. | CT-RF02 |
| RF03 | Consultar categorias | Must | US-02 | Visitante | Exibir categorias ativas e permitir seleção opcional de assunto. | Categorias ativas aparecem; inativas não aparecem; é possível perguntar sem selecionar categoria. | CT-RF03 |
| RF04 | Registrar demanda não atendida | Must | US-07 | Pesquisador | Registrar evento mínimo de fallback, sem identificar o visitante. | Em fallback controlado, registrar motivo, categoria quando disponível e faixa de pontuação quando aplicável; não persistir texto bruto nem identificadores pessoais. | CT-RF04 |
| RF05 | Aplicar fallback | Must | US-05 | Visitante | Informar a ausência de orientação segura diante de baixa confiança, ambiguidade ou assunto fora de escopo. | Com cada condição de incerteza simulada, não apresentar resposta afirmativa; indicar limitação e encaminhamento. | CT-RF05 |
| RF06 | Encaminhar ao canal oficial | Must | US-05 | Visitante | Apresentar canal institucional previamente verificado em fallback ou demanda que exige atendimento humano. | Em fallback, mostrar referência ao canal configurado e validado; nenhum endereço fictício pode ser apresentado como oficial. | CT-RF06 |
| RF07 | Administrar conhecimento | Must | US-08 | Mantenedor | Permitir manutenção de categorias, itens, variações, palavras-chave, fontes e estados pelo Django Admin. | Conta com permissão consegue cadastrar e alterar um item; conta sem permissão não consegue; mudança aprovada é refletida na consulta sem editar código. | CT-RF07 |
| RF08 | Avaliar utilidade | Should | US-06 | Visitante | Oferecer avaliação opcional útil/não útil, sem pedir identificação. | Registrar escolha válida associada ao resultado ou item quando aplicável; não exigir avaliação para continuar. | CT-RF08 |
| RF09 | Apresentar saudação e limites | Must | US-01 | Visitante | Identificar o chatbot como assistente virtual de orientação inicial e explicitar que não substitui canais oficiais. | Na abertura, exibir saudação, finalidade, limites e aviso para não enviar dados pessoais. | CT-RF09 |
| RF10 | Exibir origem da resposta | Must | US-04 | Visitante | Associar cada resposta recuperada à fonte institucional e à data de revisão. | Ao responder, apresentar título e referência consultável da fonte, com data de revisão; itens sem origem válida não são elegíveis. | CT-RF10 |
| RF11 | Controlar elegibilidade de conteúdo | Must | US-03 / US-04 / US-08 | Mantenedor | Restringir recuperação a itens aprovados, vigentes e com campos obrigatórios válidos. | Ao consultar itens equivalentes em estados distintos, excluir rascunho, expirado e arquivado; bloquear aprovação sem campos essenciais. | CT-RF11 |
| RF12 | Validar qualidade cadastral | Should | US-09 | Mantenedor | Sinalizar campos incompletos, origem inválida e possíveis duplicidades na base. | Com cadastro incompleto ou duplicado em cenário controlado, apresentar erro ou aviso conforme regra definida, sem promover item inválido. | CT-RF12 |
| RF13 | Disponibilizar métricas agregadas | Should | US-11 | Pesquisador | Possibilitar extração de contagens de resultados, motivos de fallback e utilidade para avaliação. | Com eventos sintéticos conhecidos, obter totais coerentes e sem dados de identificação; exportação pode ser por comando ou relatório simples. | CT-RF13 |
| RF14 | Comunicar falhas técnicas | Must | US-03 / US-05 | Visitante | Informar indisponibilidade ou falha da consulta de modo compreensível, sem confundi-la com resposta institucional. | Simular indisponibilidade da base ou falha do endpoint; mostrar erro controlado e orientação segura, sem rastreamento interno. | CT-RF14 |
## 5. Requisitos não funcionais

| ID | Atributo | Prioridade | Especificação | Critério verificável | Teste previsto |
| --- | --- | --- | --- | --- | --- |
| RNF01 | Privacidade e minimização | Must | Não exigir identificação pública nem manter conversas completas; descartar dados pessoais detectados e restringir logs. | Inspecionar banco e logs após entradas sintéticas com dados pessoais; verificar ausência de texto bruto, IP e identificadores de perfil nos registros de interação. | CT-RNF01 |
| RNF02 | Segurança da interface e API | Must | Validar formato e tamanho, proteger operações com CSRF, escapar saída e controlar acesso administrativo. | Requisição inválida/sem CSRF é rejeitada quando aplicável; script de teste não executa; acesso não autorizado é negado. | CT-RNF02 |
| RNF03 | Acessibilidade | Must | Permitir uso dos fluxos essenciais por teclado, foco perceptível, semântica HTML e comunicação de estados acessível. | Inspecionar navegação, contraste e leitura de estados com leitor de tela; nenhum defeito crítico permanece aberto na versão avaliada. | CT-RNF03 |
| RNF04 | Responsividade e clareza | Must | Manter interação legível e operável em telas de celular e desktop, inclusive durante carregamento, erro e vazio. | Inspecionar larguras de referência a definir; não haver sobreposição ou perda de controles essenciais. | CT-RNF04 |
| RNF05 | Desempenho local | Should | Medir o tempo do processamento de consulta, excluindo rede, em ambiente documentado. | Calcular p95 em conjunto controlado; meta preliminar do planejamento: até 1 s, sujeita a aprovação. | CT-RNF05 |
| RNF06 | Qualidade e segurança das respostas | Must | Avaliar adequação, cobertura segura e capacidade de identificar perguntas que exigem fallback. | Executar conjunto reservado, computar indicadores da seção 8 e comparar com metas preliminares aprovadas; relatar desvios. | CT-RNF06 |
| RNF07 | Manutenibilidade | Must | Separar interface, serviços, política de confiança, matcher e persistência; versionar migrations e configuração de exemplo sem segredos. | Inspecionar dependências e executar testes isolados da política de decisão; conferir migrations no controle de versão. | CT-RNF07 |
| RNF08 | Reprodutibilidade | Must | Documentar instalação local, dependências, configuração, carga inicial e execução de testes. | Em ambiente limpo, seguir README, executar migrations e iniciar aplicação com PostgreSQL de teste, sem serviço pago. | CT-RNF08 |
| RNF09 | Integridade e rastreabilidade | Must | Manter integridade dos relacionamentos e identificar versão da base e fonte das respostas. | Testar constraints e conferir que cada item elegível possui fonte e revisão válidas; identificar versão avaliada. | CT-RNF09 |
| RNF10 | Retenção e controle de acesso | Must | Limitar acesso aos eventos e excluir registros após prazo aprovado; não ativar coleta de texto sem protocolo. | Em banco sintético, comprovar exclusão de eventos vencidos e ausência de acesso público; conferir configuração de retenção. | CT-RNF10 |
| RNF11 | Usabilidade | Should | Avaliar compreensão dos limites, sucesso em tarefas e satisfação por protocolo aprovado ou inspeção documentada. | Registrar resultados e limitações; se SUS e amostra forem aprovados, comparar com meta preliminar 68, sem tratar inspeção como SUS. | CT-RNF11 |
| RNF12 | Determinismo e explicabilidade | Must | Produzir decisão repetível para mesma entrada, versão da base e configuração, registrando razão técnica mínima sem texto pessoal. | Repetir cenário com fixtures fixas e verificar mesmo item ou motivo de fallback; alterar limiar de modo controlado e verificar efeito. | CT-RNF12 |
| RNF13 | Configuração segura | Must | Manter segredos fora do Git e restringir a execução de desenvolvimento à máquina local; eventual exposição à rede depende de aprovação e HTTPS. | Inspecionar repositório e configurações; verificar ausência de credenciais; se houver ambiente autorizado em rede, verificar HTTPS e checklist de implantação. | CT-RNF13 |

## 6. Regras de negócio e de tratamento de conteúdo

| ID | Regra | Requisitos relacionados |
| --- | --- | --- |
| RN01 | Uma resposta só pode ser recuperada se o item estiver aprovado, com revisão vigente e referência válida. Rascunhos não são publicados. | RF02, RF10, RF11, RNF09 |
| RN02 | Quando a pontuação não atingir o limite configurado, ou a diferença entre candidatos não satisfizer a política de ambiguidade, deve ocorrer fallback. Pontuação textual não é probabilidade de acerto. | RF02, RF05, RNF12 |
| RN03 | Solicitações que exigem decisão oficial, análise individual ou informação não verificada são encaminhadas; não se inventam contatos, prazos ou editais. | RF05, RF06, RF09 |
| RN04 | Não solicitar CPF, RG, senha, dados bancários ou sensíveis. Entrada contendo dados identificáveis não pode ser registrada integralmente. O padrão inicial desta minuta é não guardar texto das perguntas. | RF04, RF09, RNF01, RNF10 |
| RN05 | Apenas contas internas com permissões apropriadas podem cadastrar, alterar ou aprovar conteúdo. O responsável pela aprovação deve ser definido institucionalmente. | RF07, RF11, RNF02 |
| RN06 | Fonte, revisão, status e categoria devem acompanhar a manutenção do item. A regra de expiração e tratamento de fonte indisponível devem ser aprovados. | RF10, RF11, RF12, RNF09 |
| RN07 | Feedback é facultativo e não depende de cadastro público; eventual token deve ser temporário e não identificar o visitante. | RF08, RNF01 |
| RN08 | Falha técnica não autoriza resposta improvisada. Mensagens públicas não expõem credenciais, exceções ou detalhes internos. | RF14, RNF02 |
| RN09 | O corpus de ajuste e o corpus final de avaliação devem permanecer distintos; alterações posteriores exigem nova avaliação documentada. | RNF06, RNF12 |
| RN10 | Testes com pessoas e coleta de dados reais só podem ocorrer após as autorizações e a definição do protocolo aplicável. | RF04, RF08, RF13, RNF10, RNF11 |

A Lei nº 13.709/2018, especialmente os princípios do art. 6º e medidas de segurança do art. 46, orienta a minimização e a prevenção de riscos. Esta especificação não comprova conformidade jurídica; definição de responsabilidades, hipótese legal e retenção requer avaliação institucional quando aplicável. Sanitização automatizada não garante anonimização. Caso futuramente se autorize registrar texto sanitizado, deverá existir avaliação de risco e procedimento de descarte; até lá, utilizar somente metadados mínimos autorizados e dados sintéticos nos testes.

## 7. Contratos e dados de referência

Os contratos abaixo identificam interfaces previstas pela arquitetura, não endpoints já implementados. Detalhes de esquema e códigos de erro serão consolidados na Sprint 5.

| Interface | Finalidade | Requisitos |
| --- | --- | --- |
| `GET /` | Interface de atendimento | RF01, RF03, RF09, RNF03, RNF04 |
| `GET /api/v1/categories` | Disponibilizar categorias ativas | RF03 |
| `POST /api/v1/messages` | Processar pergunta e retornar resposta ou fallback | RF01, RF02, RF04–RF06, RF10, RF11, RF14 |
| `POST /api/v1/feedback` | Registrar utilidade opcional | RF08 |
| `GET /api/v1/health` | Verificar disponibilidade técnica | RF14 |
| `/admin/` | Manutenção e revisão autorizadas | RF07, RF11, RF12 |

A base proposta contém identificador, categoria, pergunta canônica, variações, palavras-chave, resposta, título e referência da fonte, data de revisão e status. Identificar o responsável pela revisão no inventário ou em registro associado. Estados previstos: `draft`, `approved`, `expired`, `archived`. A resposta de fallback deve apontar para canal efetivamente validado, nunca para um endereço ilustrativo.

## 8. Indicadores e metas preliminares

As metas numéricas desta seção são adotadas como **hipóteses de engenharia** do PLANEJAMENTO.md, seção 9. Não são medições realizadas, nem limites legais ou normas de qualidade. A aprovação deve ocorrer antes de executar o conjunto reservado.

| Indicador | Definição operacional | Meta preliminar |
| --- | --- | --- |
| Adequação | Respostas julgadas adequadas / respostas emitidas | 80% ou mais |
| Cobertura segura | Respostas adequadas a perguntas em escopo / perguntas em escopo | 70% ou mais |
| Precisão do fallback | Fallbacks esperados e acionados / fallbacks acionados | 90% ou mais |
| Cobertura do fallback | Fallbacks esperados e acionados / perguntas que exigem fallback | 90% ou mais |
| Fluxos críticos | Cenários críticos aprovados / total de cenários críticos previstos | 100% |
| Rastreabilidade | Itens ativos com origem e revisão válidas / itens ativos | 100% |
| Desempenho | Percentil 95 do processamento local, sem rede | Até 1 segundo |
| Usabilidade | SUS, somente se instrumento e amostra aprovados | 68 ou mais |
| Acessibilidade | Defeitos críticos abertos nos fluxos essenciais | Zero |

Multiplicar razões por 100 para expressar percentuais; denominador zero deve gerar “não aplicável”, acompanhado das contagens. Cenários não executados não contam como aprovados. Definir gabarito, rubrica de adequação, conjunto de avaliação, ambiente, versões, procedimento de medição e severidade dos defeitos antes da execução. Uma meta não atingida deve aparecer no relatório como resultado e limitação, nunca ser omitida.

## 9. Rastreabilidade preliminar

Os IDs CT nas seções 4 e 5 são âncoras para o plano de testes; cada caso poderá ser decomposto em cenários positivos, negativos e de fronteira, sem renumerar o requisito. Nesta versão todos estão **planejados, não executados**.

| Objetivo da IC | Requisitos vinculados | Evidência prevista |
| --- | --- | --- |
| Levantar requisitos e demandas | RF01–RF14, RNF01–RNF13 | Esta minuta, inventário de fontes, registro de validação |
| Organizar conhecimento | RF02, RF03, RF07, RF10–RF12, RNF09 | FAQ versionado e matriz fonte–assunto–responsável |
| Modelar conversação | RF01–RF06, RF08–RF10, RF14, RNF03–RNF04 | Diagrama de casos de uso, fluxo e wireframes |
| Apoiar implementação do MVP | RF01–RF14, RNF02, RNF07–RNF08, RNF12–RNF13 | Versão do protótipo e testes unitários/integrados |
| Avaliar comportamento e qualidade | RF04–RF06, RF08, RF13, RNF01–RNF06, RNF09–RNF12 | Casos de teste, gabarito, indicadores e registros de execução |
| Documentar limitações e resultados | Todos | Relatório parcial/final, histórico de alterações e evidências |

Para esta minuta, considerar críticos os cenários de resposta com fonte válida, bloqueio de conteúdo não aprovado, fallback, encaminhamento, privacidade, segurança de acesso e operação acessível dos fluxos essenciais. A lista definitiva deve ser aprovada no plano de testes.

## 10. Pendências e decisões abertas

| ID | Decisão necessária | Proposta / condição | Responsável sugerido |
| --- | --- | --- | --- |
| P01 | Categorias, demandas e fontes | Inventariar origem, validade, autorização e responsável por revisão | Pesquisador + AGINOV |
| P02 | Canal oficial do fallback | Confirmar endereço e texto; sem canal validado, não liberar atendimento institucional | AGINOV + orientadora |
| P03 | Política de conteúdo | Definir critérios de aprovação, validade, expiração e revisão de links | AGINOV + equipe |
| P04 | Matcher, limite e margem | Escolher técnica local, ajustar em corpus separado e congelar versão para avaliação | Equipe + orientadora |
| P05 | Tamanho de entrada, timeout e limite de uso | Definir valores com testes de fronteira; não assumir números arbitrários | Equipe técnica |
| P06 | Privacidade e retenção | Aprovar campos permitidos, prazo, exclusão e análise de risco; sem texto por padrão | Orientadora + responsáveis institucionais |
| P07 | Feedback e token | Definir necessidade, duração, proteção e vinculação mínima | Equipe técnica |
| P08 | Protocolo e metas | Aprovar gabarito, ambiente, participantes quando cabível, instrumentos e metas | Orientadora + pesquisador |
| P09 | Versões, ambiente e acessibilidade | Definir dependências, larguras de referência e ambiente local; piloto somente autorizado | Equipe técnica |
| P10 | Prioridades e calendário | Conciliar prazo individual da IC e roadmap da equipe; confirmar escopo Must | Orientadora + equipe |

Nenhum responsável nominal foi designado por esta minuta. Pendências de conteúdo não devem ser resolvidas com exemplos fictícios apresentados como fatos institucionais.

## 11. Validação e controle de mudanças

- [ ] Conferir a existência de especificações concorrentes em outras branches e conciliar IDs.
- [ ] Revisar os requisitos e critérios com equipe e orientadora.
- [ ] Confirmar categorias, fontes e canal oficial com a AGINOV.
- [ ] Resolver pendências críticas e registrar decisões.
- [ ] Vincular casos de teste e diagramas em documentos posteriores.
- [ ] Versionar a especificação revisada no Git e registrar aprovação, data e versão.

A revisão documental pode ser entregue no relatório de dezembro, mesmo sem protótipo executável. O aceite desta especificação não equivale ao aceite do software. Enquanto não houver execução comprovada, o relatório deve apresentar requisitos e testes como planejamento, não como validação concluída.

| Versão | Data | Mudança | Estado |
| --- | --- | --- | --- |
| 0.1 | 01/12/2026 | Minuta inicial, prioridades e critérios de aceitação | Em revisão |

## 12. Referências e documentos de origem

- CHATBOT AGINOV. *Planejamento do projeto*. Branch `main`, seções 2, 5–9 e 12–15. Disponível em: <https://github.com/walkermooore/chatbot-aginov/blob/main/docs/PLANEJAMENTO.md>. Acesso em: 1 dez. 2026.
- CHATBOT AGINOV. *Arquitetura do projeto*. Branch `main`, seções 1, 7–10 e 13–19. Disponível em: <https://github.com/walkermooore/chatbot-aginov/blob/main/docs/ARQUITETURA.md>. Acesso em: 1 dez. 2026.
- CHATBOT AGINOV. *README*. Disponível em: <https://github.com/walkermooore/chatbot-aginov>. Acesso em: 1 dez. 2026.
- SOMMERVILLE, Ian. *Software engineering*. 10. ed. Global edition. Harlow: Pearson, 2016.
- PEFFERS, Ken et al. A design science research methodology for information systems research. *Journal of Management Information Systems*, v. 24, n. 3, p. 45–77, 2007/2008. DOI: 10.2753/MIS0742-1222240302.
- BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD). Brasília, DF: Presidência da República, 2018. Texto oficial disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. A minuta utiliza o texto fornecido ao projeto; conferir a redação vigente na revisão institucional.

**Limite da consulta:** planejamento e arquitetura da `main` consultados em 01/12/2026; não foi possível enumerar toda a pasta `docs/` ou confirmar arquivos e trabalho em outras branches. A publicação deve ser precedida de conferência local para evitar duplicação. Não houve commit, implementação ou execução de testes nesta atividade.

