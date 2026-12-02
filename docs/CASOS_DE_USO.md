# Casos de uso — Chatbot AGINOV/UNEMAT

| Campo | Informação |
| --- | --- |
| Versão | 0.1 — minuta para validação |
| Data | 02/12/2026 |
| Subprojeto | Chatbot AGINOV — Análise de requisitos, projeto e testes |
| Etapa | Sprint 3 — Modelagem e prototipação |
| Estado | Modelo proposto, não implementado nem validado institucionalmente |

## 1. Finalidade e base documental

Descrever o comportamento observável do MVP web e especificar jornadas, condições, exceções e relações com requisitos, regras de negócio e dados candidatos. Na perspectiva de Sommerville (2016, caps. 4 e 5), os casos de uso apoiam a compreensão das interações e a especificação de requisitos. Na DSRM (Peffers et al., 2007/2008), esta atividade integra o projeto do artefato e prepara sua avaliação posterior, sem constituir demonstração ou avaliação concluída.

Versões efetivamente inspecionadas: `docs/REQUISITOS.md` v0.1 (01/12/2026) e `data/FAQ.csv` v0.1 (02/12/2026), nas cópias disponibilizadas nesta conversa. Os caminhos são os previstos para o repositório; a publicação e o hash do commit não foram verificados nesta atividade. Para reproducibilidade, os SHA-256 dos arquivos lidos são:

- `REQUISITOS.md`: `53530848c7b55e6301d7cbe7993783d698870364fc3d5d1f89649e186272bace`
- `FAQ.csv`: `5188a11c50a71058b919d4c37b81746a993d3852c49d25084a6a742987d4552d`

Os 14 requisitos funcionais, 13 não funcionais, 10 regras de negócio e respectivos identificadores são preservados. A FAQ contém 24 itens em `draft`, nenhum aprovado. Os casos de uso e seus IDs são propostos neste documento; não substituem a especificação nem autorizam a publicação de conteúdo.

## 2. Escopo e limite do sistema

MVP local em Python/Django, PostgreSQL, Django Templates e JavaScript, com manutenção pelo Django Admin. Atendimento informacional sem cadastro público, sem geração livre, com respostas previamente revisadas, categorias opcionais, fallback, referência de origem e registros mínimos. Feedback e métricas agregadas são Should; validações cadastrais complementares também são Should, mas a integridade essencial e o controle de publicação são Must.

Fora do MVP: WhatsApp, RAG/LLM, painel editorial próprio, decisões administrativas, autenticação de visitantes e implantação oficial. Acesso público ou piloto depende de autorização, definição do canal oficial, política de privacidade e aprovação de conteúdo.

## 3. Atores e partes interessadas

| Identificador | Papel | Relação com o artefato |
| --- | --- | --- |
| AT01 | Visitante (inclui pessoas que utilizam tecnologia assistiva) | Interage sem cadastro; consulta categorias, envia perguntas, lê respostas e fontes e pode fornecer feedback opcional. |
| AT02 | Mantenedor autorizado | Conta interna com permissões de manutenção; aprovação depende de permissão específica e responsabilidade institucional definida. |
| AT03 | Pesquisador da IC | Executa avaliação autorizada e, se previsto, extrai indicadores agregados; não presume acesso irrestrito ao banco. |
| PI01 | Orientadora | Parte interessada; revisa método, escopo e entregas; não se presume conta. |
| PI02 | Representante da AGINOV (a designar) | Parte interessada; valida conteúdo, canais e vigência; não se presume conta. Se designado e autorizado, poderá exercer AT02 com permissão apropriada. |

O PostgreSQL, o matcher e o Django Admin são componentes internos, não atores externos. Os perfis concretos de visitantes e a responsabilidade nominal pela aprovação ainda dependem de validação.

## 4. Diagramas de casos de uso

Mermaid não oferece aqui uma notação UML nativa de casos de uso; os diagramas `flowchart` a seguir representam os elementos e relações UML de forma aproximada: atores fora da fronteira, casos de uso em formas arredondadas, associação em linha contínua e dependências rotuladas em linhas tracejadas. `include` aponta do caso que inclui para o comportamento obrigatório; `extend` aponta do comportamento condicional para o caso base. O comportamento de UC04 é obrigatório **após a validação da entrada**; UC05, UC06 (quando a resposta aprovada é de encaminhamento), UC07 e UC11 são condicionais. As linhas de associação não representam a ordem temporal.

### 4.1 Atendimento informacional

```mermaid
flowchart LR
    V["«actor» Visitante"]
    subgraph SYS["Chatbot AGINOV — atendimento web"]
        UC01(["UC01 Iniciar atendimento"])
        UC02(["UC02 Consultar e selecionar categoria"])
        UC03(["UC03 Enviar pergunta e receber resultado"])
        UC04(["UC04 Avaliar elegibilidade e correspondência"])
        UC05(["UC05 Tratar demanda sem resposta segura"])
        UC06(["UC06 Orientar para canal oficial"])
        UC07(["UC07 Avaliar utilidade"])
        UC11(["UC11 Comunicar indisponibilidade"])
    end
    V --- UC01
    V --- UC02
    V --- UC03
    V --- UC07
    UC03 -.->|include após validação| UC04
    UC05 -.->|extend sem resposta segura| UC03
    UC05 -.->|include| UC06
    UC06 -.->|extend resposta de encaminhamento| UC03
    UC07 -.->|extend feedback habilitado| UC03
    UC11 -.->|extend falha técnica| UC03
```

