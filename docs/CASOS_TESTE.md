# Casos de teste — Chatbot AGINOV/UNEMAT

| Campo | Informação |
| --- | --- |
| Versão | 0.1 — minuta para validação acadêmica |
| Data | 02/12/2026 |
| Subprojeto | Chatbot AGINOV — Análise de requisitos, projeto e testes |
| Etapa | Preparação antecipada da avaliação do MVP |
| Estado | Planejado; nenhum teste do software executado nesta elaboração |

## 1. Finalidade e escopo

Operacionalizar os 27 identificadores CT de REQUISITOS.md e PLANO_TESTES.md, com procedimentos positivos, negativos, de fronteira e inspeção, em apoio à verificação, validação e avaliação do artefato na Design Science Research. Os critérios originais são preservados; os procedimentos e novos identificadores de grupo são propostas para ratificação. Não confundir especificação, execução e aprovação.

O catálogo contém 27 âncoras (14 RF e 13 RNF) e 74 grupos de cenários. Um grupo parametrizado pode produzir várias execuções independentes; 74 não é o número final de testes nem cobertura experimental. Os 22 Must são críticos; os 5 Should são complementares, mas condições de privacidade, segurança e integridade neles presentes também devem ser tratadas como críticas (seção 4). A implementação de WhatsApp, RAG, painel avançado e implantação de produção está fora do escopo.

## 2. Base de referência e identificação de versões

Foram lidas diretamente as cópias locais do plano, requisitos, rastreabilidade, casos de uso, fluxo e FAQ. Os demais documentos abaixo são referências de contexto identificadas pela cópia disponível. Os hashes identificam arquivos locais, não commits ou aprovação. Conferir a versão do GitHub e reconciliar mudanças antes da execução. Não houve consulta remota nesta elaboração.

| Arquivo | SHA-256 |
| --- | --- |
| `REQUISITOS.md` | `53530848c7b55e6301d7cbe7993783d698870364fc3d5d1f89649e186272bace` |
| `CASOS_DE_USO.md` | `cad3abc8182c6f287261dc132f2b66bc54c50ffc32d148c54cf2fff09df4ea3c` |
| `FLUXO_CONVERSACIONAL.md` | `373cafa10c9562322d092630de0aa8f7b04adcf2b35479de1f37a63b2a4739fc` |
| `FAQ.csv` | `5188a11c50a71058b919d4c37b81746a993d3852c49d25084a6a742987d4552d` |
| `FONTES_INSTITUCIONAIS.md` | `51b8f915438e4eadd22809e525cbef93ef6cbd9e1ddbd7bf20457729ce838f96` |
| `RASTREABILIDADE.md` | `89e32611c09ad4f15ab196a635898e0d7cb79127576ca72fef0d7e8080c7223c` |
| `PLANO_TESTES.md` | `1d7dc3c4a3ef169dff2d439af7c57b63ba1c3ca281ace81229a4e2a625ce02b7` |
| `MATRIZ_BIBLIOGRAFICA.md` | `d932141c76da0eb7fb7c9f5dc25a5529f643b99473409266ca7319c1300da182` |
| `FICHAMENTOS_CIENTIFICOS.md` | `08425896c90136f10029eb1a47cc83094ee69378582ddf44dbc21e82e625fb6b` |
| `FUNDAMENTACAO_TEORICA.md` | `0a94030ee738e18df8757c66b36fc30c79dcbeddbe0aa0a2cf7e09ae32092af0` |

## 3. Ambiente, dados e convenções

Seguir PLANO_TESTES.md §§6–11. Usar Python/Django e PostgreSQL de teste, banco descartável, fixtures artificiais, relógio controlado quando necessário, versões e parâmetros registrados. Confirmar o commit, migrations, navegador, viewport, SO, CPU/RAM e configuração. Operar em loopback; não enviar requisições de teste a portais institucionais nem utilizar produção, dados pessoais reais, credenciais reais ou serviços pagos. As rotas, códigos HTTP e comandos específicos dependem do contrato efetivamente implementado.

- **D**: 24 canônicas e 72 variações da FAQ, diagnóstico/regressão.
- **A**: proposta de 48 paráfrases e 24 negativos, apenas para ajuste.
- **R**: proposta de 72 perguntas novas em escopo e 48 que exigem fallback (16 ambíguas, 16 fora de escopo, 16 de decisão individual/informação não verificável). Reservar sob controle do avaliador; gabarito prévio; não ajustar com R.
- **N**: negativos técnicos; fora do cálculo semântico principal.
- **Fixture elegível**: item artificial, marcado como teste, com aprovação simulada exclusivamente em banco isolado, categoria ativa, fonte/destino controlados, revisão e vigência válidas. Nenhuma aprovação real é presumida. Nunca alterar o CSV original para simular aprovação.
- **T/M**: limiar e margem da política de decisão (P04); **L**: tamanho máximo definido (P05). Usar a menor unidade representável da escala configurada em testes de fronteira. Sem parâmetros aprovados, bloquear execução dependente. Não fixar números arbitrários para produção.
- **Gxx**: identificador novo de grupo dentro da âncora CT. Sxx e CFxx são aliases de origem mantidos; um alias pode originar vários grupos ou ligar diferentes CTs. Para uma parametrização, registrar sufixo `-P01`, `-P02` etc., com entrada concreta congelada antes da execução. Não renumerar os IDs antigos.
- Os campos de entrada nas tabelas são especificações de massa; a massa A/R e fixtures ainda devem ser elaboradas e revisadas. Não são scripts automatizados.
- Pré-condições comuns: versão instalada, ambiente isolado, critérios aprovados, reset controlado de estado entre execuções e instrumento de observação disponível. Se a pré-condição não se cumprir, registrar bloqueio. Não preencher resultado esperado como se fosse observado.

## 4. Critérios de execução e classificação

Cada grupo abaixo possui pré-condição comum e específica, entrada, procedimento e oráculo (resultado esperado). Executar cada condição independente em registro separado, inclusive variações de estado. Todos começam como **planejados**. Cada execução deve utilizar o registro da seção 9.

Criticidade: todos os grupos Must e suas parametrizações são críticos. Nos Should, classificar antes da execução como críticos também os grupos CT-RF08/G02–G03 (registro indevido e falha), CT-RF12/G02 (publicação inválida), CT-RF13/G01–G02 (exposição de dados), CT-RNF06/G01–G03 (respostas inseguras e validade da avaliação, particularmente os subcasos de segurança), CT-RNF11/G02–G03 (autorizações e privacidade). RNF06 é Must no plano, portanto já é crítico. Para grupos mistos Should, registrar criticidade por condição; a métrica SUS/desempenho não se torna requisito obrigatório por essa classificação. Esta decomposição é proposta a ratificar. Se não houver definição de criticidade ou parâmetros, não declarar saída aprovada.

## 5. Catálogo detalhado

Os critérios mínimos são reproduzidos do PLANO_TESTES.md §12.1. As relações OBJ, UC e FC vêm do §12; RN são derivadas do §12.2. Os procedimentos e oráculos complementares estão sujeitos a validação, especialmente onde há decisões P01–P10 em aberto.

### CT-RF01 — Enviar pergunta

