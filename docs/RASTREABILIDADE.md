# Matriz de rastreabilidade consolidada — Chatbot AGINOV/UNEMAT

| Campo | Informação |
| --- | --- |
| Versão | 0.1 — minuta para validação |
| Data | 02/12/2026 |
| Subprojeto | Chatbot AGINOV — Análise de requisitos, projeto e testes |
| Etapa | Sprint 3 — Modelagem e prototipação |
| Estado | Consolidação documental; nenhuma execução de teste registrada |

## 1. Finalidade e método

Consolidar a rastreabilidade bidirecional dos objetivos operacionais, requisitos, regras de negócio, casos de uso, etapas e decisões do fluxo conversacional, itens da FAQ, fontes e identificadores de testes. A matriz apoia a gestão de mudanças e a futura avaliação do artefato, conforme a engenharia de requisitos discutida por Sommerville (2016, cap. 4) e a DSRM de Peffers et al. (2007/2008). Trata-se de um resultado do projeto do artefato, não de demonstração ou avaliação experimental.

Foram lidas as cópias locais dos cinco arquivos a seguir. Os hashes identificam o conteúdo exato utilizado, não commits ou assinaturas de aprovação. Os caminhos são os previstos para organização no repositório; não houve acesso à branch atual nem publicação nesta atividade. A versão integral e oficial do plano de trabalho individual não está disponível nesta análise: os objetivos são os seis enunciados da seção 9 do REQUISITOS.md, com IDs OBJ propostos apenas para esta matriz. Confirmar sua correspondência com o plano oficial antes de usar a matriz como comprovação do cumprimento dos objetivos da IC.


| Arquivo de referência | Versão | SHA-256 |
| --- | --- | --- |
| docs/REQUISITOS.md | 0.1 | 53530848c7b55e6301d7cbe7993783d698870364fc3d5d1f89649e186272bace |
| docs/CASOS_DE_USO.md | 0.1 | cad3abc8182c6f287261dc132f2b66bc54c50ffc32d148c54cf2fff09df4ea3c |
| docs/FLUXO_CONVERSACIONAL.md | 0.1 | 373cafa10c9562322d092630de0aa8f7b04adcf2b35479de1f37a63b2a4739fc |
| data/FAQ.csv | 0.1 | 5188a11c50a71058b919d4c37b81746a993d3852c49d25084a6a742987d4552d |
| docs/FONTES_INSTITUCIONAIS.md | 0.1 | 51b8f915438e4eadd22809e525cbef93ef6cbd9e1ddbd7bf20457729ce838f96 |


### 1.1 Convenções

- OBJ: objetivos operacionais, identificadores novos; RF/RNF, RN, UC, FC, FD, FAQ, FI, Q, CT, CF e sufixos S: identificadores preservados dos documentos de origem.
- Must e Should: prioridades originais; Must não significa implementado ou aprovado. CT-RFxx e CT-RNFxx são âncoras de teste reservadas, não resultados.
- Vínculo direto: reproduz associação expressa nos documentos. Vínculo derivado: obtido pela junção dos IDs; não implica relação semântica individual entre todos os elementos da cadeia.
- Dependência e transversal: atributo ou serviço necessário, sem etapa pública autônoma. Não criar fluxo fictício para forçar cobertura.
- Todo teste está planejado, sem evidência de execução nesta entrega. A ausência de evidência não permite concluir sucesso ou falha do software.

```mermaid
flowchart LR
    O[OBJ] --> R[RF e RNF]
    B[RN] --> R
    R --> U[UC]
    U --> F[FC]
    R --> F
    F --> D[FD]
    S[FI] --> Q[FAQ]
    Q --> R
    Q --> U
    Q --> F
    R --> T[CT reservado]
    T --> C[Cenarios S e CF]
    C --> E[Evidencia futura]
```

O diagrama é uma visão das associações documentais; não representa execução do chatbot.

## 2. Objetivos operacionais e evidências

Origem: REQUISITOS.md, seção 9. A expansão dos intervalos de IDs é mecânica e não altera o escopo. As evidências previstas não são automaticamente consideradas produzidas.


| ID proposto | Objetivo da especificação | Requisitos vinculados (origem) | Evidência prevista |
| --- | --- | --- | --- |
| OBJ01 | Levantar requisitos e demandas | RF01–RF14, RNF01–RNF13 | Esta minuta, inventário de fontes, registro de validação |
| OBJ02 | Organizar conhecimento | RF02, RF03, RF07, RF10–RF12, RNF09 | FAQ versionado e matriz fonte–assunto–responsável |
| OBJ03 | Modelar conversação | RF01–RF06, RF08–RF10, RF14, RNF03–RNF04 | Diagrama de casos de uso, fluxo e wireframes |
| OBJ04 | Apoiar implementação do MVP | RF01–RF14, RNF02, RNF07–RNF08, RNF12–RNF13 | Versão do protótipo e testes unitários/integrados |
| OBJ05 | Avaliar comportamento e qualidade | RF04–RF06, RF08, RF13, RNF01–RNF06, RNF09–RNF12 | Casos de teste, gabarito, indicadores e registros de execução |
| OBJ06 | Documentar limitações e resultados | Todos | Relatório parcial/final, histórico de alterações e evidências |


| Objetivo | Artefatos locais disponíveis | Pendência para demonstrar atendimento |
| --- | --- | --- |
| OBJ01 | REQUISITOS.md; FONTES_INSTITUCIONAIS.md | Validação com equipe, orientadora e AGINOV; demandas reais não confirmadas |
| OBJ02 | FONTES_INSTITUCIONAIS.md; FAQ.csv | Aprovação, validade, responsáveis, canal e manutenção da base |
| OBJ03 | CASOS_DE_USO.md; FLUXO_CONVERSACIONAL.md | Revisão do modelo; wireframes não inspecionados |
| OBJ04 | Requisitos, modelos e FAQ como insumos | Protótipo executável, integração e evidências de testes |
| OBJ05 | Critérios, âncoras CT e cenários S/CF propostos | Protocolo, corpus reservado, execução e avaliação |
| OBJ06 | Esta matriz e os demais artefatos lidos | Histórico de mudanças, relatório parcial/final e resultados verificáveis |


## 3. Matriz principal de requisitos

Cada linha preserva a prioridade, critério de aceitação, UC e vínculo de fluxo dos documentos de origem. OBJ e cenários são junções por ID. Os cenários S provêm da seção 7 de CASOS_DE_USO.md; os CF, da seção 9 de FLUXO_CONVERSACIONAL.md. Uma linha com cenário associado não significa que todos os critérios do requisito estejam detalhados ou cobertos. O status de todos os CT é **planejado / não executado nesta entrega**.


### 3.1 Requisitos funcionais