A extensão UC06 → UC03 representa somente o resultado aprovado de tipo encaminhamento, distinto da inclusão UC05 → UC06 no fallback. Não há envio automático da conversa a canal externo.

### 4.2 Manutenção e avaliação

```mermaid
flowchart LR
    M["«actor» Mantenedor autorizado"]
    P["«actor» Pesquisador autorizado"]
    subgraph SYS["Chatbot AGINOV — manutenção e avaliação"]
        UC08(["UC08 Manter base de conhecimento"])
        UC09(["UC09 Revisar e controlar publicação"])
        UC10(["UC10 Extrair indicadores agregados"])
    end
    M --- UC08
    M --- UC09
    P --- UC10
```

UC08 e UC09 são objetivos distintos: cadastrar não implica aprovar, e a associação com UC09 pressupõe a permissão específica. Orientadora e representante institucional participam da governança, não são desenhados como usuários autenticados sem definição prévia.

### 4.3 Sequência de referência para uma pergunta

O diagrama de sequência é UML em sintaxe Mermaid e complementa os casos de uso, sem definir classes, assinaturas ou serviços já existentes.

```mermaid
sequenceDiagram
    actor V as Visitante
    participant I as Interface web
    participant S as Serviço de mensagens
    participant K as Base de conhecimento
    participant E as Registro mínimo
    V->>I: Enviar pergunta e categoria opcional
    I->>S: POST /api/v1/messages
    S->>S: Validar entrada e aplicar política de privacidade
    alt Entrada inválida ou requer reformulação
        S-->>I: Orientação para corrigir a entrada
    else Entrada válida
        S->>S: Avaliar escopo
        opt Solicitação em escopo
            S->>K: Consultar somente itens elegíveis
            K-->>S: Candidatos ou falha técnica
        end
        alt Falha técnica
            S-->>I: Erro controlado
        else Correspondência segura e inequívoca
            S-->>I: Resposta cadastrada, fonte e revisão
        else Sem resposta segura
            opt Registro autorizado
                S->>E: Motivo, categoria e faixa de pontuação quando aplicável
                E-->>S: Resultado da gravação
            end
            S-->>I: Fallback e referência validada quando disponível
        end
    end
    I-->>V: Exibir resultado acessível
```

Nenhum registro de entrada bruta é previsto. O canal de encaminhamento não validado bloqueia a liberação institucional; a resposta de erro e o fallback em ambiente local não podem apresentar endereços fictícios como oficiais.

## 5. Especificação detalhada

Os IDs UC são estáveis a partir desta minuta. Prioridades seguem MoSCoW do documento de requisitos. Os critérios abaixo complementam, mas não substituem, os critérios de RF/RNF. Fluxos alternativos e exceções são cenários candidatos para o plano de testes.

### 5.1 UC01 — Iniciar atendimento

| Campo | Especificação |
| --- | --- |
| Ator | Visitante |
| Prioridade | Must |
| Gatilho | Abertura da interface web. |
| Pré-condição | Aplicação acessível no ambiente autorizado. |
| Pós-condição | Saudação, finalidade, limites e aviso de privacidade apresentados; nenhum cadastro público exigido. |
| Requisitos funcionais | RF09 |
| Requisitos não funcionais | RNF01, RNF03, RNF04 |
| Regras de negócio | RN03, RN04 |
| Dados de referência | — |
| Critério de aceitação do caso | A abertura apresenta os quatro elementos de RF09, sem solicitar identificação; os controles essenciais são acessíveis. |

**Fluxo principal**

1. O visitante acessa `GET /`.
2. O sistema identifica-se como assistente virtual de orientação inicial, informa que não substitui os canais oficiais e orienta a não enviar dados pessoais.
3. O sistema disponibiliza a interface de pergunta e a opção de consultar categorias (UC02).

**Fluxos alternativos**

- A1 — Uso por teclado ou tecnologia assistiva: os controles e avisos são perceptíveis e operáveis; nenhuma etapa depende exclusivamente de mouse ou cor.

**Exceções**

- E1 — Interface indisponível: quando possível, apresentar estado de indisponibilidade sem detalhes internos. Não simular atendimento.

### 5.2 UC02 — Consultar e selecionar categoria

| Campo | Especificação |
| --- | --- |
| Ator | Visitante |
| Prioridade | Must |
| Gatilho | Visitante deseja filtrar ou conhecer os temas. |
| Pré-condição | Interface aberta; categorias configuradas. |
| Pós-condição | Categorias ativas exibidas; seleção opcional aplicada à consulta subsequente. |
| Requisitos funcionais | RF03 |
| Requisitos não funcionais | RNF02, RNF03, RNF04, RNF09 |
| Regras de negócio | RN06 |
| Dados de referência | FAQ-01–FAQ-24 (categorias de referência, sem publicação automática) |
| Critério de aceitação do caso | Categorias ativas são distinguíveis das inativas; a pergunta não exige seleção. |

**Fluxo principal**