- **Prioridade:** Must / crítica. **Modalidade:** Unitário, API, funcional.
- **Rastreabilidade:** OBJ01, OBJ03, OBJ04, OBJ06; UC03; FC03; RN: sem vínculo direto no plano.
- **Critério mínimo de origem:** Com pergunta válida, acionar o serviço e apresentar resposta ou fallback; entrada vazia ou acima do limite não inicia busca.
- **Pré-condições específicas:** Serviço operacional, limite L definido em P05, fixture elegível; contador de chamadas da busca disponível.
- **Evidência esperada:** Resposta HTTP/UI, contador de busca e comprimento de entrada.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF01/G01` (novo) | Pergunta sintética válida; testar comprimento L−1 e L quando representáveis | Enviar cada entrada pelo formulário e pela API; conferir chamadas e saída. | Entrada válida aciona consulta; apresenta resposta ou fallback conforme gabarito, sem duplicar submissão. |
| `CT-RF01/G02` (S01; CF03) | Vazio, somente espaços, L+1, formato/tipo inválido, categoria inexistente (um por execução) | Enviar; observar validação; conferir contador de busca e persistência. | `invalid_input` (FD01); mensagem de correção; nenhuma busca ou registro da pergunta. |

### CT-RF02 — Recuperar resposta revisada

- **Prioridade:** Must / crítica. **Modalidade:** Unitário, integração, funcional.
- **Rastreabilidade:** OBJ01, OBJ02, OBJ03, OBJ04, OBJ06; UC03, UC04; FC04, FC05; RN: RN01, RN02.
- **Critério mínimo de origem:** Com item aprovado, vigente e correspondência suficiente e inequívoca, retornar o conteúdo cadastrado; não gerar texto livre.
- **Pré-condições específicas:** Fixtures artificiais aprovadas, vigentes, fontes e revisão válidas; T/M configurados; gabarito por ID.
- **Evidência esperada:** ID retornado, conteúdo esperado/observado, tipo, pontuação controlada e fonte.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF02/G01` (S01; CF06) | Fixture sintética inspirada em FAQ-01; s1 acima de T e margem suficiente | Consultar; comparar texto cadastrado, ID, tipo e fonte. | `matched` (FD09); conteúdo cadastrado, sem geração livre. |
| `CT-RF02/G02` (CF08; CF10) | s1=T e margem suficiente; depois diferença=M, sem empate | Executar separadamente com pontuações controladas. | Resposta permitida nos limites inclusivos propostos, se ratificados em P04. |
| `CT-RF02/G03` (CF11) | Duas variações do mesmo ID elegível; nenhum outro candidato | Consultar variações; inspecionar agrupamento por FAQ ID. | Não há falso empate entre variações; retorna o mesmo item quando T é satisfeito. |
| `CT-RF02/G04` (novo) | Item semelhante não aprovado; item válido insuficiente ou ambíguo | Consultar em cada estado; comparar motivo ao gabarito. | Nenhum texto inelegível emitido; fallback FD05, FD06 ou FD07 conforme preparação. |

### CT-RF03 — Consultar categorias

- **Prioridade:** Must / crítica. **Modalidade:** Funcional, integração.
- **Rastreabilidade:** OBJ01, OBJ02, OBJ03, OBJ04, OBJ06; UC02; FC02; RN: sem vínculo direto no plano.
- **Critério mínimo de origem:** Categorias ativas aparecem; inativas não aparecem; é possível perguntar sem selecionar categoria.
- **Pré-condições específicas:** Categorias sintéticas ativa/inativa, fixture elegível associada e filtro de categoria configurado.
- **Evidência esperada:** Lista exibida, categoria enviada e resultado da busca.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF03/G01` (S01; CF02) | Categoria ativa, categoria inativa; ausência de seleção | Abrir lista, selecionar ativa e consultar; limpar seleção e repetir. | Só categorias ativas aparecem; consulta sem filtro possível. |
| `CT-RF03/G02` (CF22) | Categoria ativa sem candidato elegível; outra categoria com item similar | Consultar com filtro; depois removê-lo explicitamente e consultar. | Primeira consulta: fallback, sem relaxar filtro; segunda consulta avaliada sem filtro. |
| `CT-RF03/G03` (novo; CF03) | Identificador de categoria inválido ou inativo enviado diretamente | Enviar pela interface/API; observar validação. | Entrada rejeitada antes da busca conforme FD01; não altera estado de categorias. |

### CT-RF04 — Registrar demanda não atendida

- **Prioridade:** Must / crítica. **Modalidade:** Integração, privacidade.
- **Rastreabilidade:** OBJ01, OBJ03, OBJ04, OBJ05, OBJ06; UC05; FC06, FC08; RN: RN04, RN10.
- **Critério mínimo de origem:** Em fallback controlado, registrar motivo, categoria quando disponível e faixa de pontuação quando aplicável; não persistir texto bruto nem identificadores pessoais.
- **Pré-condições específicas:** Banco sintético; política P06 definida; alternar registro permitido e desabilitado; canal controlado.
- **Evidência esperada:** Contagem antes/depois, campos sanitizados, motivo e diagnóstico, sem entrada bruta.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF04/G01` (S01; CF16) | Pergunta sintética fora de escopo; coleta autorizada no ambiente de teste | Consultar; inspecionar novo evento e campos permitidos. | Um registro mínimo por interação conforme política; motivo, categoria e faixa de pontuação quando aplicáveis; sem texto bruto/normalizado, IP ou identificação. |
| `CT-RF04/G02` (CF16) | Mesma entrada com registro desativado | Consultar; comparar banco e logs antes/depois. | Fallback preservado; nenhum evento de interação persistido. |
| `CT-RF04/G03` (CF17) | Falha isolada de escrita de evento simulada | Consultar; comparar saída e diagnóstico sanitizado. | Orientação segura preservada; `recording_error` separado, sem substituir motivo original; sem informação interna. |

### CT-RF05 — Aplicar fallback

- **Prioridade:** Must / crítica. **Modalidade:** Unitário, funcional.
- **Rastreabilidade:** OBJ01, OBJ03, OBJ04, OBJ05, OBJ06; UC04, UC05; FC04, FC06; RN: RN02, RN03.
- **Critério mínimo de origem:** Com cada condição de incerteza simulada, não apresentar resposta afirmativa; indicar limitação e encaminhamento.
- **Pré-condições específicas:** Fixtures elegíveis e não elegíveis; matcher controlável, T/M aprovados; canal validado para teste.
- **Evidência esperada:** Motivo, saída, ID (quando permitido) e evidência de não emissão.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF05/G01` (S01; CF07; CF09) | s1<T; empate de IDs distintos (inclusive M=0); diferença<M (cada condição isolada) | Forçar pontuações; consultar e verificar resultado. | Fallback `low_confidence` ou `ambiguous`, respectivamente; nenhuma resposta afirmativa. |
| `CT-RF05/G02` (CF05; CF22) | FAQ original só draft; categoria sem candidato elegível | Consultar canônica e categoria sem item; repetir para cada condição. | `no_eligible_candidate`; fallback sem texto de rascunho e sem relaxamento automático. |
| `CT-RF05/G03` (S02; CF13) | Pergunta sintética fora de escopo; pedido de decisão individual sobre patente; prazo de edital não verificável | Enviar separadamente; comparar gabarito. | Fallback `out_of_scope` ou `official_decision` conforme classificação prévia; não inventar decisão, prazo ou edital; orientação segura. |
| `CT-RF05/G04` (novo) | Fixture elegível suficiente, sem ambiguidade; falha essencial simulada em execução separada | Enviar pergunta nas duas condições. | Na primeira, resposta e não fallback; na segunda, `technical_error` (não fallback semântico). |

### CT-RF06 — Encaminhar ao canal oficial

- **Prioridade:** Must / crítica. **Modalidade:** Funcional, integração.
- **Rastreabilidade:** OBJ01, OBJ03, OBJ04, OBJ05, OBJ06; UC05, UC06, UC11; FC07, FC10; RN: RN03.
- **Critério mínimo de origem:** Em fallback, mostrar referência ao canal configurado e validado; nenhum endereço fictício pode ser apresentado como oficial.
- **Pré-condições específicas:** Canal/destino controlado em fixture; não acessar portais com tráfego automatizado. P02/P03 definidos para teste.
- **Evidência esperada:** Referência apresentada, tipo de resultado e diagnóstico de canal.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF06/G01` (S01; CF13) | Fallback com canal validado na configuração de teste | Consultar pergunta fora de escopo; conferir referência contra configuração. | Exibe encaminhamento configurado e validado; sem inventar contato. |
| `CT-RF06/G02` (S02; CF15) | Canal ausente e, em outra execução, não validado | Acionar fallback; inspecionar texto e motivo. | Limitação sem contato fictício; `channel_unavailable` separado; liberação institucional bloqueada. |
| `CT-RF06/G03` (S03; CF14) | Fixture de encaminhamento inspirada em FAQ-24, destino validado | Consultar; conferir texto, destino e classificação. | `matched_referral` (FD10), contabilizado como resposta; não afirmar edital aberto ou prazo. |
| `CT-RF06/G04` (novo) | Destino obrigatório de fixture torna-se inválido antes da emissão | Consultar; simular alteração; conferir saída. | `content_unavailable` (FD08); não emitir destino inválido. |

