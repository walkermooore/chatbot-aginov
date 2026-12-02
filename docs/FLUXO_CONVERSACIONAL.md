# Fluxo conversacional — Chatbot AGINOV/UNEMAT

| Campo | Informação |
| --- | --- |
| Versão | 0.1 — minuta para validação |
| Data | 02/12/2026 |
| Subprojeto | Chatbot AGINOV — Análise de requisitos, projeto e testes |
| Etapa | Sprint 3 — Modelagem e prototipação |
| Estado | Especificação comportamental proposta; não implementada |

## 1. Objetivo e fontes de especificação

Modelar o atendimento informacional do MVP web, desde a abertura da interface até a apresentação de uma resposta cadastrada, fallback ou erro controlado. Definir a sequência das verificações de entrada, privacidade, escopo, elegibilidade e correspondência, de forma que a equipe possa implementar e testar o comportamento esperado sem inventar informações institucionais.

A atividade integra o projeto do artefato na DSRM (Peffers et al., 2007/2008). Em engenharia de software, os modelos de interação e comportamento complementam a especificação de requisitos e orientam a verificação (Sommerville, 2016, caps. 4–5 e 8). Não constitui demonstração nem avaliação concluída.

Foram inspecionadas as cópias locais dos documentos abaixo. Os caminhos são os previstos no repositório; os hashes identificam os arquivos efetivamente usados, não commits do GitHub.

| Documento | Versão | SHA-256 |
| --- | --- | --- |
| `docs/REQUISITOS.md` | 0.1 | `53530848c7b55e6301d7cbe7993783d698870364fc3d5d1f89649e186272bace` |
| `docs/CASOS_DE_USO.md` | 0.1 | `cad3abc8182c6f287261dc132f2b66bc54c50ffc32d148c54cf2fff09df4ea3c` |
| `data/FAQ.csv` | 0.1 | `5188a11c50a71058b919d4c37b81746a993d3852c49d25084a6a742987d4552d` |

A especificação contém 14 RFs, 13 RNFs, dez regras de negócio (RN) e onze casos de uso (UC). A FAQ contém 24 itens: 13 `informacao` e 11 `encaminhamento`, todos `draft`, com revisão ainda não registrada. As fontes de classe C são candidatas e as de classe E destinam-se a encaminhamento; a classificação não equivale a aprovação. Os requisitos e casos de uso permanecem normativos para esta minuta; novos códigos de fluxo, motivos e decisões abaixo são propostas complementares, não alterações automáticas dos documentos de origem.

## 2. Escopo, atores e responsabilidades

O MVP utiliza Python/Django, PostgreSQL, Django Templates e JavaScript, com manutenção pelo Django Admin. O atendimento é local, sem cadastro público, sem geração livre e sem transferência da conversa a terceiros. Não inclui WhatsApp, RAG/LLM, abertura de processos, decisões administrativas ou implantação pública.

- **AT01 — Visitante:** abre a interface, consulta categorias, envia perguntas, lê o resultado e pode avaliar sua utilidade.
- **AT02 — Mantenedor autorizado:** mantém categorias, fontes e itens; a aprovação depende de permissão específica e responsabilidade institucional definida (UC08–UC09).
- **AT03 — Pesquisador autorizado:** avalia o comportamento com dados sintéticos ou coleta autorizada; consulta métricas agregadas (UC10).

A orientadora e o representante da AGINOV são partes interessadas, não se presume que possuam contas. A aprovação da base e do canal de encaminhamento não é executada pelo fluxo público.

### 2.1 Interfaces previstas

| Interface | Comportamento esperado | Referência |
| --- | --- | --- |
| `GET /` | Saudação, limites, aviso de privacidade, pergunta e categorias | UC01–UC02 |
| `GET /api/v1/categories` | Listar categorias ativas | UC02 |
| `POST /api/v1/messages` | Processar pergunta e categoria opcional | UC03–UC06, UC11 |
| `POST /api/v1/feedback` | Avaliação facultativa quando habilitada | UC07 |
| `GET /api/v1/health` | Verificação técnica; não comprova disponibilidade institucional | UC11 |
| `/admin/` | Manutenção e revisão autorizadas | UC08–UC09 |

Os contratos, códigos HTTP e nomes de campos da API serão consolidados na Sprint 5, conforme REQUISITOS.md. Não se presume existência de rotas implementadas.

## 3. Fluxo conversacional geral

### 3.1 Diagrama de atendimento