1. O visitante solicita ou visualiza as categorias disponíveis.
2. O sistema consulta `GET /api/v1/categories` e apresenta somente categorias ativas.
3. O visitante seleciona um assunto ou permanece sem filtro.
4. A interface mantém disponível o envio de pergunta (UC03).

**Fluxos alternativos**

- A1 — Nenhuma categoria selecionada: a pergunta continua permitida.
- A2 — Categoria sem itens elegíveis: não revelar rascunhos; a consulta válida segue a política de decisão de UC04.
- A3 — Categoria desativada: não exibir como opção; se recebida em requisição inválida, rejeitar ou solicitar nova seleção conforme contrato a definir.

**Exceções**

- E1 — Falha da consulta de categorias: comunicar indisponibilidade de forma controlada; permitir pergunta sem categoria somente se o serviço de mensagens estiver operacional.

### 5.3 UC03 — Enviar pergunta e receber resultado

| Campo | Especificação |
| --- | --- |
| Ator | Visitante |
| Prioridade | Must |
| Gatilho | Envio de texto livre, com ou sem categoria. |
| Pré-condição | Interface aberta; serviço de mensagens disponível para a consulta. |
| Pós-condição | Resultado apresentado como resposta cadastrada com fonte e revisão, fallback controlado ou erro; entrada bruta não persistida. |
| Requisitos funcionais | RF01, RF02, RF10, RF11 |
| Requisitos não funcionais | RNF01, RNF02, RNF03, RNF04, RNF05, RNF06, RNF09, RNF12 |
| Regras de negócio | RN01, RN02, RN03, RN04, RN06, RN08, RN09 |
| Dados de referência | FAQ-01–FAQ-24 (somente fixtures elegíveis em teste positivo) |
| Critério de aceitação do caso | Entrada inválida não aciona busca; entrada válida produz apenas resposta revisada, fallback ou erro controlado; a fonte e a revisão acompanham resposta elegível. |

**Fluxo principal**

1. O visitante envia uma pergunta por `POST /api/v1/messages`.
2. O sistema valida formato, tamanho e categoria opcional, antes de buscar a resposta.
3. Para entrada válida, o sistema executa UC04, que aplica a política de escopo, elegibilidade e correspondência.
4. Se a decisão indicar um item elegível com correspondência suficiente e inequívoca, o sistema apresenta a resposta cadastrada e sua fonte consultável, com data de revisão.
5. Se a resposta aprovada for de encaminhamento, aplica UC06; o visitante pode continuar ou, se habilitado, avaliar o resultado (UC07).

**Fluxos alternativos**

- A1 — Entrada vazia, acima do limite ou formato inválido: rejeitar antes da busca, indicar como corrigir, sem persistir o texto.
- A2 — Entrada com dados pessoais detectados: aplicar minimização e descarte; a proposta conservadora é não buscar usando essa entrada e solicitar reformulação sem dados pessoais. Não garantir detecção completa.
- A3 — Decisão de incerteza, fora de escopo, ausência de item elegível ou necessidade de decisão oficial: executar UC05; não improvisar resposta.

**Exceções**

- E1 — Falha de serviço, persistência ou consulta que impeça resultado confiável: executar UC11; não classificar erro técnico como acerto ou fallback semântico.

### 5.4 UC04 — Avaliar elegibilidade e correspondência

| Campo | Especificação |
| --- | --- |
| Ator | Visitante (beneficiário; comportamento interno de UC03) |
| Prioridade | Must |
| Gatilho | UC03 recebe entrada válida. |
| Pré-condição | Entrada validada; política de confiança configurada para o ambiente de teste. |
| Pós-condição | Decisão de retornar item elegível ou motivo técnico de fallback; em falha, sinalização para UC11. |
| Requisitos funcionais | RF02, RF05, RF10, RF11 |
| Requisitos não funcionais | RNF06, RNF07, RNF09, RNF12 |
| Regras de negócio | RN01, RN02, RN03, RN06, RN09 |
| Dados de referência | FAQ-01–FAQ-24; todos em draft na base v0.1 |
| Critério de aceitação do caso | Um item em rascunho ou expirado nunca é selecionado; entradas e configurações idênticas geram decisão repetível; baixa confiança/ambiguidade conduzem a fallback. |

**Fluxo principal**

1. O sistema avalia se a solicitação está no escopo de orientação informacional.
2. Para solicitação em escopo, restringe a seleção a itens aprovados, vigentes, com categoria e campos essenciais válidos e referência institucional válida.
3. Compara a pergunta com perguntas canônicas, variações e palavras-chave da base elegível conforme a técnica local a definir.
4. Aplica limiar de confiança e margem de ambiguidade configurados; a pontuação não é probabilidade de acerto.
5. Retorna a identificação do item escolhido ou a decisão de fallback, preservando a versão da base e a configuração necessárias à avaliação.

**Fluxos alternativos**

- A1 — Solicitação fora de escopo ou que exige decisão oficial: retornar motivo de fallback sem seleção afirmativa.
- A2 — Item em `draft`, `expired`, `archived`, sem revisão vigente ou referência válida: excluir da seleção, ainda que tenha correspondência exata.
- A3 — Sem candidato, baixa pontuação ou ambiguidade: retornar motivo de fallback.

**Exceções**

- E1 — Banco ou componente de decisão falha: retornar falha técnica, não fabricar candidato; UC03 aciona UC11.

### 5.5 UC05 — Tratar demanda sem resposta segura