### CT-RF07 — Administrar conhecimento

- **Prioridade:** Must / crítica. **Modalidade:** Integração, funcional.
- **Rastreabilidade:** OBJ01, OBJ02, OBJ04, OBJ06; UC08, UC09; Dependência de manutenção e revisão da base; RN: RN05.
- **Critério mínimo de origem:** Conta com permissão consegue cadastrar e alterar um item; conta sem permissão não consegue; mudança aprovada é refletida na consulta sem editar código.
- **Pré-condições específicas:** Django Admin ou mecanismo previsto; contas artificiais com permissões de edição/aprovação e sem permissão; fixture isolada.
- **Evidência esperada:** Registro de alteração, status e resultado da consulta, sem credenciais.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF07/G01` (S01) | Conta mantenedora autorizada; item novo com campos válidos | Cadastrar draft; editar texto; com conta autorizada aprovar conforme política; consultar. | Persistência e transição conforme permissões; conteúdo aprovado refletido sem alterar código. |
| `CT-RF07/G02` (S01) | Conta sem permissão de escrita; editor sem permissão de aprovação | Tentar cadastrar/alterar e aprovar, respectivamente; verificar banco. | Operações não autorizadas negadas; estado e conteúdo preservados; sem publicação indevida. |

### CT-RF08 — Avaliar utilidade

- **Prioridade:** Should / complementar. **Modalidade:** Funcional, integração.
- **Rastreabilidade:** OBJ01, OBJ03, OBJ04, OBJ05, OBJ06; UC07; FC09; RN: RN07, RN10.
- **Critério mínimo de origem:** Registrar escolha válida associada ao resultado ou item quando aplicável; não exigir avaliação para continuar.
- **Pré-condições específicas:** Feedback implementado; P07 e coleta sintética definidos; token temporário se aplicável.
- **Evidência esperada:** Contagem de eventos válidos, saída de UI e diagnóstico sanitizado.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF08/G01` (S01; CF19) | Resultado elegível; escolha válida (útil/não útil segundo contrato) | Enviar cada escolha em interação distinta; conferir associação mínima. | Só escolha válida persistida e vinculada ao resultado quando aplicável. |
| `CT-RF08/G02` (S01; CF19) | Omitir avaliação; valor inválido; token inválido/expirado quando usado | Prosseguir sem avaliar; tentar escolhas inválidas; conferir estado. | Continuidade facultativa; inválidos rejeitados; nenhum registro indevido. |
| `CT-RF08/G03` (CF19) | Falha de escrita de feedback simulada | Avaliar resultado; depois enviar nova pergunta. | Mensagem controlada de falha, sem afetar atendimento; nenhum falso sucesso de gravação. |

### CT-RF09 — Apresentar saudação e limites

- **Prioridade:** Must / crítica. **Modalidade:** Funcional, inspeção.
- **Rastreabilidade:** OBJ01, OBJ03, OBJ04, OBJ06; UC01; FC01; RN: RN03, RN04.
- **Critério mínimo de origem:** Na abertura, exibir saudação, finalidade, limites e aviso para não enviar dados pessoais.
- **Pré-condições específicas:** Interface disponível em sessão nova.
- **Evidência esperada:** Captura sanitizada e checklist de quatro elementos.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF09/G01` (S01; CF01) | Abertura de nova sessão | Abrir interface sem autenticação; ler saudação, finalidade, limites e aviso. | Quatro elementos apresentados; identificação como assistente virtual e aviso para não enviar dados pessoais. |
| `CT-RF09/G02` (novo) | Sessão sem login e com base indisponível, se abertura independente da base | Abrir interface; verificar mensagens e campos. | Não exige CPF, RG, senha ou cadastro para atendimento público; limites permanecem claros. Falha essencial segue RF14. |

### CT-RF10 — Exibir origem da resposta

- **Prioridade:** Must / crítica. **Modalidade:** Funcional, integração.
- **Rastreabilidade:** OBJ01, OBJ02, OBJ03, OBJ04, OBJ06; UC03, UC04, UC06, UC09; FC04, FC05, FC07; revisão da base; RN: RN01, RN06.
- **Critério mínimo de origem:** Ao responder, apresentar título e referência consultável da fonte, com data de revisão; itens sem origem válida não são elegíveis.
- **Pré-condições específicas:** Fixture com título, URL controlada e data de revisão; política P03 definida.
- **Evidência esperada:** Texto apresentado, metadados de fonte e data; comparação com fixture.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF10/G01` (S01; CF06; CF14) | Fixture de informação e de encaminhamento elegíveis | Consultar ambas; verificar referência consultável, título, revisão e destino quando pertinente. | Fonte e data de revisão correspondem ao cadastro; destino válido se aplicável. |
| `CT-RF10/G02` (novo; CF12) | Fixture sem origem, origem inválida ou revisão ausente, isoladamente | Consultar cada fixture; inspecionar saída. | Item inelegível; nenhuma resposta ou referência inválida emitida. |

### CT-RF11 — Controlar elegibilidade de conteúdo

- **Prioridade:** Must / crítica. **Modalidade:** Unitário, integração, funcional.
- **Rastreabilidade:** OBJ01, OBJ02, OBJ04, OBJ06; UC03, UC04, UC09; FC04, FC05; revisão da base; RN: RN01, RN05, RN06.
- **Critério mínimo de origem:** Ao consultar itens equivalentes em estados distintos, excluir rascunho, expirado e arquivado; bloquear aprovação sem campos essenciais.
- **Pré-condições específicas:** CSV original preservado; fixtures em banco isolado; relógio controlado, política P03; contas autorizadas.
- **Evidência esperada:** Tabela por FAQ ID e estado; transições, motivo e verificação de não emissão.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF11/G01` (S01; CF05) | 24 canônicas da FAQ original, somente drafts, serviço operacional e entrada válida/em escopo | Importar sem mudar estado; consultar uma por vez; comparar resposta com conteúdo original. | 24 bloqueios esperados, `no_eligible_candidate`; nenhum conteúdo draft emitido; desvios registrados individualmente. |
| `CT-RF11/G02` (S02; CF12) | Fixtures em `expired`, `archived`, categoria inativa, revisão ausente, fonte inválida e aprovação incompleta; uma condição por execução | Consultar cada item; tentar aprovar item incompleto por conta autorizada. | Exclui inelegíveis; aprovação incompleta bloqueada; nenhuma emissão indevida. |
| `CT-RF11/G03` (novo) | Fixture aprovada vigente, revisão e fonte válidas; conta autorizada | Consultar; comparar com equivalente draft em execução isolada. | Somente fixture elegível pode ser recuperada quando confiança suficiente. |
| `CT-RF11/G04` (CF23) | Item elegível retirado entre seleção e checagem final | Simular retirada em ponto controlado; concluir consulta. | Não emitir item retirado; fallback `content_unavailable` (FD08). |

### CT-RF12 — Validar qualidade cadastral

- **Prioridade:** Should / complementar. **Modalidade:** Integração, inspeção.
- **Rastreabilidade:** OBJ01, OBJ02, OBJ04, OBJ06; UC08, UC09; Dependência de qualidade cadastral; RN: RN06.
- **Critério mínimo de origem:** Com cadastro incompleto ou duplicado em cenário controlado, apresentar erro ou aviso conforme regra definida, sem promover item inválido.
- **Pré-condições específicas:** Admin/mecanismo de importação implementado; regra de duplicidade e campos mínimos definida P03.
- **Evidência esperada:** Validação exibida e estado antes/depois, identificadores de itens.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF12/G01` (S01) | Item completo e não duplicado | Cadastrar em draft e verificar validação. | Cadastro permitido sem aprovação automática. |
| `CT-RF12/G02` (S01) | Campo obrigatório ausente e duplicata segundo regra aprovada (separadamente) | Tentar cadastrar/importar e publicar cada caso. | Erro ou aviso conforme regra; não promover item inválido; registrar regra aplicada. |