```mermaid
flowchart TD
    A([Abrir interface]) --> B["FC01 - Saudação e aviso de privacidade"]
    B --> C["FC02 - Categorias ativas opcionais"]
    C --> D["FC03 - Enviar pergunta"]
    D --> E{"Formato, tamanho e categoria válidos?"}
    E -->|Não| V["Orientar correção"]
    V --> D
    E -->|Sim| P{"Dados pessoais detectados?"}
    P -->|Sim| R["Solicitar reformulação sem dados pessoais"]
    R --> D
    P -->|Não| Q["FC04 - Aplicar política de decisão"]
    Q --> S{"Resultado da decisão"}
    S -->|Resposta elegível| T["FC05 - Exibir resposta, fonte e revisão"]
    T --> X{"Tipo encaminhamento?"}
    X -->|Sim| H["FC07 - Exibir orientação validada"]
    X -->|Não| J["FC09 - Feedback se autorizado"]
    S -->|Fallback| F["FC06 - Informar ausência de resposta segura"]
    F --> H
    H --> M{"Resultado é fallback?"}
    M -->|Sim| L["FC08 - Registro mínimo se autorizado"]
    M -->|Não| J
    L --> J
    S -->|Falha técnica| U["FC10 - Comunicar indisponibilidade"]
    U --> K{"Continuar?"}
    J --> K
    K -->|Sim| D
    K -->|Não| Z([Encerrar])
```

FC07 nunca inventa canal: se não houver referência validada, comunica a limitação sem exibir endereço não aprovado. A falha de gravação de FC08 não autoriza inventar resposta; a continuidade segura descrita na seção 7 é proposta a validar. Falhas em qualquer dependência essencial podem acionar FC10, ainda que não representadas individualmente no diagrama. A falha apenas na lista de categorias permite pergunta sem filtro se o serviço de mensagens estiver disponível. O feedback não é oferecido em erro técnico ou entrada rejeitada.

### 3.2 Etapas e saídas observáveis

| ID | Etapa | Saída/condição | UC |
| --- | --- | --- | --- |
| FC01 | Iniciar atendimento | Saudação, finalidade, limites e aviso de privacidade | UC01 |
| FC02 | Consultar categoria | Lista de ativas; seleção opcional | UC02 |
| FC03 | Receber e validar | Entrada válida ou orientação de correção/reformulação | UC03 |
| FC04 | Avaliar escopo, elegibilidade e correspondência | Item elegível, motivo de fallback ou falha técnica | UC04 |
| FC05 | Apresentar resposta | Conteúdo cadastrado, fonte e revisão; sem geração livre | UC03, UC04 |
| FC06 | Tratar incerteza | Limitação comunicada sem afirmação não verificada | UC05 |
| FC07 | Encaminhar | Referência validada, ou limitação quando ausente | UC06 |
| FC08 | Registrar demanda não atendida | Metadados mínimos quando permitidos | UC05 |
| FC09 | Avaliar utilidade | Escolha facultativa; sem identificação | UC07 |
| FC10 | Comunicar indisponibilidade | Erro técnico distinto de fallback; nova tentativa quando possível | UC11 |

### 3.3 Interface e comportamento de retorno

A entrada não exige seleção prévia de categoria. A interface deve permitir navegação por teclado, foco perceptível e anúncio acessível das mudanças de estado. Durante a consulta, sinalizar carregamento sem depender apenas de cor. Após resposta, fallback ou erro, manter disponível a opção de nova pergunta quando possível.

Proposta para o MVP: cada pergunta é processada de maneira independente, usando apenas a categoria opcional atual. Não inferir intenções a partir de histórico; perguntas como “e quanto custa?” devem ser reformuladas se a referência não for suficiente. A categoria pode ser alterada ou removida explicitamente. Não persistir conversa, nem no navegador como histórico permanente. Evitar exibir texto da entrada quando houver indicação de dados pessoais.

## 4. Política de decisão (FC04)

### 4.1 Diagrama de decisão

```mermaid
flowchart TD
    A([Entrada validada e sem dado pessoal detectado]) --> B{"Orientação informacional em escopo?"}
    B -->|Não ou incerto| F["Fallback - escopo ou decisão oficial"]
    B -->|Sim| C["Consultar itens elegíveis"]
    C --> E{"Consulta e política operacionais?"}
    E -->|Não| T["Erro técnico"]
    E -->|Sim| D{"Há candidatos elegíveis?"}
    D -->|Não| N["Fallback - sem candidato elegível"]
    D -->|Sim| M["Normalizar e calcular pontuações"]
    M --> O{"Pontuações válidas?"}
    O -->|Não| T
    O -->|Sim| L{"Melhor pontuação atinge limiar?"}
    L -->|Não| K["Fallback - baixa confiança"]
    L -->|Sim| G{"Correspondência inequívoca?"}
    G -->|Não| H["Fallback - ambiguidade"]
    G -->|Sim| I{"Item segue elegível e orientação válida?"}
    I -->|Não| J["Fallback - conteúdo indisponível"]
    I -->|Sim| R["Retornar conteúdo cadastrado"]
```

Falha de infraestrutura na verificação final deve ser classificada como erro técnico, e não como conteúdo indisponível confirmado. Não se presume que exista um classificador de escopo implementado. O reconhecimento conservador de solicitações de decisão oficial e informações temporais requer regras explícitas e validação em corpus separado (P04/P08). Quando a natureza da solicitação não for reconhecida com segurança, utilizar fallback.

### 4.2 Pré-processamento e elegibilidade