| Campo | Especificação |
| --- | --- |
| Ator | Visitante; pesquisador como beneficiário dos eventos mínimos |
| Prioridade | Must |
| Gatilho | UC03 recebe decisão de fallback de UC04. |
| Pré-condição | Consulta válida sem resposta segura; política de encaminhamento definida. |
| Pós-condição | Limitação comunicada, encaminhamento seguro quando configurado e evento mínimo registrado conforme autorização e política de retenção. |
| Requisitos funcionais | RF04, RF05, RF06 |
| Requisitos não funcionais | RNF01, RNF03, RNF06, RNF09, RNF10, RNF12 |
| Regras de negócio | RN02, RN03, RN04, RN08, RN10 |
| Dados de referência | FAQ-01–FAQ-24 (cenário negativo de rascunho); corpus externo de fallback a elaborar |
| Critério de aceitação do caso | As condições de incerteza não produzem afirmação institucional; o evento permitido contém apenas metadados mínimos, e o canal é validado antes da liberação. |

**Fluxo principal**

1. O sistema informa que não possui informação suficiente para responder com segurança.
2. O sistema executa UC06 para orientar o visitante a canal oficial validado.
3. O sistema registra evento mínimo de fallback: motivo, categoria quando disponível e faixa de pontuação quando aplicável, sem texto bruto, IP ou identificador pessoal.
4. O visitante pode reformular a pergunta ou encerrar.

**Fluxos alternativos**

- A1 — Pergunta fora de escopo, baixa confiança, ambiguidade ou base sem itens elegíveis: usar motivo técnico correspondente, sem expor detalhes desnecessários ao visitante.
- A2 — Não há canal oficial validado: não inventar link ou contato; comunicar limitação. A liberação institucional fica bloqueada (P02).
- A3 — Evento não permitido pela configuração do ambiente: não realizar coleta não autorizada; registrar a limitação metodológica na avaliação.

**Exceções**

- E1 — Falha no registro do evento: manter a orientação segura quando possível; sinalizar a falha para avaliação técnica sem texto da pergunta. A política de continuidade do atendimento nessa condição requer aprovação.

### 5.6 UC06 — Orientar para canal oficial

| Campo | Especificação |
| --- | --- |
| Ator | Visitante |
| Prioridade | Must |
| Gatilho | UC05 exige encaminhamento ou UC03 recupera resposta de tipo encaminhamento. |
| Pré-condição | Contexto de encaminhamento; referência oficial válida quando disponível. |
| Pós-condição | Orientação com referência validada, sem concluir decisões ou transferir dados do visitante. |
| Requisitos funcionais | RF06, RF10 |
| Requisitos não funcionais | RNF01, RNF03, RNF06, RNF09 |
| Regras de negócio | RN01, RN03, RN06 |
| Dados de referência | FAQ-05, FAQ-12–FAQ-18, FAQ-20, FAQ-21, FAQ-24 (answer_type=encaminhamento) |
| Critério de aceitação do caso | Nenhum canal fictício ou não validado é exibido como oficial; a orientação não implica decisão administrativa. |

**Fluxo principal**

1. O sistema identifica a referência institucional autorizada para o contexto: canal de atendimento do fallback ou fonte/canal associado à resposta aprovada.
2. Exibe o título e o endereço consultável; quando for resposta da base, mantém a data de revisão.
3. O visitante decide se deseja acessar a referência; o chatbot não envia a conversa ou dados ao destino.

**Fluxos alternativos**

- A1 — Edital, formulário, licenciamento ou análise individual: orientar consulta ao documento e à agência; não afirmar prazos, versões, disponibilidade ou deferimento não verificados.
- A2 — Sem referência validada: omitir o endereço não verificado, informar limitação e impedir liberação institucional conforme P02.

**Exceções**

- E1 — Referência vencida ou inválida: não utilizá-la como se vigente; encaminhar somente a alternativa validada, se existente, e sinalizar necessidade de revisão.

### 5.7 UC07 — Avaliar utilidade da resposta

| Campo | Especificação |
| --- | --- |
| Ator | Visitante |
| Prioridade | Should |
| Gatilho | Exibição de resultado com feedback habilitado. |
| Pré-condição | Resultado disponível; funcionalidade e coleta autorizadas. |
| Pós-condição | Escolha válida registrada de forma mínima, ou nenhuma coleta se o visitante optar por não avaliar. |
| Requisitos funcionais | RF08 |
| Requisitos não funcionais | RNF01, RNF02, RNF03, RNF04, RNF10 |
| Regras de negócio | RN04, RN07, RN10 |
| Dados de referência | FAQ-01–FAQ-24 quando o resultado for elegível; fallback conforme política aprovada |
| Critério de aceitação do caso | Escolha é opcional e não identifica o visitante; escolha inválida não é registrada. |

**Fluxo principal**

1. O sistema apresenta as opções útil/não útil de forma facultativa.
2. O visitante seleciona uma opção.
3. O sistema valida a escolha em `POST /api/v1/feedback` e associa ao resultado ou item quando aplicável, sem cadastro ou identificação pública.
4. O sistema confirma o registro e permite continuar.

**Fluxos alternativos**