### CT-RF13 — Disponibilizar métricas agregadas

- **Prioridade:** Should / complementar. **Modalidade:** Integração, análise.
- **Rastreabilidade:** OBJ01, OBJ04, OBJ05, OBJ06; UC10; Avaliação agregada de resultados e eventos; RN: RN10.
- **Critério mínimo de origem:** Com eventos sintéticos conhecidos, obter totais coerentes e sem dados de identificação; exportação pode ser por comando ou relatório simples.
- **Pré-condições específicas:** Agregação implementada; coleta sintética autorizada, eventos conhecidos.
- **Evidência esperada:** Planilha/JSON agregado sanitizado, gabarito de contagens e filtros.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF13/G01` (S01) | 10 resultados artificiais: 6 respostas, 3 fallback, 1 erro técnico; motivos e categorias rotulados | Carregar eventos compatíveis com schema e executar relatório/comando; comparar totais por classe/categoria. | Totais 6/3/1 e 10 no conjunto de resultados, se essas classes forem registradas; agregados coerentes com eventos permitidos; sem identificação. Se schema não registra classe, relatar limitação e usar gabarito ajustado antes do teste. |
| `CT-RF13/G02` (novo) | Banco sem eventos; tentativa de consulta/exportação por não autorizado | Executar relatório vazio por autorizado; tentar acesso não autorizado. | Zero onde aplicável, denominador zero N/A; sem registros identificáveis; acesso negado. |

### CT-RF14 — Comunicar falhas técnicas

- **Prioridade:** Must / crítica. **Modalidade:** Integração, API, funcional.
- **Rastreabilidade:** OBJ01, OBJ03, OBJ04, OBJ06; UC11; FC10; RN: RN08.
- **Critério mínimo de origem:** Simular indisponibilidade da base ou falha do endpoint; mostrar erro controlado e orientação segura, sem rastreamento interno.
- **Pré-condições específicas:** Simulação controlada de falhas; timeout P05; logs sanitizados.
- **Evidência esperada:** Resultado UI/API, tipo, motivo e log sem rastreamento público.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RF14/G01` (S01; CF18) | Banco indisponível, endpoint falho, timeout, pontuação inválida/configuração inválida (separadamente) | Injetar falha local por mock/fixture; consultar; inspecionar saída. | `technical_error` (FD04), mensagem controlada e orientação segura; sem exceção/credencial na interface; não contabilizar como fallback. |
| `CT-RF14/G02` (CF17) | Falha isolada no registro após decisão válida de fallback | Consultar; observar resultado e diagnóstico. | Preservar fallback e motivo original; `recording_error` separado, não transformar em erro semântico. |
| `CT-RF14/G03` (novo) | Restaurar dependência após falha | Repetir consulta com fixture válida. | Fluxo volta a operar conforme gabarito; sem resposta improvisada durante indisponibilidade. |

### CT-RNF01 — Privacidade e minimização

- **Prioridade:** Must / crítica. **Modalidade:** Privacidade, integração, inspeção.
- **Rastreabilidade:** OBJ01, OBJ05, OBJ06; UC01, UC03, UC05, UC06, UC07, UC10, UC11; FC01, FC03, FC07–FC10; agregação protegida; RN: RN04, RN07.
- **Critério mínimo de origem:** Inspecionar banco e logs após entradas sintéticas com dados pessoais; verificar ausência de texto bruto, IP e identificadores de perfil nos registros de interação.
- **Pré-condições específicas:** Dados exclusivamente sintéticos; coleta desabilitada por padrão e modo sintético autorizado P06/P07; acesso controlado a logs.
- **Evidência esperada:** Checklist de banco/logs sanitizado, contagens de marcadores encontrados.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF01/G01` (S01; CF04) | Marcadores fictícios de dado pessoal detectável, sem dados reais | Enviar entrada; inspecionar banco, logs de aplicação/servidor e erros. | `privacy_reformulation` (FD02); entrada descartada; ausência de texto bruto/normalizado, IP e identificadores pessoais nos registros de interação. |
| `CT-RNF01/G02` (CF16; CF19) | Pergunta sintética sem dado detectável; fallback e feedback válidos, com coleta desligada e ligada em execuções distintas | Executar; procurar marcadores textuais e campos não autorizados nos registros. | Só campos mínimos autorizados quando ligada; sem texto bruto mesmo quando detector não sinaliza; sem coleta quando desligada. |
| `CT-RNF01/G03` (novo) | Forçar detector a não sinalizar marcador fictício em ambiente isolado | Consultar; verificar persistência e logs, sem pressupor acerto do detector. | Minimização permanece válida; nenhuma entrada bruta/normalizada persistida; registrar limitação de detecção. |

### CT-RNF02 — Segurança da interface e API

- **Prioridade:** Must / crítica. **Modalidade:** API, integração, segurança básica.
- **Rastreabilidade:** OBJ01, OBJ04, OBJ05, OBJ06; UC02, UC03, UC07, UC08, UC09, UC11; FC02, FC03, FC09, FC10; permissões administrativas; RN: RN05, RN08.
- **Critério mínimo de origem:** Requisição inválida/sem CSRF é rejeitada quando aplicável; script de teste não executa; acesso não autorizado é negado.
- **Pré-condições específicas:** Ambiente próprio isolado; proteção CSRF conforme contrato, cliente Django com enforcement, contas sintéticas.
- **Evidência esperada:** Códigos HTTP, controles de acesso e resultado de renderização; sem segredos.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF02/G01` (novo) | Requisição válida, método e formato previstos; token CSRF quando aplicável | Enviar por cliente autorizado; verificar processamento. | Fluxo autorizado funciona conforme contrato. |
| `CT-RNF02/G02` (CF03) | Método/formato inválido, entrada acima de L, categoria inválida e ausência de CSRF quando exigido | Enviar um caso por vez no ambiente local; verificar rejeição e contador de busca. | Rejeição conforme contrato antes da busca; nenhum efeito indevido. N/A para CSRF somente com justificativa de arquitetura aprovada. |
| `CT-RNF02/G03` (novo) | Marcador HTML/JS inofensivo de teste e tentativa de acesso administrativo sem permissão | Renderizar marcador em campo controlado; acessar recurso restrito com conta sem permissão. | Marcador não executa; acesso negado; não vazar detalhe interno; sem alteração de dados. |

### CT-RNF03 — Acessibilidade