A política de privacidade antecede a busca e qualquer registro de interação. Para entrada válida, recomenda-se normalização temporária de texto: remoção de espaços redundantes, comparação sem distinção de caixa e tratamento controlado de acentos e pontuação. Preservar negações, termos técnicos e números relevantes; não substituir automaticamente a intenção. A técnica final e seu versionamento dependem de P04. Não registrar texto normalizado, tokens ou hashes de perguntas como estratégia de anonimização.

Um item candidato deve satisfazer simultaneamente:

1. `status=approved`, categoria ativa e referência íntegra;
2. pergunta e resposta válidas, origem identificável, revisão válida e responsável registrado;
3. vigência conforme política P03 (inclusive tratamento de `valid_until` vazio a definir);
4. fonte e orientação compatíveis com sua classificação e restrições; fonte classe E somente para encaminhamento e nunca para afirmar edital vigente ou prazo não verificado;
5. quando `answer_type=encaminhamento`, referência de destino efetivamente validada.

A existência de uma URL no CSV ou a data `accessed_at` não comprova revisão ou vigência. Item em `draft`, `expired`, `archived` ou com inconsistência essencial deve ser excluído, mesmo se a pergunta for idêntica à canônica. Uma falha que impeça determinar a elegibilidade com segurança não autoriza recuperar conteúdo. A proposta é revalidar a elegibilidade no momento de selecionar/retornar o item, utilizando uma visão consistente da base ou tratamento equivalente para evitar servir conteúdo retirado durante a consulta. O procedimento de expiração e verificação de links será aprovado em P03.

### 4.3 Correspondência textual e política de confiança

O matcher local compara a entrada normalizada com `question`, `variations` e `keywords`. A técnica, a escala e os pesos ainda não estão definidos. A categoria selecionada poderá restringir o conjunto de candidatos; esta minuta propõe filtro estrito, sem relaxamento silencioso. Se não houver candidato, permitir ao visitante retirar o filtro e reenviar.

A comparação é entre itens distintos (FAQ IDs), não entre duas variações do mesmo item. Denotar por `s1` a melhor pontuação e por `s2` a segunda melhor pontuação de outro item, quando existir; `T` é o limiar mínimo e `M` a margem de ambiguidade na mesma escala.

Proposta para avaliação e implementação:

- exigir `s1 >= T`; se houver segundo item, exigir também `s1 > s2` e `s1 - s2 >= M`;
- empate entre itens diferentes sempre resulta em fallback, mesmo que `M=0`;
- com um único candidato, aplicar o limiar e todas as outras verificações; a margem não se aplica;
- pontuações ausentes, não finitas, fora da escala configurada ou configuração inválida indicam erro técnico;
- uma correspondência canônica exata não contorna a política de escopo, elegibilidade ou ambiguidade;
- solicitação composta por mais de uma intenção, negação ou restrição não compreendida exige fallback quando não houver uma única resposta adequada;
- pontuação de similaridade não representa probabilidade de acerto.

As comparações inclusivas nos limites e o filtro estrito são decisões propostas para facilitar testes de fronteira, sujeitas à validação. Não adotar números arbitrários para `T` e `M`. Calibrar no corpus de ajuste, congelar técnica, parâmetros e versão da FAQ e avaliar em corpus reservado distinto (RN09). Critérios de aceitação de qualidade permanecem os da seção 8 de REQUISITOS.md.

### 4.4 Tabela de decisões ordenadas

A primeira condição aplicável determina o resultado, salvo falha técnica essencial que impede decisão confiável. Os códigos `FD` e motivos são identificadores documentais novos.

| ID | Condição | Resultado previsto | Motivo interno proposto | Rastreabilidade |
| --- | --- | --- | --- | --- |
| FD01 | Formato/tamanho/categoria inválidos | Correção; não consultar FAQ | `invalid_input` | RF01, RF03, RNF02, UC03 |
| FD02 | Dados pessoais detectados | Reformular; descartar entrada | `privacy_reformulation` | RN04, RNF01, UC03 |
| FD03 | Fora de escopo ou decisão oficial | Fallback e orientação segura | `out_of_scope` / `official_decision` | RF05, RF06, RN03, UC04, UC05 |
| FD04 | Dependência essencial indisponível ou configuração inválida | Erro técnico | `technical_error` | RF14, RN08, UC11 |
| FD05 | Nenhum candidato elegível | Fallback | `no_eligible_candidate` | RF02, RF11, RN01, UC04, UC05 |
| FD06 | Melhor pontuação abaixo de T | Fallback | `low_confidence` | RF05, RN02, RNF12, UC04, UC05 |
| FD07 | Empate ou margem insuficiente; intenção não inequívoca | Fallback | `ambiguous` | RF05, RN02, RNF12, UC04, UC05 |
| FD08 | Item perde elegibilidade ou destino necessário não é válido | Fallback | `content_unavailable` | RF10, RF11, RN06, UC04, UC06 |
| FD09 | Item elegível, suficiente, inequívoco, tipo informação | Resposta cadastrada, fonte e revisão | `matched` | RF02, RF10, RF11, UC03 |
| FD10 | Mesmas condições, tipo encaminhamento com destino validado | Resposta cadastrada e orientação | `matched_referral` | RF02, RF06, RF10, UC06 |
| FD11 | Fallback sem canal oficial validado | Limitação sem link não aprovado; bloquear liberação institucional | `channel_unavailable` (diagnóstico separado) | RF06, RN03, P02, UC05, UC06 |
| FD12 | Falha apenas na gravação de metadados/feedback | Preservar resultado seguro; informar falha do feedback quando aplicável | `recording_error` (diagnóstico separado) | RF04, RF08, RN08, UC05, UC07 |