| ID | Requisito | Prioridade | OBJ | UC | FC / dependência | CT | Cenários S | Cenários CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RF01 | Enviar pergunta | Must | OBJ01, OBJ03, OBJ04, OBJ06 | UC03 | FC03 | CT-RF01 | CT-RF01/S01 | CF03 |
| RF02 | Recuperar resposta revisada | Must | OBJ01, OBJ02, OBJ03, OBJ04, OBJ06 | UC03, UC04 | FC04, FC05 | CT-RF02 | CT-RF02/S01 | CF06, CF08, CF10, CF11 |
| RF03 | Consultar categorias | Must | OBJ01, OBJ02, OBJ03, OBJ04, OBJ06 | UC02 | FC02 | CT-RF03 | CT-RF03/S01 | CF02, CF22 |
| RF04 | Registrar demanda não atendida | Must | OBJ01, OBJ03, OBJ04, OBJ05, OBJ06 | UC05 | FC06, FC08 | CT-RF04 | CT-RF04/S01 | CF16, CF17 |
| RF05 | Aplicar fallback | Must | OBJ01, OBJ03, OBJ04, OBJ05, OBJ06 | UC04, UC05 | FC04, FC06 | CT-RF05 | CT-RF05/S01, CT-RF05/S02 | CF05, CF07, CF09, CF13, CF22 |
| RF06 | Encaminhar ao canal oficial | Must | OBJ01, OBJ03, OBJ04, OBJ05, OBJ06 | UC05, UC06, UC11 | FC07, FC10 | CT-RF06 | CT-RF06/S01, CT-RF06/S02, CT-RF06/S03 | CF13, CF14, CF15 |
| RF07 | Administrar conhecimento | Must | OBJ01, OBJ02, OBJ04, OBJ06 | UC08, UC09 | Dependência de manutenção e revisão da base | CT-RF07 | CT-RF07/S01 | — |
| RF08 | Avaliar utilidade | Should | OBJ01, OBJ03, OBJ04, OBJ05, OBJ06 | UC07 | FC09 | CT-RF08 | CT-RF08/S01 | CF19 |
| RF09 | Apresentar saudação e limites | Must | OBJ01, OBJ03, OBJ04, OBJ06 | UC01 | FC01 | CT-RF09 | CT-RF09/S01 | CF01 |
| RF10 | Exibir origem da resposta | Must | OBJ01, OBJ02, OBJ03, OBJ04, OBJ06 | UC03, UC04, UC06, UC09 | FC04, FC05, FC07; revisão da base | CT-RF10 | CT-RF10/S01 | CF06, CF14 |
| RF11 | Controlar elegibilidade de conteúdo | Must | OBJ01, OBJ02, OBJ04, OBJ06 | UC03, UC04, UC09 | FC04, FC05; revisão da base | CT-RF11 | CT-RF11/S01, CT-RF11/S02 | CF05, CF12, CF23 |
| RF12 | Validar qualidade cadastral | Should | OBJ01, OBJ02, OBJ04, OBJ06 | UC08, UC09 | Dependência de qualidade cadastral | CT-RF12 | CT-RF12/S01 | — |
| RF13 | Disponibilizar métricas agregadas | Should | OBJ01, OBJ04, OBJ05, OBJ06 | UC10 | Avaliação agregada de resultados e eventos | CT-RF13 | CT-RF13/S01 | — |
| RF14 | Comunicar falhas técnicas | Must | OBJ01, OBJ03, OBJ04, OBJ06 | UC11 | FC10 | CT-RF14 | CT-RF14/S01 | CF17, CF18 |


### 3.2 Requisitos não funcionais


| ID | Requisito | Prioridade | OBJ | UC | FC / dependência | CT | Cenários S | Cenários CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RNF01 | Privacidade e minimização | Must | OBJ01, OBJ05, OBJ06 | UC01, UC03, UC05, UC06, UC07, UC10, UC11 | FC01, FC03, FC07–FC10; agregação protegida | CT-RNF01 | CT-RNF01/S01 | CF04, CF16, CF19 |
| RNF02 | Segurança da interface e API | Must | OBJ01, OBJ04, OBJ05, OBJ06 | UC02, UC03, UC07, UC08, UC09, UC11 | FC02, FC03, FC09, FC10; permissões administrativas | CT-RNF02 | — | CF03 |
| RNF03 | Acessibilidade | Must | OBJ01, OBJ03, OBJ05, OBJ06 | UC01, UC02, UC03, UC05, UC06, UC07, UC11 | FC01–FC03, FC05–FC07, FC09, FC10 | CT-RNF03 | — | CF01, CF21 |
| RNF04 | Responsividade e clareza | Must | OBJ01, OBJ03, OBJ05, OBJ06 | UC01, UC02, UC03, UC07, UC11 | Interface: abertura, consulta, carregamento, erro e feedback | CT-RNF04 | — | CF21 |
| RNF05 | Desempenho local | Should | OBJ01, OBJ05, OBJ06 | UC03, UC10 | FC04; medição no protocolo | CT-RNF05 | — | CF24 |
| RNF06 | Qualidade e segurança das respostas | Must | OBJ01, OBJ05, OBJ06 | UC03, UC04, UC05, UC06, UC09, UC10 | FC04–FC07; avaliação reservada e revisão | CT-RNF06 | — | CF24 |
| RNF07 | Manutenibilidade | Must | OBJ01, OBJ04, OBJ06 | UC04, UC08, UC11 | FC04, FC10; separação de serviços e persistência | CT-RNF07 | — | — |
| RNF08 | Reprodutibilidade | Must | OBJ01, OBJ04, OBJ06 | Transversal — UC01–UC11 | Transversal: instalação e reprodução local | CT-RNF08 | — | — |
| RNF09 | Integridade e rastreabilidade | Must | OBJ01, OBJ02, OBJ05, OBJ06 | UC02, UC03, UC04, UC05, UC06, UC08, UC09, UC10 | FC02–FC08; integridade e versão da base | CT-RNF09 | — | CF12, CF23 |
| RNF10 | Retenção e controle de acesso | Must | OBJ01, OBJ05, OBJ06 | UC05, UC07, UC10 | FC08, FC09; retenção e acesso | CT-RNF10 | CT-RNF10/S01 | CF16 |
| RNF11 | Usabilidade | Should | OBJ01, OBJ05, OBJ06 | UC10 | Avaliação de tarefas e compreensão do fluxo | CT-RNF11 | — | — |
| RNF12 | Determinismo e explicabilidade | Must | OBJ01, OBJ04, OBJ05, OBJ06 | UC03, UC04, UC05, UC10 | FC04, FC06, FC08; decisão reproduzível | CT-RNF12 | CT-RNF12/S01 | CF08, CF09, CF10, CF11, CF20 |
| RNF13 | Configuração segura | Must | OBJ01, OBJ04, OBJ06 | UC08, UC11 | Transversal: configuração segura e ambiente local | CT-RNF13 | — | — |


### 3.3 Critérios de aceitação e evidência prevista

Critérios transcritos da especificação; evidências esperadas transcritas da matriz de casos de uso. A execução deverá registrar o resultado observado, ambiente, versão e evidência específica.