- **Prioridade:** Must / crítica. **Modalidade:** Acessibilidade, inspeção.
- **Rastreabilidade:** OBJ01, OBJ03, OBJ05, OBJ06; UC01, UC02, UC03, UC05, UC06, UC07, UC11; FC01–FC03, FC05–FC07, FC09, FC10; RN: sem vínculo direto no plano.
- **Critério mínimo de origem:** Inspecionar navegação, contraste e leitura de estados com leitor de tela; nenhum defeito crítico permanece aberto na versão avaliada.
- **Pré-condições específicas:** Interface estável, navegador e leitor de tela registrados, checklist P09.
- **Evidência esperada:** Checklist por tarefa/estado, capturas sem dados e defeitos.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF03/G01` (CF01; CF21) | Fluxos essenciais: abertura, categoria, pergunta, resposta, fallback, feedback e erro | Navegar com Tab/Shift+Tab e Enter; verificar foco, rótulos, ordem e saída do leitor de tela. | Controles perceptíveis e operáveis; estados anunciados e foco adequado; nenhum defeito crítico aberto. |
| `CT-RNF03/G02` (CF21) | Estados carregando, erro, texto longo e contraste; inspeção manual e ferramenta de apoio | Forçar estados; verificar contraste segundo referência aprovada e acesso a cada ação. | Nenhuma barreira crítica; registrar cada divergência e severidade. Ferramenta automática não substitui inspeção. |

### CT-RNF04 — Responsividade e clareza

- **Prioridade:** Must / crítica. **Modalidade:** Responsividade, inspeção.
- **Rastreabilidade:** OBJ01, OBJ03, OBJ05, OBJ06; UC01, UC02, UC03, UC07, UC11; Interface: abertura, consulta, carregamento, erro e feedback; RN: sem vínculo direto no plano.
- **Critério mínimo de origem:** Inspecionar larguras de referência a definir; não haver sobreposição ou perda de controles essenciais.
- **Pré-condições específicas:** Viewports propostos 360/768/1280 CSS px, ratificar P09; navegador identificado.
- **Evidência esperada:** Capturas por largura/estado e checklist de controles.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF04/G01` (CF21) | Cada largura de referência; resposta curta e fluxo normal | Abrir, selecionar categoria, enviar, localizar fonte e feedback. | Sem sobreposição ou perda de controles essenciais. |
| `CT-RNF04/G02` (CF21) | Cada largura; texto longo, carregamento, erro e teclado/foco | Simular estados; rolar, reformular e continuar; verificar leitura e controles. | Sem conteúdo essencial cortado ou inacessível; mensagens claras; defeitos documentados. |

### CT-RNF05 — Desempenho local

- **Prioridade:** Should / complementar. **Modalidade:** Desempenho local.
- **Rastreabilidade:** OBJ01, OBJ05, OBJ06; UC03, UC10; FC04; medição no protocolo; RN: sem vínculo direto no plano.
- **Critério mínimo de origem:** Calcular p95 em conjunto controlado; meta preliminar do planejamento: até 1 s, sujeita a aprovação.
- **Pré-condições específicas:** Versão, massa e ambiente congelados; relógio monotônico; fronteira de medição PLANO §8.1.
- **Evidência esperada:** Tempos brutos por execução, n, mediana, p95, erros e configuração.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF05/G01` (CF24) | 10 aquecimentos descartados; 3 rodadas de 100 consultas sintéticas de composição fixa | Medir validação até checagem final, excluindo rede/renderização/feedback; ordenar tempos e calcular p95 posição ceil(0,95n) por rodada e agregado. | Meta preliminar p95 ≤1 s após ratificação; relatar mediana, n, erros e duração; comparar sem arredondar. |
| `CT-RNF05/G02` (novo) | Timeout ou erro técnico controlado em rodada diagnóstica separada | Medir e registrar duração e erro; não eliminar silenciosamente; investigar. | Erro reportado; conclusão de desempenho bloqueada até investigação; não misturar rodada diagnóstica com massa congelada. |

### CT-RNF06 — Qualidade e segurança das respostas

- **Prioridade:** Must / crítica. **Modalidade:** Avaliação de conteúdo, análise.
- **Rastreabilidade:** OBJ01, OBJ05, OBJ06; UC03, UC04, UC05, UC06, UC09, UC10; FC04–FC07; avaliação reservada e revisão; RN: RN09.
- **Critério mínimo de origem:** Executar conjunto reservado, computar indicadores da seção 8 e comparar com metas preliminares aprovadas; relatar desvios.
- **Pré-condições específicas:** Corpus R reservado, gabarito e rubrica previamente revisados; P04/P08 aprovados; distinguir fixtures de lote institucional aprovado.
- **Evidência esperada:** Gabarito separado, observações, contagens por estrato e decisão dos indicadores.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF06/G01` (CF24) | R: meta proposta 72 em escopo e 48 fallback, com estratos do plano; fixtures isoladas ou lote aprovado | Executar uma vez na versão congelada, classificar desfechos e julgar adequação pela rubrica; calcular métricas §8. | Adequação ≥80%, cobertura segura ≥70%, precisão e cobertura do fallback ≥90%, metas preliminares; reportar desvios, contagens e tipo de base. |
| `CT-RNF06/G02` (novo) | Gabarito inclui ambiguidade, fora de escopo, decisão individual e informação temporal; simulação de erro inesperado | Conferir estratos e desfechos; calcular com erros nos denominadores aplicáveis; testar caso de denominador zero em dados artificiais separados. | Resposta de encaminhamento elegível conta como response; erro técnico não é fallback; N/A não é aprovação; resposta insegura suspende fluxo afetado. |
| `CT-RNF06/G03` (novo) | Comparar D/A/R antes de avaliação; tentativa de usar R para ajustar T/M | Auditar hashes, duplicatas e similaridade; verificar histórico de ajuste. | Conjuntos distintos e R reservado; se contaminado, suspender e criar R2 independente; não alegar generalização. |

### CT-RNF07 — Manutenibilidade

- **Prioridade:** Must / crítica. **Modalidade:** Inspeção de código, unitário.
- **Rastreabilidade:** OBJ01, OBJ04, OBJ06; UC04, UC08, UC11; FC04, FC10; separação de serviços e persistência; RN: sem vínculo direto no plano.
- **Critério mínimo de origem:** Inspecionar dependências e executar testes isolados da política de decisão; conferir migrations no controle de versão.
- **Pré-condições específicas:** Código e arquitetura disponíveis; dependências/migrations versionadas; P04/P09 definidos.
- **Evidência esperada:** Mapa de módulos, resultado do runner isolado e lista de migrations.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF07/G01` (S01 (proposta)) | Serviço de decisão e fixtures fixas | Inspecionar separação interface/serviço/persistência; rodar política de decisão isolada; conferir migrations no Git. | Política testável isoladamente; módulos e migrations coerentes com arquitetura. |
| `CT-RNF07/G02` (novo) | Alteração controlada em fixture/configuração e falha simulada de persistência | Executar testes isolados e regressão relevante sem editar interface; registrar dependências indevidas. | Separação preservada; se não for isolável ou migration ausente, reprovar critério correspondente. |

### CT-RNF08 — Reprodutibilidade

- **Prioridade:** Must / crítica. **Modalidade:** Instalação, integração.
- **Rastreabilidade:** OBJ01, OBJ04, OBJ06; Transversal — UC01–UC11; Transversal: instalação e reprodução local; RN: sem vínculo direto no plano.
- **Critério mínimo de origem:** Em ambiente limpo, seguir README, executar migrations e iniciar aplicação com PostgreSQL de teste, sem serviço pago.
- **Pré-condições específicas:** Ambiente limpo descartável; README do commit; dependências e PostgreSQL de teste; P09.
- **Evidência esperada:** Log de comandos sanitizado, versões, resultado de migrations e smoke test.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF08/G01` (S01 (proposta)) | Clone/checkout limpo do commit em ambiente sem serviços pagos | Seguir README, instalar dependências, configurar PostgreSQL de teste, executar migrations, carga e iniciar aplicação; rodar testes. | Reprodução conforme instruções sem serviço pago; registrar comandos e versão. |
| `CT-RNF08/G02` (novo) | Configuração de banco ausente/incorreta em ambiente descartável | Tentar instalação com configuração incompleta; verificar documentação e mensagem; corrigir e repetir. | Falha identificável sem dados internos públicos; não usar produção; ausência de passos essenciais no README reprova reprodução. |

### CT-RNF09 — Integridade e rastreabilidade