FD11 e FD12 são decisões posteriores à classificação inicial e não sobrescrevem o motivo semântico do fallback. FD01 e FD02 não constituem fallback semântico, e FD04 não constitui resposta ou fallback. Códigos técnicos não devem aparecer como mensagens públicas.

## 5. Mensagens e estados da interação

As mensagens abaixo são textos propostos de interface, não respostas aprovadas da FAQ. O título e o endereço do canal são obtidos exclusivamente de configuração validada, nunca de texto ilustrativo.

| ID | Estado | Mensagem proposta |
| --- | --- | --- |
| MSG01 | Saudação | Olá! Sou o assistente virtual de orientação inicial da AGINOV/UNEMAT. Não substituo o atendimento oficial. Não envie documentos pessoais, senhas, dados bancários ou informações sensíveis. Em que posso ajudar? |
| MSG02 | Entrada vazia | Digite uma pergunta para continuar. |
| MSG03 | Entrada inválida | Não foi possível processar a entrada. Verifique o tamanho da pergunta ou a categoria selecionada e tente novamente. |
| MSG04 | Privacidade | Reformule sua pergunta sem incluir dados pessoais ou informações confidenciais. |
| MSG05 | Processamento | Consultando a base de informações. |
| MSG06 | Resposta | Exibir exatamente a resposta cadastrada, seguida do título da fonte, referência consultável e data de revisão. |
| MSG07 | Fallback | Não encontrei uma orientação segura para essa pergunta. Você pode reformular a dúvida ou consultar o canal oficial indicado, quando disponível. |
| MSG08 | Encaminhamento | Para obter informações oficiais ou tratar seu caso, consulte a referência institucional indicada. |
| MSG09 | Canal ausente | A referência de atendimento ainda não está confirmada neste protótipo. Não posso indicar um contato não verificado. |
| MSG10 | Erro técnico | O serviço está temporariamente indisponível. Tente novamente mais tarde. |
| MSG11 | Feedback | Esta resposta foi útil? Sim / Não. |
| MSG12 | Feedback registrado | Obrigado pela avaliação. |
| MSG13 | Falha de feedback | Não foi possível registrar sua avaliação. Você pode continuar utilizando o assistente. |

A resposta de tipo encaminhamento (MSG06 + referência aplicável) é uma resposta elegível, não um fallback. Se a referência necessária for inválida, não emitir o conteúdo como orientação vigente (FD08). Uma mensagem de erro pode incluir somente canal previamente validado, quando disponível.

### 5.1 Estados da interface

```mermaid
stateDiagram-v2
    [*] --> Abertura
    Abertura --> Pronto: apresentar avisos
    Pronto --> Validando: enviar pergunta
    Validando --> Corrigir: entrada inválida ou dado pessoal
    Corrigir --> Pronto: reformular
    Validando --> Consultando: entrada válida
    Consultando --> Resposta: item elegível
    Consultando --> Fallback: sem resposta segura
    Consultando --> Erro: falha técnica
    Resposta --> Feedback: opção habilitada e escolhida
    Fallback --> Feedback: opção habilitada e escolhida
    Feedback --> Pronto: concluir ou falhar registro
    Resposta --> Pronto: nova pergunta
    Fallback --> Pronto: reformular
    Erro --> Pronto: tentar novamente
    Pronto --> [*]: encerrar
```

As transições descrevem estados visíveis, não estados persistidos de sessão. Encerrar também pode ocorrer a qualquer momento pela saída da página. A interface não deve prometer que um serviço totalmente indisponível enviará mensagem; nesse caso, o cliente apresenta falha de comunicação quando possível.

## 6. Integração com a FAQ

### 6.1 Campos utilizados

| Finalidade | Campos efetivamente presentes na FAQ |
| --- | --- |
| Identificar a intenção e o item | `id`, `intent_id` |
| Filtrar e apresentar assunto | `category`, `category_label` |
| Realizar correspondência | `question`, `variations`, `keywords` |
| Apresentar o resultado | `answer`, `answer_type` |
| Identificar evidência e restrições | `source_id`, `source_title`, `source_url`, `source_locator`, `source_class`, `additional_sources`, `notes` |
| Controlar revisão e vigência | `status`, `accessed_at`, `reviewed_at`, `reviewed_by`, `valid_until` |
| Rastrear avaliação e versão | `requirement_ids`, `dataset_version` |