| CT | Critério de aceitação (REQUISITOS.md) | Evidência prevista (CASOS_DE_USO.md) |
| --- | --- | --- |
| CT-RF01 | Com pergunta válida, acionar o serviço e apresentar resposta ou fallback; entrada vazia ou acima do limite não inicia busca. | Entrada válida e entradas de fronteira/inválidas |
| CT-RF02 | Com item aprovado, vigente e correspondência suficiente e inequívoca, retornar o conteúdo cadastrado; não gerar texto livre. | Resposta cadastrada, correspondência inequívoca e bloqueio de improvisação |
| CT-RF03 | Categorias ativas aparecem; inativas não aparecem; é possível perguntar sem selecionar categoria. | Categorias ativas/inativas e ausência de filtro |
| CT-RF04 | Em fallback controlado, registrar motivo, categoria quando disponível e faixa de pontuação quando aplicável; não persistir texto bruto nem identificadores pessoais. | Evento mínimo de fallback sem texto bruto ou identificadores pessoais |
| CT-RF05 | Com cada condição de incerteza simulada, não apresentar resposta afirmativa; indicar limitação e encaminhamento. | Fallback por baixa confiança, ambiguidade e fora de escopo |
| CT-RF06 | Em fallback, mostrar referência ao canal configurado e validado; nenhum endereço fictício pode ser apresentado como oficial. | Referência oficial validada e ausência de endereço inventado |
| CT-RF07 | Conta com permissão consegue cadastrar e alterar um item; conta sem permissão não consegue; mudança aprovada é refletida na consulta sem editar código. | CRUD autorizado e atualização refletida sem edição de código |
| CT-RF08 | Registrar escolha válida associada ao resultado ou item quando aplicável; não exigir avaliação para continuar. | Feedback facultativo, válido e não identificador |
| CT-RF09 | Na abertura, exibir saudação, finalidade, limites e aviso para não enviar dados pessoais. | Saudação, finalidade, limites e aviso de privacidade |
| CT-RF10 | Ao responder, apresentar título e referência consultável da fonte, com data de revisão; itens sem origem válida não são elegíveis. | Fonte consultável e data de revisão |
| CT-RF11 | Ao consultar itens equivalentes em estados distintos, excluir rascunho, expirado e arquivado; bloquear aprovação sem campos essenciais. | Estados elegíveis e bloqueio de aprovação incompleta |
| CT-RF12 | Com cadastro incompleto ou duplicado em cenário controlado, apresentar erro ou aviso conforme regra definida, sem promover item inválido. | Validação cadastral e sinalização de duplicidades |
| CT-RF13 | Com eventos sintéticos conhecidos, obter totais coerentes e sem dados de identificação; exportação pode ser por comando ou relatório simples. | Totais agregados confrontados com fixtures |
| CT-RF14 | Simular indisponibilidade da base ou falha do endpoint; mostrar erro controlado e orientação segura, sem rastreamento interno. | Erro técnico controlado distinto de fallback semântico |
| CT-RNF01 | Inspecionar banco e logs após entradas sintéticas com dados pessoais; verificar ausência de texto bruto, IP e identificadores de perfil nos registros de interação. | Inspeção de banco e logs após entradas sintéticas |
| CT-RNF02 | Requisição inválida/sem CSRF é rejeitada quando aplicável; script de teste não executa; acesso não autorizado é negado. | Validação, CSRF quando aplicável, escape e permissões |
| CT-RNF03 | Inspecionar navegação, contraste e leitura de estados com leitor de tela; nenhum defeito crítico permanece aberto na versão avaliada. | Inspeção por teclado, foco, contraste e leitor de tela |
| CT-RNF04 | Inspecionar larguras de referência a definir; não haver sobreposição ou perda de controles essenciais. | Inspeção de telas e estados de carregamento/erro |
| CT-RNF05 | Calcular p95 em conjunto controlado; meta preliminar do planejamento: até 1 s, sujeita a aprovação. | p95 local em ambiente documentado |
| CT-RNF06 | Executar conjunto reservado, computar indicadores da seção 8 e comparar com metas preliminares aprovadas; relatar desvios. | Corpus reservado e gabarito, métricas aprovadas |
| CT-RNF07 | Inspecionar dependências e executar testes isolados da política de decisão; conferir migrations no controle de versão. | Inspeção de módulos, migrations e testes isolados |
| CT-RNF08 | Em ambiente limpo, seguir README, executar migrations e iniciar aplicação com PostgreSQL de teste, sem serviço pago. | Reprodução da instalação, carga e testes com README e PostgreSQL de teste |
| CT-RNF09 | Testar constraints e conferir que cada item elegível possui fonte e revisão válidas; identificar versão avaliada. | Constraints, versão, fonte e revisão |
| CT-RNF10 | Em banco sintético, comprovar exclusão de eventos vencidos e ausência de acesso público; conferir configuração de retenção. | Controle de acesso e exclusão de eventos vencidos |
| CT-RNF11 | Registrar resultados e limitações; se SUS e amostra forem aprovados, comparar com meta preliminar 68, sem tratar inspeção como SUS. | Protocolo de usabilidade aprovado ou inspeção documentada |
| CT-RNF12 | Repetir cenário com fixtures fixas e verificar mesmo item ou motivo de fallback; alterar limiar de modo controlado e verificar efeito. | Decisões repetíveis com fixtures e configuração fixa |
| CT-RNF13 | Inspecionar repositório e configurações; verificar ausência de credenciais; se houver ambiente autorizado em rede, verificar HTTPS e checklist de implantação. | Inspeção de segredos, ambiente local e HTTPS se autorizado |


## 4. Regras de negócio

As colunas de requisito, UC e aplicação no fluxo reproduzem as três fontes. A última coluna é derivada dos requisitos expressamente associados à regra; os testes deverão decompor os critérios para verificá-la integralmente.


| RN | Regra | Requisitos | UC | FC / aplicação | CT relacionados (derivados) |
| --- | --- | --- | --- | --- | --- |
| RN01 | Uma resposta só pode ser recuperada se o item estiver aprovado, com revisão vigente e referência válida. Rascunhos não são publicados. | RF02, RF10, RF11, RNF09 | UC03, UC04, UC06, UC09 | FC04–FC05: excluir item não aprovado, sem revisão ou referência válida | CT-RF02, CT-RF10, CT-RF11, CT-RNF09 |
| RN02 | Quando a pontuação não atingir o limite configurado, ou a diferença entre candidatos não satisfizer a política de ambiguidade, deve ocorrer fallback. Pontuação textual não é probabilidade de acerto. | RF02, RF05, RNF12 | UC03, UC04, UC05 | FC04, FC06: limiar, margem e fallback | CT-RF02, CT-RF05, CT-RNF12 |
| RN03 | Solicitações que exigem decisão oficial, análise individual ou informação não verificada são encaminhadas; não se inventam contatos, prazos ou editais. | RF05, RF06, RF09 | UC01, UC03, UC04, UC05, UC06, UC11 | FC01, FC04, FC06, FC07, FC10: não inventar informação ou decisão | CT-RF05, CT-RF06, CT-RF09 |
| RN04 | Não solicitar CPF, RG, senha, dados bancários ou sensíveis. Entrada contendo dados identificáveis não pode ser registrada integralmente. O padrão inicial desta minuta é não guardar texto das perguntas. | RF04, RF09, RNF01, RNF10 | UC01, UC03, UC05, UC07, UC10, UC11 | FC01, FC03, FC08, FC09, FC10: minimização, descarte e logs | CT-RF04, CT-RF09, CT-RNF01, CT-RNF10 |
| RN05 | Apenas contas internas com permissões apropriadas podem cadastrar, alterar ou aprovar conteúdo. O responsável pela aprovação deve ser definido institucionalmente. | RF07, RF11, RNF02 | UC08, UC09 | Dependência de UC08–UC09: manutenção e aprovação por permissão | CT-RF07, CT-RF11, CT-RNF02 |
| RN06 | Fonte, revisão, status e categoria devem acompanhar a manutenção do item. A regra de expiração e tratamento de fonte indisponível devem ser aprovados. | RF10, RF11, RF12, RNF09 | UC02, UC03, UC04, UC06, UC08, UC09 | FC02, FC04, FC05, FC07: categoria, fonte, revisão e validade | CT-RF10, CT-RF11, CT-RF12, CT-RNF09 |
| RN07 | Feedback é facultativo e não depende de cadastro público; eventual token deve ser temporário e não identificar o visitante. | RF08, RNF01 | UC07 | FC09: avaliação facultativa e token mínimo quando aplicável | CT-RF08, CT-RNF01 |
| RN08 | Falha técnica não autoriza resposta improvisada. Mensagens públicas não expõem credenciais, exceções ou detalhes internos. | RF14, RNF02 | UC03, UC05, UC11 | FC10 e tratamento de falhas: não improvisar nem revelar exceções | CT-RF14, CT-RNF02 |
| RN09 | O corpus de ajuste e o corpus final de avaliação devem permanecer distintos; alterações posteriores exigem nova avaliação documentada. | RNF06, RNF12 | UC03, UC04, UC10 | FC04 e avaliação UC10: separar ajuste e conjunto reservado | CT-RNF06, CT-RNF12 |
| RN10 | Testes com pessoas e coleta de dados reais só podem ocorrer após as autorizações e a definição do protocolo aplicável. | RF04, RF08, RF13, RNF10, RNF11 | UC05, UC07, UC10 | FC08–FC09 e UC10: autorização para coleta real e testes com pessoas | CT-RF04, CT-RF08, CT-RF13, CT-RNF10, CT-RNF11 |