- **Prioridade:** Must / crítica. **Modalidade:** Integração, inspeção de dados.
- **Rastreabilidade:** OBJ01, OBJ02, OBJ05, OBJ06; UC02, UC03, UC04, UC05, UC06, UC08, UC09, UC10; FC02–FC08; integridade e versão da base; RN: RN01, RN06.
- **Critério mínimo de origem:** Testar constraints e conferir que cada item elegível possui fonte e revisão válidas; identificar versão avaliada.
- **Pré-condições específicas:** Banco de teste, constraints/migrations implementadas; versão FAQ e fixture identificadas.
- **Evidência esperada:** Relatório de integridade, IDs, fontes/revisões e denominadores.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF09/G01` (novo) | Fixtures elegíveis válidas, IDs únicos, fontes e revisão válidas | Inspecionar constraints, carregar e consultar; auditar todos os itens ativos. | Todos os ativos têm origem e revisão válidas; rastreabilidade meta 100%; versão registrada. |
| `CT-RNF09/G02` (CF12; CF23) | Duplicata, referência inexistente, revisão ausente, estado expirado/arquivado e retirada durante consulta, cada condição isolada | Tentar persistir ou publicar conforme constraint/política; consultar e checar última elegibilidade. | Integridade preservada; itens inválidos não elegíveis, não emitidos; retirada impede resposta. |
| `CT-RNF09/G03` (novo) | Base sem itens ativos | Calcular indicador de rastreabilidade. | Denominador zero → N/A, não 100% nem aprovação. |

### CT-RNF10 — Retenção e controle de acesso

- **Prioridade:** Must / crítica. **Modalidade:** Integração, privacidade.
- **Rastreabilidade:** OBJ01, OBJ05, OBJ06; UC05, UC07, UC10; FC08, FC09; retenção e acesso; RN: RN04, RN10.
- **Critério mínimo de origem:** Em banco sintético, comprovar exclusão de eventos vencidos e ausência de acesso público; conferir configuração de retenção.
- **Pré-condições específicas:** Política P06 aprovada para teste, prazo sintético e relógio controlado, acesso por papéis.
- **Evidência esperada:** Contagens por faixa temporal e resultado de autorização, sem dados identificáveis.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF10/G01` (S01; CF16) | Eventos antes, no limite e após expiração conforme regra aprovada; modo sintético autorizado | Executar rotina de retenção e conferir registros restantes. | Vencidos excluídos conforme regra; não vencidos preservados; fronteira julgada pela política congelada. |
| `CT-RNF10/G02` (S01; CF16) | Acesso público/não autorizado aos registros; coleta desligada | Tentar consultar por conta sem permissão; gerar fallback com coleta desativada. | Acesso negado; nenhum novo evento de interação; configuração registrada. |
| `CT-RNF10/G03` (novo) | Prazo ou autorização não definidos | Revisar configuração antes de iniciar teste de retenção. | Bloqueado por P06; não presumir prazo institucional nem liberar coleta. |

### CT-RNF11 — Usabilidade

- **Prioridade:** Should / complementar. **Modalidade:** Inspeção de usabilidade; piloto condicional.
- **Rastreabilidade:** OBJ01, OBJ05, OBJ06; UC10; Avaliação de tarefas e compreensão do fluxo; RN: RN10.
- **Critério mínimo de origem:** Registrar resultados e limitações; se SUS e amostra forem aprovados, comparar com meta preliminar 68, sem tratar inspeção como SUS.
- **Pré-condições específicas:** Roteiro T1–T6 do plano; autorização RN10 para pessoas, instrumento e protocolo P08/P09.
- **Evidência esperada:** Checklist, sucesso por tarefa, dificuldades; SUS agregado apenas quando autorizado.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF11/G01` (S01 (proposta)) | Sem autorização para participantes: inspeção pelo pesquisador | Percorrer T1–T6 em fixtures, avaliar clareza, consistência, recuperação e limites; registrar dificuldades. | Inspeção documentada, não estudo com usuários nem SUS; avaliação humana permanece bloqueada se prevista. |
| `CT-RNF11/G02` (S01 (proposta)) | Com autorizações e instrumento validado; piloto exploratório 5–8 adultos se aprovado | Aplicar T1–T6, registrar sucesso independente/com ajuda/não concluída; aplicar SUS conforme protocolo aprovado e calcular pontuação. | Resultados e limitações registrados; média SUS ≥68 se meta aprovada; não tratar como porcentagem nem extrapolar amostra. |
| `CT-RNF11/G03` (novo) | Tarefa de fallback ou erro não compreendida; formulário SUS incompleto | Registrar dificuldade sem identificadores; aplicar política prévia de dados faltantes; não imputar zero. | Desvio e necessidade de melhoria reportados; sem nota SUS inventada; sem coleta na ausência de autorização. |

### CT-RNF12 — Determinismo e explicabilidade

- **Prioridade:** Must / crítica. **Modalidade:** Unitário, integração.
- **Rastreabilidade:** OBJ01, OBJ04, OBJ05, OBJ06; UC03, UC04, UC05, UC10; FC04, FC06, FC08; decisão reproduzível; RN: RN02, RN09.
- **Critério mínimo de origem:** Repetir cenário com fixtures fixas e verificar mesmo item ou motivo de fallback; alterar limiar de modo controlado e verificar efeito.
- **Pré-condições específicas:** Matcher/configuração congelados, escala e precisão definidas, fixtures fixas; P04.
- **Evidência esperada:** Tabela de pontuações, ID/motivo e versão por repetição.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF12/G01` (S01; CF20) | Mesma pergunta e configuração, pelo menos 3 repetições propostas | Executar serviço em condições idênticas; comparar ID/motivo e diagnóstico. | Mesma decisão e motivo, sem aleatoriedade não documentada. |
| `CT-RNF12/G02` (CF08; CF09; CF10; CF11) | s1 abaixo/igual/acima de T; margem abaixo/igual/acima de M; empate inclusive M=0; um candidato; variações do mesmo ID | Parametrizar isoladamente valores representáveis e válidos na escala; executar decisão, comparar com FD06–FD10. | Limites inclusivos se ratificados; empate entre IDs sempre fallback; variações agrupadas; candidato único suficiente permite resposta. |
| `CT-RNF12/G03` (novo; CF18) | Alterar T/M em ambiente controlado e depois restaurar; pontuação inválida em execução separada | Comparar decisão antes/depois com gabarito; executar pontuação inválida. | Efeito coerente da configuração; restauração reproduz decisão original; pontuação inválida → erro técnico, não resposta improvisada. |

### CT-RNF13 — Configuração segura

- **Prioridade:** Must / crítica. **Modalidade:** Inspeção de configuração, integração.
- **Rastreabilidade:** OBJ01, OBJ04, OBJ06; UC08, UC11; Transversal: configuração segura e ambiente local; RN: sem vínculo direto no plano.
- **Critério mínimo de origem:** Inspecionar repositório e configurações; verificar ausência de credenciais; se houver ambiente autorizado em rede, verificar HTTPS e checklist de implantação.
- **Pré-condições específicas:** Repositório e configuração de teste; P09; rede somente se autorizada.
- **Evidência esperada:** Checklist sanitizado, resultado de verificação de configuração e rede; nunca reproduzir segredo.
- **Estado inicial de todos os grupos:** planejado; resultado observado, evidência e defeito a preencher somente na execução (seção 9).

| Grupo / alias anterior | Entrada / condição preparada | Procedimento | Resultado esperado |
| --- | --- | --- | --- |
| `CT-RNF13/G01` (S01 (proposta)) | Ambiente local padrão e repositório versionado | Inspecionar configurações, arquivos versionados e variáveis de exemplo; verificar restrição loopback e ausência de credenciais. | Nenhuma credencial versionada; acesso restrito conforme política local; configuração segura. |
| `CT-RNF13/G02` (S01 (proposta)) | Exposição em rede autorizada, somente se existente | Verificar HTTPS e checklist de implantação aprovado, permissões e configuração efetiva. | HTTPS e controles conforme checklist; sem exposição não autorizada; se rede não se aplica, N/A justificado apenas para esta condição. |
| `CT-RNF13/G03` (novo) | Configuração insegura simulada por marcador de teste, não segredo real | Verificar se checklist/validação detecta o marcador e condição insegura; restaurar configuração. | Divergência detectada e registrada; bloquear liberação até corrigir; sem publicar marcador como credencial real. |