As listas JSON embutidas no CSV podem ser importadas para entidades relacionadas no Django/PostgreSQL. A decisão final de modelagem de dados é posterior; o fluxo não depende de armazenar a pergunta enviada. A categoria ativa e a validade do canal exigem registros ou configurações próprios: não existem campos específicos de ativação de categoria ou aprovação de canal no CSV.

### 6.2 Rastreabilidade por item

Todos os itens abaixo estão em `draft`; nenhum pode ser retornado pelo chatbot atual. Para todos, FC04 aplica FD05 quando a base contém apenas esses rascunhos (desde que a entrada seja válida, em escopo e o serviço esteja operacional). Os fluxos de resposta indicados na última coluna são condicionais a aprovação real ou à utilização de fixtures sintéticas isoladas em testes. FC01–FC03, FC06–FC10 são transversais quando suas condições se aplicam.

| FAQ | Intenção | Categoria | Fonte | Tipo | Estado | Fluxo após aprovação/fixture |
| --- | --- | --- | --- | --- | --- | --- |
| FAQ-01 | Q01 | `institucional` | FI02 | `informacao` | `draft` | FC04, FC05 |
| FAQ-02 | Q02 | `institucional` | FI01 | `informacao` | `draft` | FC04, FC05 |
| FAQ-03 | Q03 | `institucional` | FI01 | `informacao` | `draft` | FC04, FC05 |
| FAQ-04 | Q04 | `institucional` | FI02 | `informacao` | `draft` | FC04, FC05 |
| FAQ-05 | Q05 | `atendimento` | FI03 | `encaminhamento` | `draft` | FC04, FC05, FC07 |
| FAQ-06 | Q06 | `propriedade_intelectual` | FI05 | `informacao` | `draft` | FC04, FC05 |
| FAQ-07 | Q07 | `propriedade_intelectual` | FI05 | `informacao` | `draft` | FC04, FC05 |
| FAQ-08 | Q08 | `propriedade_intelectual` | FI06 | `informacao` | `draft` | FC04, FC05 |
| FAQ-09 | Q09 | `propriedade_intelectual` | FI06 | `informacao` | `draft` | FC04, FC05 |
| FAQ-10 | Q10 | `propriedade_intelectual` | FI07 | `informacao` | `draft` | FC04, FC05 |
| FAQ-11 | Q11 | `propriedade_intelectual` | FI08 | `informacao` | `draft` | FC04, FC05 |
| FAQ-12 | Q12 | `documentos` | FI09 | `encaminhamento` | `draft` | FC04, FC05, FC07 |
| FAQ-13 | Q13 | `documentos` | FI09 | `encaminhamento` | `draft` | FC04, FC05, FC07 |
| FAQ-14 | Q14 | `documentos` | FI09 | `encaminhamento` | `draft` | FC04, FC05, FC07 |
| FAQ-15 | Q15 | `documentos` | FI09 | `encaminhamento` | `draft` | FC04, FC05, FC07 |
| FAQ-16 | Q16 | `tecnologia` | FI10 | `encaminhamento` | `draft` | FC04, FC05, FC07 |
| FAQ-17 | Q17 | `tecnologia` | FI11 | `encaminhamento` | `draft` | FC04, FC05, FC07 |
| FAQ-18 | Q18 | `tecnologia` | FI10 | `encaminhamento` | `draft` | FC04, FC05, FC07 |
| FAQ-19 | Q19 | `servicos` | FI13 | `informacao` | `draft` | FC04, FC05 |
| FAQ-20 | Q20 | `servicos` | FI13 | `encaminhamento` | `draft` | FC04, FC05, FC07 |
| FAQ-21 | Q21 | `parcerias` | FI14 | `encaminhamento` | `draft` | FC04, FC05, FC07 |
| FAQ-22 | Q22 | `empreendedorismo` | FI04 | `informacao` | `draft` | FC04, FC05 |
| FAQ-23 | Q23 | `empreendedorismo` | FI16 | `informacao` | `draft` | FC04, FC05 |
| FAQ-24 | Q24 | `editais` | FI17 | `encaminhamento` | `draft` | FC04, FC05, FC07 |

### 6.3 Exemplos de interação esperada (não executados)

| Entrada de referência | Condição do cenário | Resultado esperado |
| --- | --- | --- |
| “O que é a AGINOV?” (FAQ-01) | CSV original, sem itens aprovados | Fallback por ausência de candidato elegível; não emitir o texto da FAQ |
| “O que significa AGINOV?” (variação de FAQ-01) | Fixture sintética isolada, elegível e acima dos critérios | Retornar texto da fixture com fonte e revisão de teste claramente identificadas, sem simular aprovação institucional |
| “Onde consultar oportunidades e editais de inovação?” (FAQ-24) | Fixture elegível do tipo encaminhamento, destino de teste validado | Exibir encaminhamento cadastrado; não afirmar que edital está aberto |
| “Minha patente será aprovada?” | Decisão individual | Fallback e encaminhamento seguro, sem garantir deferimento |
| “marca ou patente?” | Dois itens com pontuações empatadas em fixture | Fallback por ambiguidade, solicitar reformulação |
| “Como entrar em contato?” (FAQ-05) | Canal não validado e base em rascunho | Fallback sem divulgar telefone divergente; MSG09 |
| Entrada sintética com dado pessoal detectado | Cenário controlado | Solicitar reformulação; não buscar nem persistir o texto |
| Pergunta válida com banco indisponível | Falha simulada | MSG10; erro técnico distinto de fallback |