## 5. Índices inversos de modelagem

As associações abaixo permitem partir de UC, FC ou FD para localizar requisitos e testes. Para UC, a relação é extraída da matriz da seção 6 de CASOS_DE_USO.md (inclui RNF08 transversal). Para FC, a relação com requisitos é extraída da seção 8 de FLUXO_CONVERSACIONAL.md; a coluna UC vem da seção 3.2. Nem toda dependência indireta possui FC explícito.


| UC | Nome | RF/RNF (índice inverso) | RN (índice inverso) | FC direto (seção 3.2) |
| --- | --- | --- | --- | --- |
| UC01 | Iniciar atendimento | RF09, RNF01, RNF03, RNF04, RNF08 | RN03, RN04 | FC01 |
| UC02 | Consultar e selecionar categoria | RF03, RNF02, RNF03, RNF04, RNF08, RNF09 | RN06 | FC02 |
| UC03 | Enviar pergunta e receber resultado | RF01, RF02, RF10, RF11, RNF01, RNF02, RNF03, RNF04, RNF05, RNF06, RNF08, RNF09, RNF12 | RN01, RN02, RN03, RN04, RN06, RN08, RN09 | FC03, FC05 |
| UC04 | Avaliar elegibilidade e correspondência | RF02, RF05, RF10, RF11, RNF06, RNF07, RNF08, RNF09, RNF12 | RN01, RN02, RN03, RN06, RN09 | FC04, FC05 |
| UC05 | Tratar demanda sem resposta segura | RF04, RF05, RF06, RNF01, RNF03, RNF06, RNF08, RNF09, RNF10, RNF12 | RN02, RN03, RN04, RN08, RN10 | FC06, FC08 |
| UC06 | Orientar para canal oficial | RF06, RF10, RNF01, RNF03, RNF06, RNF08, RNF09 | RN01, RN03, RN06 | FC07 |
| UC07 | Avaliar utilidade da resposta | RF08, RNF01, RNF02, RNF03, RNF04, RNF08, RNF10 | RN04, RN07, RN10 | FC09 |
| UC08 | Manter a base de conhecimento | RF07, RF12, RNF02, RNF07, RNF08, RNF09, RNF13 | RN05, RN06 | — |
| UC09 | Revisar e controlar publicação do conteúdo | RF07, RF10, RF11, RF12, RNF02, RNF06, RNF08, RNF09 | RN01, RN05, RN06 | — |
| UC10 | Extrair indicadores agregados | RF13, RNF01, RNF05, RNF06, RNF08, RNF09, RNF10, RNF11, RNF12 | RN04, RN09, RN10 | — |
| UC11 | Comunicar indisponibilidade técnica | RF06, RF14, RNF01, RNF02, RNF03, RNF04, RNF07, RNF08, RNF13 | RN03, RN04, RN08 | FC10 |


| FC | Etapa | Saída/condição | UC direto | RF/RNF explícitos | CT derivados |
| --- | --- | --- | --- | --- | --- |
| FC01 | Iniciar atendimento | Saudação, finalidade, limites e aviso de privacidade | UC01 | RF09, RNF01, RNF03 | CT-RF09, CT-RNF01, CT-RNF03 |
| FC02 | Consultar categoria | Lista de ativas; seleção opcional | UC02 | RF03, RNF02, RNF03, RNF09 | CT-RF03, CT-RNF02, CT-RNF03, CT-RNF09 |
| FC03 | Receber e validar | Entrada válida ou orientação de correção/reformulação | UC03 | RF01, RNF01, RNF02, RNF03, RNF09 | CT-RF01, CT-RNF01, CT-RNF02, CT-RNF03, CT-RNF09 |
| FC04 | Avaliar escopo, elegibilidade e correspondência | Item elegível, motivo de fallback ou falha técnica | UC04 | RF02, RF05, RF10, RF11, RNF05, RNF06, RNF07, RNF09, RNF12 | CT-RF02, CT-RF05, CT-RF10, CT-RF11, CT-RNF05, CT-RNF06, CT-RNF07, CT-RNF09, CT-RNF12 |
| FC05 | Apresentar resposta | Conteúdo cadastrado, fonte e revisão; sem geração livre | UC03, UC04 | RF02, RF10, RF11, RNF03, RNF06, RNF09 | CT-RF02, CT-RF10, CT-RF11, CT-RNF03, CT-RNF06, CT-RNF09 |
| FC06 | Tratar incerteza | Limitação comunicada sem afirmação não verificada | UC05 | RF04, RF05, RNF03, RNF06, RNF09, RNF12 | CT-RF04, CT-RF05, CT-RNF03, CT-RNF06, CT-RNF09, CT-RNF12 |
| FC07 | Encaminhar | Referência validada, ou limitação quando ausente | UC06 | RF06, RF10, RNF01, RNF03, RNF06, RNF09 | CT-RF06, CT-RF10, CT-RNF01, CT-RNF03, CT-RNF06, CT-RNF09 |
| FC08 | Registrar demanda não atendida | Metadados mínimos quando permitidos | UC05 | RF04, RNF01, RNF09, RNF10, RNF12 | CT-RF04, CT-RNF01, CT-RNF09, CT-RNF10, CT-RNF12 |
| FC09 | Avaliar utilidade | Escolha facultativa; sem identificação | UC07 | RF08, RNF01, RNF02, RNF03, RNF10 | CT-RF08, CT-RNF01, CT-RNF02, CT-RNF03, CT-RNF10 |
| FC10 | Comunicar indisponibilidade | Erro técnico distinto de fallback; nova tentativa quando possível | UC11 | RF06, RF14, RNF01, RNF02, RNF03, RNF07 | CT-RF06, CT-RF14, CT-RNF01, CT-RNF02, CT-RNF03, CT-RNF07 |


### 5.1 Decisões conversacionais

Regras preservadas da seção 4.4. FD11 e FD12 são decisões posteriores à classificação semântica; não substituem o motivo original. Os CT são derivados de RF/RNF expressamente citados na linha FD, sem expansão automática das regras RN. Os demais vínculos podem ser consultados na seção 4.