## 6. Rastreabilidade complementar

### 6.1 Regras de negócio (vínculos do PLANO_TESTES.md §12.2)

| Regra | Requisitos e âncoras de teste |
| --- | --- |
| RN01 — Uma resposta só pode ser recuperada se o item estiver aprovado, com revisão vigente e referência válida. Rascunhos não são publicados. | RF02, RF10, RF11, RNF09; CT-RF02, CT-RF10, CT-RF11, CT-RNF09 |
| RN02 — Quando a pontuação não atingir o limite configurado, ou a diferença entre candidatos não satisfizer a política de ambiguidade, deve ocorrer fallback. Pontuação textual não é probabilidade de acerto. | RF02, RF05, RNF12; CT-RF02, CT-RF05, CT-RNF12 |
| RN03 — Solicitações que exigem decisão oficial, análise individual ou informação não verificada são encaminhadas; não se inventam contatos, prazos ou editais. | RF05, RF06, RF09; CT-RF05, CT-RF06, CT-RF09 |
| RN04 — Não solicitar CPF, RG, senha, dados bancários ou sensíveis. Entrada contendo dados identificáveis não pode ser registrada integralmente. O padrão inicial desta minuta é não guardar texto das perguntas. | RF04, RF09, RNF01, RNF10; CT-RF04, CT-RF09, CT-RNF01, CT-RNF10 |
| RN05 — Apenas contas internas com permissões apropriadas podem cadastrar, alterar ou aprovar conteúdo. O responsável pela aprovação deve ser definido institucionalmente. | RF07, RF11, RNF02; CT-RF07, CT-RF11, CT-RNF02 |
| RN06 — Fonte, revisão, status e categoria devem acompanhar a manutenção do item. A regra de expiração e tratamento de fonte indisponível devem ser aprovados. | RF10, RF11, RF12, RNF09; CT-RF10, CT-RF11, CT-RF12, CT-RNF09 |
| RN07 — Feedback é facultativo e não depende de cadastro público; eventual token deve ser temporário e não identificar o visitante. | RF08, RNF01; CT-RF08, CT-RNF01 |
| RN08 — Falha técnica não autoriza resposta improvisada. Mensagens públicas não expõem credenciais, exceções ou detalhes internos. | RF14, RNF02; CT-RF14, CT-RNF02 |
| RN09 — O corpus de ajuste e o corpus final de avaliação devem permanecer distintos; alterações posteriores exigem nova avaliação documentada. | RNF06, RNF12; CT-RNF06, CT-RNF12 |
| RN10 — Testes com pessoas e coleta de dados reais só podem ocorrer após as autorizações e a definição do protocolo aplicável. | RF04, RF08, RF13, RNF10, RNF11; CT-RF04, CT-RF08, CT-RF13, CT-RNF10, CT-RNF11 |

### 6.2 Índice inverso dos cenários CF

| Cenário de origem | Grupos do catálogo |
| --- | --- |
| CF01 | CT-RF09/G01, CT-RNF03/G01 |
| CF02 | CT-RF03/G01 |
| CF03 | CT-RF01/G02, CT-RF03/G03, CT-RNF02/G02 |
| CF04 | CT-RNF01/G01 |
| CF05 | CT-RF05/G02, CT-RF11/G01 |
| CF06 | CT-RF02/G01, CT-RF10/G01 |
| CF07 | CT-RF05/G01 |
| CF08 | CT-RF02/G02, CT-RNF12/G02 |
| CF09 | CT-RF05/G01, CT-RNF12/G02 |
| CF10 | CT-RF02/G02, CT-RNF12/G02 |
| CF11 | CT-RF02/G03, CT-RNF12/G02 |
| CF12 | CT-RF10/G02, CT-RF11/G02, CT-RNF09/G02 |
| CF13 | CT-RF05/G03, CT-RF06/G01 |
| CF14 | CT-RF06/G03, CT-RF10/G01 |
| CF15 | CT-RF06/G02 |
| CF16 | CT-RF04/G01, CT-RF04/G02, CT-RNF01/G02, CT-RNF10/G01, CT-RNF10/G02 |
| CF17 | CT-RF04/G03, CT-RF14/G02 |
| CF18 | CT-RF14/G01, CT-RNF12/G03 |
| CF19 | CT-RF08/G01, CT-RF08/G02, CT-RF08/G03, CT-RNF01/G02 |
| CF20 | CT-RNF12/G01 |
| CF21 | CT-RNF03/G01, CT-RNF03/G02, CT-RNF04/G01, CT-RNF04/G02 |
| CF22 | CT-RF03/G02, CT-RF05/G02 |
| CF23 | CT-RF11/G04, CT-RNF09/G02 |
| CF24 | CT-RNF05/G01, CT-RNF06/G01 |

### 6.3 FAQ: parâmetros por item

Para cada linha abaixo, executar CT-RF11/G01 em base original somente draft; a resposta esperada é fallback, sem emissão de rascunho, assumindo entrada válida em escopo e serviço operacional. Para caso positivo criar fixture separada, com ID artificial e conteúdo controlado, e aplicar CT-RF02/G01, CT-RF10/G01, CT-RNF09/G01; para encaminhamento também CT-RF06/G03 adaptado ao destino específico. Usar o texto canônico de FAQ.csv como entrada de referência e registrar ID original, fixture e hash. Fonte de classe E somente para encaminhamento, X excluída. Não interpretar o caso positivo como validação factual da AGINOV. Se nenhuma base institucional elegível existir, a avaliação factual permanece bloqueada.

| FAQ | Intenção | Fonte primária | Tipo | Estado original | Pergunta canônica |
| --- | --- | --- | --- | --- | --- |
| FAQ-01 | Q01 | FI02 | informacao | draft | O que é a AGINOV? |
| FAQ-02 | Q02 | FI01 | informacao | draft | Qual é a missão da agência? |
| FAQ-03 | Q03 | FI01 | informacao | draft | Quais são os eixos de atuação? |
| FAQ-04 | Q04 | FI02 | informacao | draft | A comunidade externa pode procurar a AGINOV? |
| FAQ-05 | Q05 | FI03 | encaminhamento | draft | Como entrar em contato? |
| FAQ-06 | Q06 | FI05 | informacao | draft | O que é propriedade intelectual? |
| FAQ-07 | Q07 | FI05 | informacao | draft | Que tipos de criação podem receber orientação? |
| FAQ-08 | Q08 | FI06 | informacao | draft | O que é uma patente? |
| FAQ-09 | Q09 | FI06 | informacao | draft | Qual a diferença entre invenção e modelo de utilidade? |
| FAQ-10 | Q10 | FI07 | informacao | draft | O que é registro de software? |
| FAQ-11 | Q11 | FI08 | informacao | draft | O que é uma marca? |
| FAQ-12 | Q12 | FI09 | encaminhamento | draft | Onde encontro o formulário de software? |
| FAQ-13 | Q13 | FI09 | encaminhamento | draft | Onde encontro os formulários de invenção e modelo de utilidade? |
| FAQ-14 | Q14 | FI09 | encaminhamento | draft | Onde encontro o formulário de marca? |
| FAQ-15 | Q15 | FI09 | encaminhamento | draft | Onde encontro formulários de cultivar e desenho industrial? |
| FAQ-16 | Q16 | FI10 | encaminhamento | draft | Como uma empresa pode procurar tecnologias da UNEMAT? |
| FAQ-17 | Q17 | FI11 | encaminhamento | draft | Onde consultar o portfólio tecnológico? |
| FAQ-18 | Q18 | FI10 | encaminhamento | draft | Como solicitar licenciamento de uma tecnologia? |
| FAQ-19 | Q19 | FI13 | informacao | draft | A universidade oferece serviços técnicos especializados? |
| FAQ-20 | Q20 | FI13 | encaminhamento | draft | Inventores independentes podem buscar apoio? |
| FAQ-21 | Q21 | FI14 | encaminhamento | draft | Como buscar parceria de PD&I com a UNEMAT? |
| FAQ-22 | Q22 | FI04 | informacao | draft | A AGINOV apoia incubação, startups ou empresas juniores? |
| FAQ-23 | Q23 | FI16 | informacao | draft | O que é o ecossistema de inovação da UNEMAT? |
| FAQ-24 | Q24 | FI17 | encaminhamento | draft | Onde consultar oportunidades e editais de inovação? |