Os exemplos de entrada não constituem conjunto final de avaliação. As variações já presentes na FAQ servem ao conhecimento e ao ajuste, não a uma medida independente de generalização.

## 7. Exceções, privacidade e observabilidade

### 7.1 Sequência de fallback e registro autorizado

```mermaid
sequenceDiagram
    actor V as Visitante
    participant I as Interface
    participant S as Serviço de mensagens
    participant K as Base de conhecimento
    participant E as Registro mínimo
    V->>I: Pergunta e categoria opcional
    I->>S: POST /api/v1/messages
    S->>S: Validar entrada e privacidade
    alt Entrada inválida ou dado pessoal detectado
        S-->>I: Orientar correção ou reformulação
    else Entrada válida
        S->>S: Verificar escopo
        opt Solicitação em escopo
            S->>K: Consultar itens elegíveis
            K-->>S: Candidatos ou falha
        end
        alt Falha técnica essencial
            S-->>I: Erro controlado
        else Resposta segura
            S-->>I: Conteúdo cadastrado, fonte e revisão
        else Sem resposta segura
            S->>S: Verificar referência de encaminhamento
            opt Registro mínimo autorizado
                S->>E: Motivo, categoria e faixa quando aplicável
                E-->>S: Gravação ou falha
            end
            S-->>I: Fallback e referência válida se disponível
        end
    end
    I-->>V: Apresentar resultado acessível
```

### 7.2 Tratamento das exceções

| ID | Evento | Tratamento previsto |
| --- | --- | --- |
| EX01 | Entrada vazia, excessiva, malformada ou categoria inválida | Rejeitar antes da busca; mensagem de correção, sem persistência |
| EX02 | Dados pessoais detectados | Descartar entrada e solicitar reformulação; detecção não garante anonimização |
| EX03 | Categorias indisponíveis | Informar falha; permitir consulta sem filtro somente se mensagens operacionais |
| EX04 | Todos os itens em rascunho, expirados ou arquivados | Fallback; não revelar conteúdo não aprovado |
| EX05 | Fonte comprovadamente inválida ou vigência encerrada | Excluir item; fallback se não houver resposta segura |
| EX06 | Canal de encaminhamento ausente | Não apresentar endereço não validado; bloquear liberação institucional |
| EX07 | Falha na consulta, matcher, configuração, endpoint ou timeout | Erro técnico controlado; nova tentativa quando possível |
| EX08 | Falha ao gravar evento de fallback | Manter orientação segura, sinalizar falha técnica de gravação separadamente, sem dados pessoais; proposta a aprovar em P06 |
| EX09 | Feedback inválido, token inválido se utilizado ou erro de gravação | Não registrar escolha inválida; informar falha sem invalidar resultado anterior |
| EX10 | Falha de rede impede comunicação | Cliente indica indisponibilidade quando possível; não simular resposta |
| EX11 | Tentativa de execução de script, requisição não autorizada ou CSRF inválido quando aplicável | Rejeitar ou escapar conteúdo conforme contrato e contexto; não expor detalhes internos |
| EX12 | Alteração ou retirada de conteúdo durante consulta | Não devolver item cuja elegibilidade deixou de ser confirmada; verificar consistência; erro técnico se falha impedir decisão |

### 7.3 Política de registro

RF04 é obrigatório no MVP, mas RN10 e RNF10 condicionam a coleta real à autorização e à política de retenção. No desenvolvimento, usar somente eventos sintéticos ou configurações autorizadas. Se a coleta estiver desabilitada, apresentar fallback normalmente, registrar a limitação metodológica no relatório e não afirmar que RF04 foi validado em uso real.

Campos de evento de fallback admitidos pela especificação: motivo, categoria quando disponível e faixa de pontuação quando aplicável. Versão da base e configuração devem ser identificadas no contexto da avaliação (por exemplo, no manifesto de execução separado). Eventual data técnica mínima para retenção, faixas de pontuação, vinculação a resultados e dados de auditoria adicional dependem de aprovação P06/P07; nenhum prazo numérico é definido.

Não persistir pergunta bruta, texto normalizado, conversa completa, CPF, RG, senha, dado bancário, IP ou identificadores pessoais nos registros de interação. Revisar também logs de acesso, erros, corpo de requisição, ferramentas de depuração e armazenamento no cliente. Eventual registro técnico deve ser mínimo, protegido, sem conteúdo pessoal e sujeito a acesso e retenção definidos. Sanitização não garante anonimização. Não ativar telemetria externa nem encaminhar conversa a terceiros.