| FD | Condição | Resultado previsto | Motivo interno | Referências de origem | CT diretos derivados |
| --- | --- | --- | --- | --- | --- |
| FD01 | Formato/tamanho/categoria inválidos | Correção; não consultar FAQ | `invalid_input` | RF01, RF03, RNF02, UC03 | CT-RF01, CT-RF03, CT-RNF02 |
| FD02 | Dados pessoais detectados | Reformular; descartar entrada | `privacy_reformulation` | RN04, RNF01, UC03 | CT-RNF01 |
| FD03 | Fora de escopo ou decisão oficial | Fallback e orientação segura | `out_of_scope` / `official_decision` | RF05, RF06, RN03, UC04, UC05 | CT-RF05, CT-RF06 |
| FD04 | Dependência essencial indisponível ou configuração inválida | Erro técnico | `technical_error` | RF14, RN08, UC11 | CT-RF14 |
| FD05 | Nenhum candidato elegível | Fallback | `no_eligible_candidate` | RF02, RF11, RN01, UC04, UC05 | CT-RF02, CT-RF11 |
| FD06 | Melhor pontuação abaixo de T | Fallback | `low_confidence` | RF05, RN02, RNF12, UC04, UC05 | CT-RF05, CT-RNF12 |
| FD07 | Empate ou margem insuficiente; intenção não inequívoca | Fallback | `ambiguous` | RF05, RN02, RNF12, UC04, UC05 | CT-RF05, CT-RNF12 |
| FD08 | Item perde elegibilidade ou destino necessário não é válido | Fallback | `content_unavailable` | RF10, RF11, RN06, UC04, UC06 | CT-RF10, CT-RF11 |
| FD09 | Item elegível, suficiente, inequívoco, tipo informação | Resposta cadastrada, fonte e revisão | `matched` | RF02, RF10, RF11, UC03 | CT-RF02, CT-RF10, CT-RF11 |
| FD10 | Mesmas condições, tipo encaminhamento com destino validado | Resposta cadastrada e orientação | `matched_referral` | RF02, RF06, RF10, UC06 | CT-RF02, CT-RF06, CT-RF10 |
| FD11 | Fallback sem canal oficial validado | Limitação sem link não aprovado; bloquear liberação institucional | `channel_unavailable` (diagnóstico separado) | RF06, RN03, P02, UC05, UC06 | CT-RF06 |
| FD12 | Falha apenas na gravação de metadados/feedback | Preservar resultado seguro; informar falha do feedback quando aplicável | `recording_error` (diagnóstico separado) | RF04, RF08, RN08, UC05, UC07 | CT-RF04, CT-RF08 |


## 6. Rastreabilidade da FAQ e fontes

A FAQ original v0.1 possui 24 itens em `draft`, nenhum aprovado, e nenhuma data/responsável de revisão preenchidos. Não há item elegível para resposta pública. Os vínculos de requisito da tabela são exatamente os do campo `requirement_ids`; os UCs e FC vêm das matrizes dos documentos de modelagem. FC04/FC05 (e FC07 quando pertinente) são fluxos condicionais de resposta após aprovação real ou em fixture sintética isolada. No estado atual, em pergunta válida e em escopo, com serviço operacional e somente esses rascunhos na base, aplica-se FD05 (FC04 → FC06); FC07 e FC08 somente conforme canal e política de registro autorizados. Não modificar o CSV real para simular aprovação.


| FAQ | Intenção | Categoria | Pergunta canônica | FI primária / complementares | Tipo | Estado | RF/RNF do CSV | UC | FC condicional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FAQ-01 | Q01 | institucional | O que é a AGINOV? | FI02 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-02 | Q02 | institucional | Qual é a missão da agência? | FI01 / FI02 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-03 | Q03 | institucional | Quais são os eixos de atuação? | FI01 / FI02 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-04 | Q04 | institucional | A comunidade externa pode procurar a AGINOV? | FI02 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-05 | Q05 | atendimento | Como entrar em contato? | FI03 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |
| FAQ-06 | Q06 | propriedade_intelectual | O que é propriedade intelectual? | FI05 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-07 | Q07 | propriedade_intelectual | Que tipos de criação podem receber orientação? | FI05 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-08 | Q08 | propriedade_intelectual | O que é uma patente? | FI06 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-09 | Q09 | propriedade_intelectual | Qual a diferença entre invenção e modelo de utilidade? | FI06 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-10 | Q10 | propriedade_intelectual | O que é registro de software? | FI07 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-11 | Q11 | propriedade_intelectual | O que é uma marca? | FI08 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-12 | Q12 | documentos | Onde encontro o formulário de software? | FI09 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |
| FAQ-13 | Q13 | documentos | Onde encontro os formulários de invenção e modelo de utilidade? | FI09 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |
| FAQ-14 | Q14 | documentos | Onde encontro o formulário de marca? | FI09 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |
| FAQ-15 | Q15 | documentos | Onde encontro formulários de cultivar e desenho industrial? | FI09 / FI21 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |
| FAQ-16 | Q16 | tecnologia | Como uma empresa pode procurar tecnologias da UNEMAT? | FI10 / FI11 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |
| FAQ-17 | Q17 | tecnologia | Onde consultar o portfólio tecnológico? | FI11 / FI12 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |
| FAQ-18 | Q18 | tecnologia | Como solicitar licenciamento de uma tecnologia? | FI10 / FI03 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |
| FAQ-19 | Q19 | servicos | A universidade oferece serviços técnicos especializados? | FI13 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-20 | Q20 | servicos | Inventores independentes podem buscar apoio? | FI13 / FI03 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |
| FAQ-21 | Q21 | parcerias | Como buscar parceria de PD&I com a UNEMAT? | FI14 / FI15, FI03 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |
| FAQ-22 | Q22 | empreendedorismo | A AGINOV apoia incubação, startups ou empresas juniores? | FI04 / FI16 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-23 | Q23 | empreendedorismo | O que é o ecossistema de inovação da UNEMAT? | FI16 | informacao | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09 | UC02, UC03, UC04, UC05, UC08, UC09 | FC04, FC05 |
| FAQ-24 | Q24 | editais | Onde consultar oportunidades e editais de inovação? | FI17 / FI18 | encaminhamento | draft | RF02, RF03, RF07, RF10, RF11, RF12, RNF06, RNF09, RF06 | UC02, UC03, UC04, UC05, UC08, UC09, UC06 | FC04, FC05, FC07 |


### 6.1 Testes previstos por item

Proposta de parametrização para CASOS_TESTE.md, reutilizando os CT existentes. O teste de bloqueio deve utilizar a FAQ original sem alterações; o teste positivo deve utilizar fixture isolada, com fonte e revisão válidas para o ambiente de teste, e gabarito previamente definido. Não pressupor autorização institucional. Os CT derivados de todos os requisitos de cada item permanecem na matriz principal. Os CT abaixo focalizam recuperação, elegibilidade, fallback e fonte; o teste de encaminhamento é adicional quando aplicável.


| FAQ | Bloqueio em draft (CT) | Resposta condicional em fixture (CT) | Encaminhamento condicional (CT) |
| --- | --- | --- | --- |
| FAQ-01 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-02 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-03 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-04 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-05 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |
| FAQ-06 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-07 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-08 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-09 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-10 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-11 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-12 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |
| FAQ-13 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |
| FAQ-14 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |
| FAQ-15 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |
| FAQ-16 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |
| FAQ-17 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |
| FAQ-18 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |
| FAQ-19 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-20 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |
| FAQ-21 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |
| FAQ-22 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-23 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | — |
| FAQ-24 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 | CT-RF06 |