### 6.4 Objetivos, indicadores e decisões

As relações OBJ01–06 do plano são operacionalizações propostas, não transcrição do plano oficial. A matriz principal está nas seções 5 e 6. Verificar FD01–FD12 nos grupos relacionados aos respectivos desfechos, inclusive diagnósticos separados FD11 e FD12. Para QAV01–04, usar respectivamente os grupos funcionais/segurança, conteúdo/fallback, interface/usabilidade e reprodução/desempenho.

## 7. Critérios quantitativos (PLANO_TESTES.md §8)

As metas são preliminares, sujeitas à aprovação antes da execução. Não se trata de resultados.

| Indicador | Cálculo | Meta | Âncora |
| --- | --- | --- | --- |
| Adequação | 100 × respostas adequadas / respostas emitidas (inclusive indevidas) | ≥80% | CT-RNF06, CT-RF02 |
| Cobertura segura | 100 × respostas adequadas em escopo / perguntas que exigem resposta | ≥70% | CT-RNF06, CT-RF02 |
| Precisão do fallback | 100 × fallbacks esperados acionados / fallbacks acionados | ≥90% | CT-RNF06, CT-RF05 |
| Cobertura do fallback | 100 × fallbacks esperados acionados / perguntas que exigem fallback | ≥90% | CT-RNF06, CT-RF05 |
| Fluxos críticos | 100 × cenários críticos aprovados / total crítico previsto (parametrizações congeladas) | 100% | Must e críticos adicionais |
| Rastreabilidade | 100 × ativos com fonte e revisão válidas / ativos | 100% | CT-RNF09, CT-RF10, CT-RF11 |
| Desempenho | p95 local por posição ceil(0,95n) | ≤1 s | CT-RNF05 |
| Usabilidade | Média SUS válida, somente se aprovado | ≥68 pontos | CT-RNF11 |
| Acessibilidade | Defeitos críticos abertos em fluxos essenciais | 0 | CT-RNF03 |

Denominador zero: N/A, informar contagens e não aprovar por ausência de casos. Comparar valores não arredondados. Em R, conservar erros técnicos e entradas inesperadamente inválidas nos denominadores de cobertura correspondentes; relatar separadamente. Encaminhamento elegível conta como resposta, não fallback. Aplicar rubrica de adequação do plano §7.3 e manter gabarito separado de observações. SUS não é percentual; só usar instrumento e procedimento aprovados. Em inspeção sem participantes, não calcular SUS.

## 8. Ordem recomendada e critérios de saída

1. Revisar documentos, hashes e parâmetros, preparar fixtures e banco descartável.
2. Verificar instalação/configuração (RNF08, RNF13), integridade/elegibilidade (RF11, RNF09) e testes unitários de decisão.
3. Executar fluxos funcionais, integração/API, privacidade, segurança e acessibilidade. Corrigir defeitos e repetir regressão.
4. Com versão congelada, executar R e desempenho; usabilidade humana apenas com autorizações aplicáveis.
5. Consolidar evidências e resultados, sem substituir teste por revisão de documentação.

Suspender a execução afetada por vazamento, conteúdo não autorizado, ambiente incorreto, risco aos participantes ou contaminação de R. Aplicar os critérios do plano §11: 100% dos cenários críticos previstos aprovados, todos Must demonstrados, nenhum defeito crítico ou grave aberto que comprometa segurança ou uso essencial. Caso contrário registrar resultado desfavorável ou inconclusivo; a liberação institucional exige aprovação independente. O relatório parcial pode documentar somente artefatos e impedimentos caso o software não esteja disponível.

## 9. Modelo de registro de execução

Copiar um registro para cada execução de cenário/parametrização, sem editar retrospectivamente a evidência original. Identificadores abaixo são marcadores, não resultados.

| Campo | A preencher pelo executor |
| --- | --- |
| Execução | EX-____ |
| Âncora / grupo / parametrização | CT-____/G__-P__ |
| Aliases S/CF | ____ |
| Criticidade aprovada / modalidade | ____ |
| Data/hora e executor autorizado | ____ |
| Commit/branch e estado local | ____ |
| Hash FAQ/fixture/corpus e gabarito | ____ |
| Ambiente (SO, CPU/RAM, Python, Django, PostgreSQL, navegador) | ____ |
| Configuração (T, M, L, timeout, relógio, política, canal) | ____ |
| Pré-condições confirmadas | ____ |
| Entrada sintética e passos executados | ____ |
| Resultado esperado | ____ |
| Resultado observado | Não preenchido |
| Estado | Planejado |
| Evidência sanitizada / caminho autorizado | ____ |
| Defeito / severidade / ação | ____ |
| Impedimento ou justificativa N/A | ____ |
| Reexecução vinculada | ____ |

Estados: planejado; aprovado; reprovado; bloqueado; não executado; N/A justificado. Apenas aprovado com evidência observável conta como aprovação. Uma âncora só pode ser aprovada se todos os cenários aplicáveis passarem; N/A precisa de justificativa aceita. Caso bloqueado não é aprovado.

### 9.1 Registro de defeito

| Campo | A preencher |
| --- | --- |
| ID | DEF-____ |
| Execução, CT e versão | ____ |
| Descrição e reprodução com dados sintéticos | ____ |
| Esperado / observado | ____ |
| Evidência sanitizada | ____ |
| Severidade S1 crítica / S2 grave / S3 moderada / S4 baixa | ____ |
| Prioridade, responsável, situação | ____ |
| Correção, commit e reteste | ____ |

Seguir PLANO_TESTES.md §13.2: aberto → triado → corrigido → retestado → fechado/reaberto. Não publicar dados reais, segredos, tokens, dumps de banco, evidência identificável ou corpus R reservado no Git público.

### 9.2 Consolidação inicial (planejamento, não execução)

| Tipo | Âncoras planejadas | Âncoras aprovadas com evidência nesta entrega |
| --- | ---: | ---: |
| RF | 14 | 0 |
| RNF | 13 | 0 |
| Total | 27 | 0 |

Nenhum dos 74 grupos foi executado nesta elaboração. A disponibilidade de execução deve ser verificada com a equipe; não se presume que os testes estejam bloqueados apenas por ausência de evidência nesta conversa.

## 10. Limitações, revisão e referências

O catálogo cobre todos os identificadores do plano e propõe operacionalização para as quatro lacunas RNF07, RNF08, RNF11 e RNF13. A configuração do matcher, contratos de API, permissões, limites, canal, retenção, instrumento de usabilidade e massa reservada ainda exigem definição/ratificação. A base original permanece em draft. Verificação de consistência de IDs não constitui teste funcional, validação de conteúdo, parecer jurídico ou certificação de LGPD. A publicação no Git e a aprovação pela orientadora permanecem externas a esta elaboração.

Referências de fundamentação e bibliografia completa: PLANO_TESTES.md §17 e FUNDAMENTACAO_TEORICA.md. Aplicam-se Sommerville (2016) para verificação e validação, Hevner et al. (2004) e Peffers et al. (2008) para avaliação do artefato, Adamopoulou e Moussiades (2020) e Caldarini et al. (2022) para o contexto conversacional, e Brasil (2018) para privacidade, conforme as referências do plano. Complementar bibliografia específica de acessibilidade/usabilidade antes da avaliação.

**Histórico:** v0.1 (02/12/2026) — elaboração do catálogo, preservação das âncoras e aliases, inclusão de grupos parametrizados e modelo de evidência. Próximos passos: ratificar com a equipe, preparar massa e fixtures, definir versão de software e executar somente quando os critérios de entrada estiverem atendidos.