### 7.4 Feedback e indicadores

Feedback (RF08/UC07) e métricas agregadas (RF13/UC10) são Should. Se habilitada e autorizada, a interface apresenta escolha útil/não útil após resposta ou fallback. Não exige cadastro nem texto livre; escolha inválida ou omitida não gera registro. Associação a item/resultado e eventual token temporário não identificador seguem P07. Não disponibilizar feedback para erros técnicos e entradas rejeitadas nesta proposta.

Os motivos de fallback permitem identificar lacunas sem guardar perguntas. Falha técnica, entrada inválida, reformulação por privacidade, resposta recuperada de encaminhamento e fallback semântico devem ser distinguidos na avaliação. Não inferir frequência real de demanda com base no CSV, nem converter a taxa de feedback útil em taxa de respostas corretas. As métricas da seção 8 de REQUISITOS.md exigem gabarito e protocolo; relatar contagens, exclusões e denominadores, inclusive denominador zero como não aplicável.

## 8. Matriz de rastreabilidade do fluxo

A matriz preserva os IDs reservados de testes. Os RF e RNF sem fluxo público direto são tratados como dependências ou verificações transversais. O vínculo é documental, não cobertura de execução.

| Requisito | Fluxo ou dependência | Caso de uso | Teste reservado |
| --- | --- | --- | --- |
| RF01 | FC03 | UC03 | CT-RF01 |
| RF02 | FC04, FC05 | UC03, UC04 | CT-RF02 |
| RF03 | FC02 | UC02 | CT-RF03 |
| RF04 | FC06, FC08 | UC05 | CT-RF04 |
| RF05 | FC04, FC06 | UC04, UC05 | CT-RF05 |
| RF06 | FC07, FC10 | UC05, UC06, UC11 | CT-RF06 |
| RF07 | Dependência de manutenção e revisão da base | UC08, UC09 | CT-RF07 |
| RF08 | FC09 | UC07 | CT-RF08 |
| RF09 | FC01 | UC01 | CT-RF09 |
| RF10 | FC04, FC05, FC07; revisão da base | UC03, UC04, UC06, UC09 | CT-RF10 |
| RF11 | FC04, FC05; revisão da base | UC03, UC04, UC09 | CT-RF11 |
| RF12 | Dependência de qualidade cadastral | UC08, UC09 | CT-RF12 |
| RF13 | Avaliação agregada de resultados e eventos | UC10 | CT-RF13 |
| RF14 | FC10 | UC11 | CT-RF14 |
| RNF01 | FC01, FC03, FC07–FC10; agregação protegida | UC01, UC03, UC05, UC06, UC07, UC10, UC11 | CT-RNF01 |
| RNF02 | FC02, FC03, FC09, FC10; permissões administrativas | UC02, UC03, UC07, UC08, UC09, UC11 | CT-RNF02 |
| RNF03 | FC01–FC03, FC05–FC07, FC09, FC10 | UC01, UC02, UC03, UC05, UC06, UC07, UC11 | CT-RNF03 |
| RNF04 | Interface: abertura, consulta, carregamento, erro e feedback | UC01, UC02, UC03, UC07, UC11 | CT-RNF04 |
| RNF05 | FC04; medição no protocolo | UC03, UC10 | CT-RNF05 |
| RNF06 | FC04–FC07; avaliação reservada e revisão | UC03, UC04, UC05, UC06, UC09, UC10 | CT-RNF06 |
| RNF07 | FC04, FC10; separação de serviços e persistência | UC04, UC08, UC11 | CT-RNF07 |
| RNF08 | Transversal: instalação e reprodução local | Transversal — UC01–UC11 | CT-RNF08 |
| RNF09 | FC02–FC08; integridade e versão da base | UC02, UC03, UC04, UC05, UC06, UC08, UC09, UC10 | CT-RNF09 |
| RNF10 | FC08, FC09; retenção e acesso | UC05, UC07, UC10 | CT-RNF10 |
| RNF11 | Avaliação de tarefas e compreensão do fluxo | UC10 | CT-RNF11 |
| RNF12 | FC04, FC06, FC08; decisão reproduzível | UC03, UC04, UC05, UC10 | CT-RNF12 |
| RNF13 | Transversal: configuração segura e ambiente local | UC08, UC11 | CT-RNF13 |

### 8.1 Regras de negócio

| Regra | Aplicação no fluxo |
| --- | --- |
| RN01 | FC04–FC05: excluir item não aprovado, sem revisão ou referência válida |
| RN02 | FC04, FC06: limiar, margem e fallback |
| RN03 | FC01, FC04, FC06, FC07, FC10: não inventar informação ou decisão |
| RN04 | FC01, FC03, FC08, FC09, FC10: minimização, descarte e logs |
| RN05 | Dependência de UC08–UC09: manutenção e aprovação por permissão |
| RN06 | FC02, FC04, FC05, FC07: categoria, fonte, revisão e validade |
| RN07 | FC09: avaliação facultativa e token mínimo quando aplicável |
| RN08 | FC10 e tratamento de falhas: não improvisar nem revelar exceções |
| RN09 | FC04 e avaliação UC10: separar ajuste e conjunto reservado |
| RN10 | FC08–FC09 e UC10: autorização para coleta real e testes com pessoas |