### 6.2 Índice inverso de fontes usadas

Conferência do inventário local: 19 fontes distintas estão referenciadas na FAQ, entre primárias e complementares. As URLs e classificações coincidem com o inventário. Não houve reconsulta à web nem verificação de vigência nesta atividade. C/E são classificações do FONTES_INSTITUCIONAIS.md, não estados de aprovação da FAQ. Fontes sem vínculo não devem ser automaticamente incluídas.


| FI | Página (inventário) | Classe | FAQ primária | FAQ complementar |
| --- | --- | --- | --- | --- |
| FI01 | [AGINOV — página inicial](https://aginov.unemat.br/) | C | FAQ-02, FAQ-03 | — |
| FI02 | [Sobre a AGINOV](https://aginov.unemat.br/sobre) | C | FAQ-01, FAQ-04 | FAQ-02, FAQ-03 |
| FI03 | [Contato](https://aginov.unemat.br/contato) | C | FAQ-05 | FAQ-18, FAQ-20, FAQ-21 |
| FI04 | [O que fazemos](https://unemat.br/site/aginov/o-que-fazemos) | C | FAQ-22 | — |
| FI05 | [Propriedade intelectual](https://aginov.unemat.br/propriedade-intelectual) | C | FAQ-06, FAQ-07 | — |
| FI06 | [Patentes](https://unemat.br/site/aginov/propriedade-intelectual) | C | FAQ-08, FAQ-09 | — |
| FI07 | [Programa de computador](https://unemat.br/site/aginov/inventores-independentes) | C | FAQ-10 | — |
| FI08 | [Marca](https://unemat.br/site/aginov/marca) | C | FAQ-11 | — |
| FI09 | [Formulários](https://unemat.br/site/aginov/formularios) | C | FAQ-12, FAQ-13, FAQ-14, FAQ-15 | — |
| FI10 | [Transferência de tecnologia](https://unemat.br/site/aginov/transferencia-de-tecnologia) | C | FAQ-16, FAQ-18 | — |
| FI11 | [Portfólio de tecnologias](https://aginov.unemat.br/portfolio-tecnologico) | C | FAQ-17 | FAQ-16 |
| FI12 | [Vitrine tecnológica](https://unemat.br/site/aginov/vitrine-tecnologica) | C | — | FAQ-17 |
| FI13 | [Serviços técnicos especializados](https://unemat.br/site/aginov/servicos-tecnicos-especializados) | C | FAQ-19, FAQ-20 | — |
| FI14 | [Alianças estratégicas](https://aginov.unemat.br/aliancas-estrategicas) | C | FAQ-21 | — |
| FI15 | [Pesquisa, Desenvolvimento e Inovação — PD&I](https://unemat.br/site/aginov/pesquisa-desenvolvimento-e-inovacao-pdi) | C | — | FAQ-21 |
| FI16 | [Ecossistema de inovação](https://unemat.br/site/aginov/ecossistema-de-inovacao) | C | FAQ-23 | FAQ-22 |
| FI17 | [Editais da UNEMAT](https://unemat.br/editais) | E | FAQ-24 | — |
| FI18 | [Editais e chamadas internas — PRPPG 2026](https://unemat.br/pro-reitoria/prppg/ano-2026) | E | — | FAQ-24 |
| FI19 | [Iniciação em inovação tecnológica — PRPPG](https://unemat.br/pro-reitoria/prppg/iniciacao-em-desenvolvimento-tecnologico-e-inovacao) | E | — | — |
| FI20 | [Normativas e resoluções](https://unemat.br/site/aginov/normativas-e-resolucoes) | E | — | — |
| FI21 | [Documentos — portal AGINOV](https://aginov.unemat.br/documentos) | E | — | FAQ-15 |
| FI22 | [Inovação e empreendedorismo — portal AGINOV](https://aginov.unemat.br/inovacao-empreendedorismo) | X | — | — |
| FI23 | [Serviços — portal AGINOV](https://aginov.unemat.br/servicos) | X | — | — |


## 7. Registro consolidado de cenários de teste

Não renumerar as âncoras CT. Cenários S e CF são catálogos de origem diferentes; quando compartilham CT, podem sobrepor-se, mas não são automaticamente equivalentes. Não somar 21 + 24 como quantidade de casos de teste independentes. O futuro plano deverá decidir a decomposição de cada CT, deduplicar semanticamente e manter os aliases de origem.

### 7.1 Cenários S (CASOS_DE_USO.md)


| Cenário | UC | Condição | Resultado esperado |
| --- | --- | --- | --- |
| CT-RF09/S01 | UC01 | Abrir a interface | Exibir saudação, finalidade, limites e aviso de privacidade |
| CT-RF03/S01 | UC02 | Categoria ativa, inativa e ausência de seleção | Exibir apenas ativas; permitir pergunta sem filtro |
| CT-RF01/S01 | UC03 | Entrada vazia ou acima do limite configurado | Rejeitar antes da busca |
| CT-RF02/S01 | UC03, UC04 | Fixture elegível correspondente a FAQ-01, limiares satisfeitos | Retornar conteúdo da fixture, sem gerar texto livre |
| CT-RF10/S01 | UC03 | Fixture elegível com fonte e revisão | Exibir referência e data de revisão |
| CT-RF11/S01 | UC04, UC05 | FAQ v0.1 original, pergunta canônica FAQ-01 | Excluir rascunho; fallback |
| CT-RF11/S02 | UC04, UC09 | Fixtures `expired`, `archived`, sem fonte válida e aprovação incompleta | Bloquear recuperação/aprovação conforme estado |
| CT-RF05/S01 | UC04, UC05 | Candidatos ambíguos ou baixa pontuação | Fallback sem resposta afirmativa |
| CT-RF05/S02 | UC05 | Solicitação de decisão administrativa individual | Orientação segura, sem decisão |
| CT-RF04/S01 | UC05 | Fallback com registro autorizado | Persistir metadados mínimos; não persistir pergunta bruta |
| CT-RF06/S01 | UC06 | Canal validado em fixture ou ambiente autorizado | Exibir referência configurada |
| CT-RF06/S02 | UC06 | Canal ausente ou não validado | Não inventar referência; impedir liberação institucional |
| CT-RF06/S03 | UC03, UC06 | Fixture de encaminhamento com conteúdo inspirado na FAQ-24 | Orientar consulta oficial, sem afirmar edital aberto |
| CT-RF08/S01 | UC07 | Feedback omitido, válido e inválido | Continuidade livre; registrar somente escolha válida |
| CT-RF07/S01 | UC08, UC09 | Contas internas com e sem permissão | Operações e aprovação limitadas às permissões |
| CT-RF12/S01 | UC08 | Duplicidade ou campos incompletos | Sinalizar ou impedir conforme regra, sem publicar item inválido |
| CT-RF13/S01 | UC10 | Eventos sintéticos com totais conhecidos | Agregados coerentes e sem identificação |
| CT-RF14/S01 | UC11 | Falha simulada de consulta/endpoint | Erro controlado, distinto de fallback |
| CT-RNF01/S01 | UC03, UC05, UC07 | Entrada sintética contendo dados pessoais | Nenhum texto bruto ou identificador pessoal nos registros de interação |
| CT-RNF10/S01 | UC10 | Evento sintético vencido e tentativa de acesso público | Exclusão conforme prazo aprovado e acesso negado |
| CT-RNF12/S01 | UC04 | Repetir consulta com base e configuração congeladas | Mesma decisão ou motivo de fallback |


### 7.2 Cenários CF (FLUXO_CONVERSACIONAL.md)


| Cenário | Condição preparada | Resultado esperado | CT relacionado |
| --- | --- | --- | --- |
| CF01 | Abertura da interface | Avisos, limites e controles acessíveis | CT-RF09, CT-RNF03 |
| CF02 | Categoria ativa/inativa e nenhuma seleção | Só ativas; pergunta sem seleção possível | CT-RF03 |
| CF03 | Entrada vazia, acima do limite ou categoria inválida | Orientação antes da busca | CT-RF01, CT-RNF02 |
| CF04 | Dado pessoal sintético detectado | Reformulação e nenhuma persistência de entrada | CT-RNF01 |
| CF05 | FAQ-01 em draft, pergunta canônica | Fallback; texto não emitido | CT-RF11, CT-RF05 |
| CF06 | Fixture elegível de FAQ-01, correspondência suficiente | Resposta cadastrada com fonte e revisão | CT-RF02, CT-RF10 |
| CF07 | Fixture elegível e `s1` abaixo de T | Fallback por baixa confiança | CT-RF05 |
| CF08 | `s1=T`, margem suficiente, demais condições satisfeitas | Resposta conforme proposta de limite inclusivo | CT-RF02, CT-RNF12 |
| CF09 | Empate entre dois itens ou diferença inferior a M | Fallback por ambiguidade | CT-RF05, CT-RNF12 |
| CF10 | Diferença igual a M, sem empate e limiar atendido | Resposta conforme proposta de margem inclusiva | CT-RF02, CT-RNF12 |
| CF11 | Duas variações do mesmo item e nenhum concorrente | Comparação por FAQ ID, sem falso empate entre variações | CT-RF02, CT-RNF12 |
| CF12 | Item expirado, arquivado, fonte inválida ou revisão ausente | Excluir item e não revelar resposta inelegível | CT-RF11, CT-RNF09 |
| CF13 | Pedido de decisão individual ou assunto fora do escopo | Fallback sem decisão administrativa | CT-RF05, CT-RF06 |
| CF14 | Fixture elegível de FAQ-24, destino válido | Encaminhar sem inventar edital ou prazo; contabilizar resposta, não fallback | CT-RF06, CT-RF10 |
| CF15 | Fallback sem canal validado | Limitação sem contato fictício | CT-RF06 |
| CF16 | Fallback com registro autorizado ou desabilitado | Metadados mínimos somente quando autorizado | CT-RF04, CT-RNF01, CT-RNF10 |
| CF17 | Falha isolada de gravação de fallback | Preservar orientação segura; registrar limitação técnica conforme política aprovada | CT-RF04, CT-RF14 |
| CF18 | Falha da consulta, pontuação inválida ou timeout | Erro controlado distinto de fallback | CT-RF14 |
| CF19 | Feedback ignorado, válido e inválido; erro de gravação | Facultativo; somente escolhas válidas persistidas | CT-RF08, CT-RNF01 |
| CF20 | Repetir entrada com versões/configuração fixas | Mesma decisão ou motivo | CT-RNF12 |
| CF21 | Navegação por teclado, leitor de tela, telas de referência | Estados e controles perceptíveis e operáveis | CT-RNF03, CT-RNF04 |
| CF22 | Categoria selecionada sem candidato elegível | Fallback; remover filtro explicitamente e repetir se desejado | CT-RF03, CT-RF05 |
| CF23 | Item retirado durante a consulta | Não emitir conteúdo inelegível | CT-RF11, CT-RNF09 |
| CF24 | Corpus reservado, ambiente fixo e gabarito | Calcular métricas previstas e relatar desvios | CT-RNF06, CT-RNF05 |


### 7.3 Lacunas de detalhamento e propostas de complemento

Das 27 âncoras CT, 23 aparecem em pelo menos um dos catálogos S ou CF. As quatro restantes possuem critério de aceitação e evidência esperada, porém nenhum cenário explícito nesses catálogos. As propostas abaixo não são testes executados nem novos requisitos; o sufixo S01 é reservado nesta minuta para ratificação no futuro CASOS_TESTE.md.


| CT / novo cenário proposto | Condição / procedimento resumido | Resultado esperado | Dependência |
| --- | --- | --- | --- |
| CT-RNF07/S01 | Inspecionar módulos e migrations; testar política de decisão de forma isolada com fixtures. | Separação conforme arquitetura; migrations versionadas; decisão isolável. | Protótipo e código disponíveis; P04, P09 |
| CT-RNF08/S01 | Em ambiente limpo, seguir README, instalar dependências, configurar banco PostgreSQL de teste, executar migrations, carga e testes. | Instalação reproduzível sem serviço pago; registrar comandos, versões e falhas. | Protótipo e documentação; P09 |
| CT-RNF11/S01 | Aplicar protocolo aprovado de tarefas e compreensão dos limites, ou inspeção documentada se não houver autorização para pessoas. | Registrar resultados e limitações; SUS somente com instrumento e amostra aprovados. | P08, P09; RN10 |
| CT-RNF13/S01 | Inspecionar Git/configuração por segredos e restrição local; verificar HTTPS apenas se exposição autorizada. | Sem credenciais versionadas; restrição local ou configuração de rede autorizada e verificada. | P09; política de implantação |


Outras lacunas qualitativas: CF05 e CT-RF11/S01 exemplificam FAQ-01, não os 24 itens; ampliar teste parametrizado da seção 6.1. Cenários compostos devem ser separados quando houver condições e resultados independentes (por exemplo, expiração, arquivamento e fonte inválida). RNF06 exige conjunto reservado e gabarito, ainda ausentes; RN09 proíbe confundir ajuste e avaliação final. P05 impede fixar valores arbitrários para limites e timeout; P06 impede presumir autorização de registros.

### 7.4 Indicadores de avaliação e ligações propostas

As definições e metas abaixo são as da seção 8 do REQUISITOS.md; os vínculos CT são propostas de consolidação, não medições. Usar denominador zero como não aplicável e registrar contagens. Cenários não executados não são aprovados. As métricas científicas e o protocolo devem ser aprovados antes da execução reservada.


| Indicador | Definição operacional | Meta preliminar | CT propostos |
| --- | --- | --- | --- |
| Adequação | Respostas julgadas adequadas / respostas emitidas | 80% ou mais | CT-RNF06, CT-RF02 |
| Cobertura segura | Respostas adequadas a perguntas em escopo / perguntas em escopo | 70% ou mais | CT-RNF06, CT-RF02 |
| Precisão do fallback | Fallbacks esperados e acionados / fallbacks acionados | 90% ou mais | CT-RNF06, CT-RF05 |
| Cobertura do fallback | Fallbacks esperados e acionados / perguntas que exigem fallback | 90% ou mais | CT-RNF06, CT-RF05 |
| Fluxos críticos | Cenários críticos aprovados / total de cenários críticos previstos | 100% | CT críticos definidos no plano |
| Rastreabilidade | Itens ativos com origem e revisão válidas / itens ativos | 100% | CT-RNF09, CT-RF10, CT-RF11 |
| Desempenho | Percentil 95 do processamento local, sem rede | Até 1 segundo | CT-RNF05 |
| Usabilidade | SUS, somente se instrumento e amostra aprovados | 68 ou mais | CT-RNF11 |
| Acessibilidade | Defeitos críticos abertos nos fluxos essenciais | Zero | CT-RNF03 |


## 8. Verificação de consistência e limites

Resultados da inspeção automatizada de tabelas e do CSV. Percentuais referem-se exclusivamente aos vínculos documentais, não à implementação, cobertura de código, aprovação institucional ou desempenho.


| Verificação | Resultado |
| --- | --- |
| RF/RNF presentes na matriz de UC e de fluxo | 27/27; prioridades originais: 22 Must, 5 Should |
| Concordância das associações UC e IDs CT entre as duas matrizes | 27/27 |
| RN presentes nos três documentos | 10/10 |
| UC e FC identificados na especificação | 11 UC e 10 FC; 12 FD identificadas |
| FAQ com IDs únicos e correspondência de intenção, categoria, fonte primária, tipo e estado nas duas matrizes | 24/24; perguntas canônicas conferidas na matriz de UC |
| IDs de requisitos no CSV | Todos resolvidos na especificação |
| Fontes primárias e complementares do CSV | 19 distintas; todas encontradas no inventário com URL e classe correspondentes; nenhuma classe X |
| Estado editorial | 24 draft; 0 approved; revisão sem data/responsável |
| CT reservados | 27/27 vinculados; 21 cenários S e 24 CF de origem |
| CT com cenário explícito em S ou CF | 23/27 (85,2%); quatro lacunas detalhadas na seção 7.3 |
| CT com evidência de execução inspecionada | 0/27; não há evidência de execução fornecida nos arquivos analisados |


### 8.1 Pontos de atenção para revisão

- A consistência de IDs não demonstra correção semântica integral. Revisar manualmente critérios e vínculos com a equipe e a orientadora.
- RNF08 é transversal aos UC01–UC11, mas não possui etapa pública de execução. RF07, RF12 e RF13 também dependem de manutenção e avaliação fora do fluxo público.
- A classificação C/E de fonte não substitui a aprovação, a validade e a responsabilidade editorial. RF11/RN01 bloqueiam todos os itens atuais. Não autorizar piloto somente com base na existência do CSV.
- A previsão de encaminhamento depende de canal validado (P02); sem ele, informar limitação e bloquear a liberação institucional, conforme FD11.
- A matriz não comprova conformidade com a LGPD, não avalia a vigência das páginas, não verifica outras branches e não registra autoria ou hash de commit.

## 9. Pendências, controle de mudanças e evidências futuras

Preservar P01–P10 do REQUISITOS.md; a prioridade de encaminhamento abaixo é proposta, não atribuição nominal de responsabilidades.


| ID | Decisão necessária (origem) | Responsável sugerido (origem) | Impacto principal (proposto) |
| --- | --- | --- | --- |
| P01 | Categorias, demandas e fontes | Pesquisador + AGINOV | OBJ01–OBJ02; categorias/FAQ |
| P02 | Canal oficial do fallback | AGINOV + orientadora | RF06; FD11; CT-RF06 |
| P03 | Política de conteúdo | AGINOV + equipe | RF10–RF12; RN01/RN06; FAQ |
| P04 | Matcher, limite e margem | Equipe + orientadora | RF02/RF05; FD06–FD10; RNF12 |
| P05 | Tamanho de entrada, timeout e limite de uso | Equipe técnica | RF01/RF14; FD01/FD04 |
| P06 | Privacidade e retenção | Orientadora + responsáveis institucionais | RF04; RNF01/RNF10; RN04/RN10 |
| P07 | Feedback e token | Equipe técnica | RF08; RN07; FC09 |
| P08 | Protocolo e metas | Orientadora + pesquisador | OBJ05; RNF05/RNF06/RNF11; RN09/RN10 |
| P09 | Versões, ambiente e acessibilidade | Equipe técnica | RNF03/RNF04/RNF07/RNF08/RNF13 |
| P10 | Prioridades e calendário | Orientadora + equipe | Todos; prioridades e prazo |


Procedimento proposto: registrar solicitação de mudança, motivo e origem; identificar IDs afetados nos índices inversos; revisar requisito, regra, UC, FC, FAQ e CT pertinentes; obter validação aplicável; atualizar versão e hashes; executar novamente os testes afetados quando houver implementação e protocolo; registrar resultado e limitações no relatório. Nunca reciclar um ID para um significado diferente. Se houver conflito com outra branch, conciliar antes de publicar.

### 9.1 Modelo de registro futuro de evidência

| CT / cenário | Versão do código e base | Ambiente / dados | Resultado esperado | Resultado observado | Estado | Evidência | Data / responsável |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CT-RF11 / S01 | A preencher | FAQ original em draft; ambiente a definir | Bloqueio de recuperação e fallback quando aplicável | Não observado | Não executado | — | — |

Estados propostos para execução futura: não executado, aprovado, reprovado, bloqueado, não aplicável (com justificativa). A matriz de rastreabilidade não atribui resultados de execução. O plano de testes deverá especificar pré-condições, dados, passos, resultado esperado e evidência para cada cenário, congelar a versão avaliada e definir severidade e critérios de entrada/saída.

## 10. Síntese para o relatório parcial

Na etapa de projeto do artefato tecnológico, foi consolidada uma matriz de rastreabilidade documental a partir da especificação de requisitos, dos casos de uso, do fluxo conversacional, da base preliminar de conhecimento e do inventário de fontes institucionais. A inspeção automatizada identificou vínculos para os 27 requisitos e as dez regras de negócio, com concordância dos identificadores de casos de uso e testes nas matrizes de origem. Os 24 itens da FAQ foram vinculados aos requisitos, fluxos e fontes correspondentes, mantendo-se todos em estado de rascunho.

Foram identificadas 27 âncoras de teste e 23 delas apresentam pelo menos um cenário explícito nos catálogos anteriores. Para as quatro lacunas restantes, foram propostos cenários complementares relacionados à manutenibilidade, reprodutibilidade, usabilidade e configuração segura. Esses resultados dizem respeito à consistência documental e à preparação da avaliação; não comprovam funcionamento do protótipo, qualidade das respostas, aprovação institucional ou execução dos testes.

## 11. Referências

- CHATBOT AGINOV. REQUISITOS.md, v0.1, 01 dez. 2026; CASOS_DE_USO.md, FLUXO_CONVERSACIONAL.md e FAQ.csv, v0.1, 02 dez. 2026; FONTES_INSTITUCIONAIS.md, v0.1, 01 dez. 2026. Cópias locais identificadas na seção 1.
- SOMMERVILLE, Ian. *Software engineering*. 10. ed. Global edition. Harlow: Pearson, 2016.
- PEFFERS, Ken et al. A design science research methodology for information systems research. *Journal of Management Information Systems*, v. 24, n. 3, p. 45–77, 2007/2008. DOI: 10.2753/MIS0742-1222240302.

| Versão | Data | Mudança | Estado |
| --- | --- | --- | --- |
| 0.1 | 02/12/2026 | Consolidação dos vínculos, verificação de consistência e proposta de quatro cenários complementares | Em revisão |

Próximas entregas: PLANO_TESTES.md, CASOS_TESTE.md e relatório parcial. Validar os objetivos com o plano individual oficial e conciliar a matriz com a versão efetivamente publicada no GitHub.