- A1 — Visitante ignora a avaliação: nenhuma escolha é persistida; o atendimento continua.
- A2 — Feedback não habilitado ou não autorizado: não oferecer coleta.
- A3 — Se for necessário token, utilizar mecanismo temporário não identificador conforme P07; tratamento de repetição a definir.

**Exceções**

- E1 — Escolha inválida, token inválido quando utilizado ou erro de gravação: informar falha de registro, sem afetar o resultado já exibido.

### 5.8 UC08 — Manter a base de conhecimento

| Campo | Especificação |
| --- | --- |
| Ator | Mantenedor autorizado |
| Prioridade | Must (validação cadastral complementar Should) |
| Gatilho | Necessidade de cadastrar ou atualizar categoria, fonte, item, variação ou palavra-chave. |
| Pré-condição | Conta interna autenticada e com permissão apropriada no Django Admin. |
| Pós-condição | Alteração persistida com integridade e estado adequado; item não aprovado não é disponibilizado. |
| Requisitos funcionais | RF07, RF12 |
| Requisitos não funcionais | RNF02, RNF07, RNF09, RNF13 |
| Regras de negócio | RN05, RN06 |
| Dados de referência | FAQ-01–FAQ-24 (importação/manutenção candidata) |
| Critério de aceitação do caso | Conta autorizada mantém dados sem editar código; conta não autorizada não altera a base; inconsistência não torna item elegível. |

**Fluxo principal**

1. O mantenedor acessa `/admin/` e autentica-se com conta interna.
2. Seleciona a entidade a manter e cadastra ou modifica os campos permitidos, preservando identificadores e referências.
3. O sistema verifica campos essenciais e integridade dos relacionamentos; validações complementares de qualidade sinalizam duplicidades quando habilitadas.
4. Salva o conteúdo como rascunho ou estado permitido conforme a operação; a publicação depende de UC09.

**Fluxos alternativos**

- A1 — Importação futura do `FAQ.csv`: mapear campos e preservar IDs, status e fontes; a importação não faz parte de uma interface pública nem foi implementada nesta etapa.
- A2 — Alteração material em item aprovado: proposta conservadora de retornar a rascunho até nova revisão; confirmar com equipe e responsável (P03).
- A3 — Categoria ou fonte indisponível: sinalizar impacto na elegibilidade e submeter item à revisão.

**Exceções**

- E1 — Conta sem permissão: negar a operação, inclusive via acesso direto.
- E2 — Campos obrigatórios inválidos, referência inválida ou conflito de identificador: impedir persistência inválida; duplicidades sem conflito seguem regra cadastral aprovada.

### 5.9 UC09 — Revisar e controlar publicação do conteúdo

| Campo | Especificação |
| --- | --- |
| Ator | Mantenedor com permissão de aprovação; representante da AGINOV como parte interessada |
| Prioridade | Must |
| Gatilho | Item em revisão, mudança de validade ou necessidade de retirar conteúdo. |
| Pré-condição | Conta com permissão adequada; processo institucional de revisão e responsabilidade definidos para aprovação real. |
| Pós-condição | Estado do item atualizado com fonte, revisão e responsabilidade válidas; itens não elegíveis excluídos da consulta. |
| Requisitos funcionais | RF07, RF10, RF11, RF12 |
| Requisitos não funcionais | RNF02, RNF06, RNF09 |
| Regras de negócio | RN01, RN05, RN06 |
| Dados de referência | FAQ-01–FAQ-24 (todos aguardando revisão) |
| Critério de aceitação do caso | Aprovação sem revisão/fonte válida é bloqueada; conteúdo aprovado e vigente pode ser recuperado; rascunho, expirado e arquivado não. |

**Fluxo principal**

1. O responsável revisa a resposta, a pergunta, as fontes, a vigência e as restrições anotadas no inventário.
2. O mantenedor com permissão registra a decisão e os dados de revisão (`reviewed_at`, `reviewed_by`, `valid_until`, quando aplicável).
3. O sistema impede aprovação quando faltam campos essenciais ou referência válida.
4. Quando aprovado e vigente, o item torna-se elegível às consultas futuras sem alteração de código, sujeito à política de correspondência.

**Fluxos alternativos**

- A1 — Parecer desfavorável ou revisão incompleta: manter `draft`; não publicar.
- A2 — Validade encerrada ou retirada de uso: excluir o item da recuperação mesmo que haja correspondência; estados `expired` e `archived` seguem a política P03.
- A3 — Aprovação de conteúdo real ainda não autorizada: utilizar somente fixtures sintéticas em testes, preservando os rascunhos originais.

**Exceções**

- E1 — Conta sem permissão tenta aprovar ou alterar status diretamente: negar a operação.
- E2 — Erro ao salvar decisão: não promover item inconsistente; manter estado íntegro anterior.

### 5.10 UC10 — Extrair indicadores agregados

| Campo | Especificação |
| --- | --- |
| Ator | Pesquisador da IC com acesso autorizado |
| Prioridade | Should |
| Gatilho | Preparação da avaliação ou relatório de resultados. |
| Pré-condição | Eventos sintéticos ou coleta autorizada, versão da base e ambiente identificados. |
| Pós-condição | Contagens agregadas documentadas sem identificação pessoal; ausência de dados informada explicitamente. |
| Requisitos funcionais | RF13 |
| Requisitos não funcionais | RNF01, RNF05, RNF06, RNF09, RNF10, RNF11, RNF12 |
| Regras de negócio | RN04, RN09, RN10 |
| Dados de referência | FAQ-01–FAQ-24 (referência para corpus; não contém eventos de uso) |
| Critério de aceitação do caso | Contagens de fixture conhecida coincidem com o esperado; nenhum identificador pessoal é exportado; resultados não medidos são discriminados. |