## 9. Cenários candidatos à avaliação

Reutilizam-se os identificadores CT reservados no REQUISITOS.md e a decomposição de cenários existente no CASOS_DE_USO.md. Os códigos `CF` abaixo são referências de cenário conversacional, não novos IDs de requisito ou casos de teste executados.

| Cenário | Condição preparada | Resultado esperado | Teste relacionado |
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

Cada cenário deve receber pré-condições, massas de dados sintéticas, passos, resultado esperado e evidências no PLANO_TESTES.md/CASOS_TESTE.md. Nenhum cenário está executado. Não utilizar a FAQ em rascunho como fixture aprovada sem isolá-la e rotulá-la como dado de teste.

## 10. Decisões abertas e critérios de liberação

| Pendência existente | Decisão que falta |
| --- | --- |
| P01 | Confirmar categorias, demandas, fontes e responsáveis |
| P02 | Aprovar referência do canal oficial e texto de encaminhamento; sem isso não liberar atendimento institucional |
| P03 | Definir validade, tratamento de datas vazias, classificação de fontes, revisão de links e invalidação de alterações materiais |
| P04 | Aprovar algoritmo de correspondência, regra de escopo, normalização, escala, T, M e política de categoria |
| P05 | Definir tamanho máximo, timeout, limite de uso e tratamento de fronteiras |
| P06 | Aprovar política de privacidade, registros mínimos, retenção e continuidade após falha de gravação |
| P07 | Confirmar feedback, vinculação a resultado e eventual token |
| P08 | Aprovar corpus reservado, gabarito, metas, protocolo e autorizações aplicáveis |
| P09 | Definir ambiente, versões e procedimentos de acessibilidade |
| P10 | Conciliar calendário do subprojeto e roadmap coletivo |

As propostas novas desta minuta incluem IDs FC/FD/EX/MSG/CF, mensagens de interface, filtro estrito de categoria, consulta independente de histórico, regras inclusivas de limiar e margem, tratamento de empate, classificação de resultados e continuidade em falha não essencial. Não são decisões institucionais aprovadas. Não se fixam parâmetros de confiança, tempo de retenção, limites de caracteres ou novos contratos de API.

Condições mínimas para eventual liberação institucional: conteúdo aprovado e vigente; canal validado; política de privacidade e autorização aplicável; protótipo integrado com fluxos críticos testados e critérios aprovados; correção dos defeitos críticos; autorização de implantação. A avaliação local com fixtures é distinta de piloto com pessoas. O relatório parcial pode descrever a modelagem mesmo sem atender às condições de liberação.

## 11. Verificação documental, histórico e referências

Verificações realizadas na elaboração: leitura dos três arquivos, identificação de suas versões e hashes, conferência dos IDs de RF/RNF/RN/UC, conferência de unicidade e estados da FAQ e comparação dos vínculos de rastreabilidade com os documentos de origem. Os diagramas foram redigidos em Mermaid; sua renderização não foi executada nesta atividade. Não houve execução de software, consulta a banco, entrevistas, aprovação institucional ou commit.

- [ ] Revisar a ordem das decisões, mensagens e exceções com equipe e orientadora.
- [ ] Validar os canais e a política de conteúdo com a AGINOV.
- [ ] Conferir a renderização dos diagramas no GitHub.
- [ ] Consolidar a matriz de rastreabilidade e o plano de testes.
- [ ] Registrar revisão documental, versões e commit efetivo.

| Versão | Data | Alteração |
| --- | --- | --- |
| 0.1 | 02/12/2026 | Fluxo conversacional inicial, decisões, mensagens, exceções e rastreabilidade |

### Referências

- CHATBOT AGINOV. *Especificação de requisitos*. v. 0.1, 1 dez. 2026. `REQUISITOS.md`.
- CHATBOT AGINOV. *Casos de uso — Chatbot AGINOV/UNEMAT*. v. 0.1, 2 dez. 2026. `CASOS_DE_USO.md`.
- CHATBOT AGINOV. *Base preliminar de conhecimento*. v. 0.1, 2 dez. 2026. `FAQ.csv`.
- SOMMERVILLE, Ian. *Software engineering*. 10. ed. Global edition. Harlow: Pearson, 2016. Caps. 4–5 e 8.
- PEFFERS, Ken et al. A design science research methodology for information systems research. *Journal of Management Information Systems*, v. 24, n. 3, p. 45–77, 2007/2008. DOI: 10.2753/MIS0742-1222240302.

Esta minuta é um artefato documental da Sprint 3. Não comprova funcionamento do chatbot, precisão de respostas, conformidade jurídica ou aprovação institucional.