**Fluxo principal**

1. O pesquisador utiliza mecanismo autorizado (comando ou relatório simples; não se presume painel próprio).
2. O sistema ou rotina agrega resultados, motivos de fallback e utilidade quando disponível, conforme RF13.
3. O pesquisador confere as contagens com o conjunto de referência, registra versão, ambiente e período, e utiliza os dados na avaliação científica.
4. Indicadores de adequação, cobertura e desempenho são calculados por protocolo de avaliação próprio; a exportação de eventos não substitui gabarito ou medição.

**Fluxos alternativos**

- A1 — Sem eventos: apresentar contagens zero quando a consulta foi executada com sucesso; razões de denominador zero ficam não aplicáveis.
- A2 — Coleta real não autorizada: operar apenas com eventos sintéticos de teste, sem inferir comportamento do público.
- A3 — Eventos vencidos: excluir conforme política de retenção aprovada, sem reconstruir texto pessoal.

**Exceções**

- E1 — Acesso não autorizado: negar exportação.
- E2 — Falha na extração ou conjunto incompleto: comunicar limitação; não tratar ausência de evidência como aprovação.

### 5.11 UC11 — Comunicar indisponibilidade técnica

| Campo | Especificação |
| --- | --- |
| Ator | Visitante (beneficiário); mantenedor como responsável técnico |
| Prioridade | Must |
| Gatilho | Falha técnica em UC03 ou indisponibilidade detectada. |
| Pré-condição | Falha detectada ou simulada no ambiente de teste. |
| Pós-condição | Estado de erro explícito, sem detalhes internos nem resposta institucional inventada. |
| Requisitos funcionais | RF14, RF06 |
| Requisitos não funcionais | RNF01, RNF02, RNF03, RNF04, RNF07, RNF13 |
| Regras de negócio | RN03, RN04, RN08 |
| Dados de referência | — (falhas técnicas não são itens da FAQ) |
| Critério de aceitação do caso | Falha simulada gera estado de erro distinguível de fallback semântico, sem rastreamento interno público. |

**Fluxo principal**

1. O sistema detecta falha de consulta, endpoint ou dependência necessária à resposta.
2. Quando a interface consegue receber a informação, apresenta mensagem clara de indisponibilidade e orientação segura, se houver canal validado.
3. O sistema não expõe exceções, segredos, texto bruto ou detalhes de configuração.
4. A interface permite nova tentativa quando aplicável; `GET /api/v1/health` é interface técnica prevista, não garantia de disponibilidade institucional.

**Fluxos alternativos**

- A1 — Serviço de saúde indica falha: manter estado de indisponibilidade e não simular resposta.
- A2 — Canal não confirmado: informar limitação sem contato fictício.

**Exceções**

- E1 — Falha total de rede ou servidor impede resposta: a interface cliente deve indicar falha de comunicação quando possível; não prometer mensagem do backend indisponível.

## 6. Rastreabilidade bidirecional e cobertura documental

A matriz usa os identificadores de teste já reservados em `REQUISITOS.md`. Um requisito pode demandar vários cenários de teste; a associação abaixo indica onde especificar e verificar cada comportamento, não que o caso foi executado. RNF08 é transversal e deve ser verificado em uma instalação limpa; não é um objetivo autônomo do visitante. Outros atributos transversais também exigem inspeções técnicas ou protocolos próprios.

| Requisito | Casos de uso relacionados | Teste reservado | Evidência esperada |
| --- | --- | --- | --- |
| RF01 | UC03 | CT-RF01 | Entrada válida e entradas de fronteira/inválidas |
| RF02 | UC03, UC04 | CT-RF02 | Resposta cadastrada, correspondência inequívoca e bloqueio de improvisação |
| RF03 | UC02 | CT-RF03 | Categorias ativas/inativas e ausência de filtro |
| RF04 | UC05 | CT-RF04 | Evento mínimo de fallback sem texto bruto ou identificadores pessoais |
| RF05 | UC04, UC05 | CT-RF05 | Fallback por baixa confiança, ambiguidade e fora de escopo |
| RF06 | UC05, UC06, UC11 | CT-RF06 | Referência oficial validada e ausência de endereço inventado |
| RF07 | UC08, UC09 | CT-RF07 | CRUD autorizado e atualização refletida sem edição de código |
| RF08 | UC07 | CT-RF08 | Feedback facultativo, válido e não identificador |
| RF09 | UC01 | CT-RF09 | Saudação, finalidade, limites e aviso de privacidade |
| RF10 | UC03, UC04, UC06, UC09 | CT-RF10 | Fonte consultável e data de revisão |
| RF11 | UC03, UC04, UC09 | CT-RF11 | Estados elegíveis e bloqueio de aprovação incompleta |
| RF12 | UC08, UC09 | CT-RF12 | Validação cadastral e sinalização de duplicidades |
| RF13 | UC10 | CT-RF13 | Totais agregados confrontados com fixtures |
| RF14 | UC11 | CT-RF14 | Erro técnico controlado distinto de fallback semântico |
| RNF01 | UC01, UC03, UC05, UC06, UC07, UC10, UC11 | CT-RNF01 | Inspeção de banco e logs após entradas sintéticas |
| RNF02 | UC02, UC03, UC07, UC08, UC09, UC11 | CT-RNF02 | Validação, CSRF quando aplicável, escape e permissões |
| RNF03 | UC01, UC02, UC03, UC05, UC06, UC07, UC11 | CT-RNF03 | Inspeção por teclado, foco, contraste e leitor de tela |
| RNF04 | UC01, UC02, UC03, UC07, UC11 | CT-RNF04 | Inspeção de telas e estados de carregamento/erro |
| RNF05 | UC03, UC10 | CT-RNF05 | p95 local em ambiente documentado |
| RNF06 | UC03, UC04, UC05, UC06, UC09, UC10 | CT-RNF06 | Corpus reservado e gabarito, métricas aprovadas |
| RNF07 | UC04, UC08, UC11 | CT-RNF07 | Inspeção de módulos, migrations e testes isolados |
| RNF08 | Transversal — UC01–UC11 | CT-RNF08 | Reprodução da instalação, carga e testes com README e PostgreSQL de teste |
| RNF09 | UC02, UC03, UC04, UC05, UC06, UC08, UC09, UC10 | CT-RNF09 | Constraints, versão, fonte e revisão |
| RNF10 | UC05, UC07, UC10 | CT-RNF10 | Controle de acesso e exclusão de eventos vencidos |
| RNF11 | UC10 | CT-RNF11 | Protocolo de usabilidade aprovado ou inspeção documentada |
| RNF12 | UC03, UC04, UC05, UC10 | CT-RNF12 | Decisões repetíveis com fixtures e configuração fixa |
| RNF13 | UC08, UC11 | CT-RNF13 | Inspeção de segredos, ambiente local e HTTPS se autorizado |

### 6.1 Regras de negócio

| Regra | Casos de uso |
| --- | --- |
| RN01 | UC03, UC04, UC06, UC09 |
| RN02 | UC03, UC04, UC05 |
| RN03 | UC01, UC03, UC04, UC05, UC06, UC11 |
| RN04 | UC01, UC03, UC05, UC07, UC10, UC11 |
| RN05 | UC08, UC09 |
| RN06 | UC02, UC03, UC04, UC06, UC08, UC09 |
| RN07 | UC07 |
| RN08 | UC03, UC05, UC11 |
| RN09 | UC03, UC04, UC10 |
| RN10 | UC05, UC07, UC10 |

### 6.2 Rastreabilidade com a base FAQ

Cada linha indica a referência do CSV v0.1 efetivamente lido. Para todos os itens, os casos UC02, UC03, UC04, UC05, UC08 e UC09 são relevantes: organização por categoria, busca, controle de elegibilidade, bloqueio no estado atual e manutenção/revisão. A ligação com UC06 é acrescentada quando `answer_type=encaminhamento`. UC07 é opcional após resultado; UC10 utiliza a base como referência de avaliação, não como registro de uso. A tabela não altera `requirement_ids` do CSV.

| ID FAQ | Intenção | Categoria (`category`) | Pergunta canônica | Fonte primária | Tipo | Estado atual | UCs específicos |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FAQ-01 | Q01 | `institucional` | O que é a AGINOV? | FI02 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-02 | Q02 | `institucional` | Qual é a missão da agência? | FI01 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-03 | Q03 | `institucional` | Quais são os eixos de atuação? | FI01 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-04 | Q04 | `institucional` | A comunidade externa pode procurar a AGINOV? | FI02 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-05 | Q05 | `atendimento` | Como entrar em contato? | FI03 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |
| FAQ-06 | Q06 | `propriedade_intelectual` | O que é propriedade intelectual? | FI05 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-07 | Q07 | `propriedade_intelectual` | Que tipos de criação podem receber orientação? | FI05 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-08 | Q08 | `propriedade_intelectual` | O que é uma patente? | FI06 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-09 | Q09 | `propriedade_intelectual` | Qual a diferença entre invenção e modelo de utilidade? | FI06 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-10 | Q10 | `propriedade_intelectual` | O que é registro de software? | FI07 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-11 | Q11 | `propriedade_intelectual` | O que é uma marca? | FI08 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-12 | Q12 | `documentos` | Onde encontro o formulário de software? | FI09 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |
| FAQ-13 | Q13 | `documentos` | Onde encontro os formulários de invenção e modelo de utilidade? | FI09 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |
| FAQ-14 | Q14 | `documentos` | Onde encontro o formulário de marca? | FI09 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |
| FAQ-15 | Q15 | `documentos` | Onde encontro formulários de cultivar e desenho industrial? | FI09 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |
| FAQ-16 | Q16 | `tecnologia` | Como uma empresa pode procurar tecnologias da UNEMAT? | FI10 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |
| FAQ-17 | Q17 | `tecnologia` | Onde consultar o portfólio tecnológico? | FI11 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |
| FAQ-18 | Q18 | `tecnologia` | Como solicitar licenciamento de uma tecnologia? | FI10 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |
| FAQ-19 | Q19 | `servicos` | A universidade oferece serviços técnicos especializados? | FI13 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-20 | Q20 | `servicos` | Inventores independentes podem buscar apoio? | FI13 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |
| FAQ-21 | Q21 | `parcerias` | Como buscar parceria de PD&I com a UNEMAT? | FI14 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |
| FAQ-22 | Q22 | `empreendedorismo` | A AGINOV apoia incubação, startups ou empresas juniores? | FI04 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-23 | Q23 | `empreendedorismo` | O que é o ecossistema de inovação da UNEMAT? | FI16 | `informacao` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09 |
| FAQ-24 | Q24 | `editais` | Onde consultar oportunidades e editais de inovação? | FI17 | `encaminhamento` | `draft` | UC02, UC03, UC04, UC05, UC08, UC09, UC06 |

**Interpretação:** a base original não contém item elegível. Uma pergunta válida e em escopo que corresponda exatamente a FAQ-01, por exemplo, deve levar ao fallback em cenário local com a base íntegra em `draft`, desde que não haja falha técnica. Não se deve transformar os 24 rascunhos em aprovados para obter respostas de demonstração. Para testes positivos, criar cópia isolada ou fixtures sintéticas com estados, fontes, datas e permissões controlados; não registrar aprovação institucional fictícia no CSV real. O conjunto de ajuste não deve ser usado como conjunto final de avaliação (RN09).

## 7. Cenários candidatos para o plano de testes

Os sufixos S identificam cenários propostos dentro dos CT existentes. Não representam novos requisitos ou resultados executados. As entradas com dados pessoais são exclusivamente sintéticas e não devem ser copiadas para logs.

| Cenário candidato | Caso de uso | Condição | Resultado esperado |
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

Testes de integração, segurança, acessibilidade, desempenho e usabilidade devem ser detalhados no futuro plano, com ambiente, versões, dados, resultados esperados e critérios de aprovação. Nenhum teste do software foi executado para produzir esta modelagem.

## 8. Decisões abertas e propostas explícitas

| Pendência de REQUISITOS.md | Impacto nos casos de uso |
| --- | --- |
| P01–P03 | Validar categorias, fontes, canal, responsabilidade, revisão e expiração; UC02, UC04, UC06, UC08, UC09 |
| P04–P05 | Definir matcher, limiar, margem, tamanho máximo, timeout e limites de uso; UC03–UC05, UC11 |
| P06–P07 | Autorizar registros mínimos, prazo de retenção, política de falha de gravação e eventual token de feedback; UC03, UC05, UC07, UC10 |
| P08–P09 | Aprovar protocolo de avaliação, ambiente, instrumentos e critérios de acessibilidade; UC01, UC03, UC10, UC11 |
| P10 | Conciliar calendário e escopo individual/coletivo com equipe e orientadora. |

Propostas novas desta minuta a validar: identificadores UC e AT/PI; divisão da manutenção e aprovação em objetivos diferentes; solicitar reformulação quando dados pessoais forem detectados; retornar item materialmente alterado a `draft`; política de continuidade se falhar a gravação de evento. Não foram definidos limiares, prazo de retenção, credenciais, quantidade máxima de caracteres, estratégia de autenticação adicional nem novas rotas. A importação da FAQ é uma futura tarefa técnica, não uma funcionalidade já disponível.

## 9. Verificação documental e histórico

Verificações automatizadas locais: leitura dos arquivos, contagem e unicidade de IDs da FAQ, confirmação dos estados `draft`, comparação de referências de RF/RNF com os identificadores existentes e cobertura documental de RF, RNF e RN pelos casos ou restrições transversais. A sintaxe dos diagramas foi escrita para Mermaid; a renderização visual não foi executada nesta atividade, devendo ser conferida no GitHub antes do aceite.

- [ ] Revisar esta minuta com equipe e orientadora.
- [ ] Confirmar atores, categorias e canal com a AGINOV.
- [ ] Definir decisões abertas, política de aprovação e permissões.
- [ ] Conferir renderização dos diagramas Mermaid no GitHub.
- [ ] Elaborar `FLUXO_CONVERSACIONAL.md`, matriz consolidada e plano de testes com os mesmos IDs.
- [ ] Versionar no Git, registrar revisão e aprovação documental.

| Versão | Data | Alteração |
| --- | --- | --- |
| 0.1 | 02/12/2026 | Modelagem inicial de 11 casos de uso, três diagramas e rastreabilidade |

## 10. Referências

- CHATBOT AGINOV. *Especificação de requisitos*. v. 0.1, 1 dez. 2026. Documento de trabalho `REQUISITOS.md`, cópia local fornecida à atividade.
- CHATBOT AGINOV. *Base preliminar de conhecimento*. v. 0.1, 2 dez. 2026. `FAQ.csv`, cópia local fornecida à atividade.
- SOMMERVILLE, Ian. *Software engineering*. 10. ed. Global edition. Harlow: Pearson, 2016. Caps. 4–5.
- PEFFERS, Ken et al. A design science research methodology for information systems research. *Journal of Management Information Systems*, v. 24, n. 3, p. 45–77, 2007/2008. DOI: 10.2753/MIS0742-1222240302.

A modelagem não comprova funcionamento do protótipo, conformidade jurídica, aprovação das respostas ou conclusão de testes. A publicação e a validação institucional continuam pendentes.
