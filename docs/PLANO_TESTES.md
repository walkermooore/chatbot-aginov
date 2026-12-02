# Plano de testes — Chatbot AGINOV/UNEMAT

| Campo | Informação |
| --- | --- |
| Versão | 0.1 — minuta para validação |
| Data | 02/12/2026 |
| Subprojeto | Chatbot AGINOV — Análise de requisitos, projeto e testes |
| Etapa | Preparação antecipada da avaliação (Sprints 4–10, especialmente 8–9) |
| Artefato-alvo | MVP web informacional, Django e PostgreSQL |
| Estado | Planejamento; nenhum teste de software executado nesta entrega |

## 1. Finalidade e escopo

Definir uma estratégia proporcional a uma IC voluntária de seis meses para verificar o atendimento aos requisitos e avaliar a viabilidade do protótipo. A avaliação investigará: (QAV01) se as interações cumprem os critérios funcionais e de segurança; (QAV02) se respostas e encaminhamentos são adequados e rastreáveis e se o fallback é usado quando necessário; (QAV03) se a interface é compreensível e operável; (QAV04) se a execução é reproduzível e tem desempenho local compatível com o MVP. QAV são identificadores propostos para avaliação, não questões oficiais do plano de trabalho.

Inclui interface pública, categorias, pergunta, política de correspondência, resposta/fonte, fallback, registro mínimo autorizado, feedback facultativo, manutenção pelo Django Admin, persistência, agregação, tratamento de erros, acessibilidade, segurança básica e reprodução da instalação. Testes de integração usam PostgreSQL, não apenas substituto em memória. Exclui WhatsApp, RAG, IA generativa, painel editorial customizado, alta disponibilidade, pentest de produção e implantação oficial. Não enviar tráfego de teste aos portais institucionais: conferência de conteúdo e links é documental ou manual, sem carga nem sondagem.

O planejamento consultado na `main` prevê execução incremental: testes acompanham a implementação e a avaliação consolidada ocorre nas Sprints 8–9; a Sprint 10 comunica resultados. A antecipação deste plano não significa encerramento ou execução dessas sprints. Confirmar calendário e objetivos oficiais com a orientadora (P10).

## 2. Fundamentação científica

Sommerville (2016, caps. 4, 7 e 8) fundamenta a relação entre requisitos, projeto, verificação e validação. A verificação compara o comportamento observado com a especificação; a validação investiga se a solução atende à finalidade de uso. Testes unitários, de integração e de sistema são complementares, e casos negativos ajudam a descobrir defeitos. Testes aprovados não demonstram ausência de falhas.

Na Design Science Research, a utilidade e a qualidade do artefato precisam ser avaliadas em relação ao problema que motivou sua construção (Hevner et al., 2004). A DSRM distingue a construção, a demonstração, a avaliação e a comunicação; resultados da avaliação podem motivar revisões da solução (Peffers et al., 2008). O presente plano integra a preparação dessas etapas, não constitui demonstração ou avaliação experimental.

Adamopoulou e Moussiades (2020) apresentam conceitos, classificação e arquiteturas de chatbots; Caldarini, Jaf e McGarry (2022) discutem mecanismos de resposta, limitações e avaliação de sistemas conversacionais. Para o domínio restrito da AGINOV, propõe-se avaliar seleção de conteúdo revisado, adequação à intenção, tratamento da incerteza e proveniência, não capacidade de gerar texto livre. A pontuação do matcher não é probabilidade de acerto.

O planejamento de privacidade toma como referência a LGPD, sobretudo os princípios de finalidade, necessidade, segurança e prevenção e as medidas de segurança do tratamento (Brasil, 2018, arts. 6º e 46, conforme cópia local compilada de 24/06/2026). A base legal, a vigência normativa, as responsabilidades e as autorizações devem ser verificadas institucionalmente; o plano não é parecer jurídico ou certificação de conformidade. A avaliação inicial utiliza dados sintéticos. A bibliografia específica de usabilidade/SUS deverá ser complementada e revisada antes de adotar o instrumento.

## 3. Base documental e controle de versões

Os documentos locais foram lidos nesta atividade; hashes SHA-256 identificam o conteúdo analisado, não uma aprovação ou commit. PLANEJAMENTO.md e ARQUITETURA.md foram consultados pela visualização pública da branch main em 02/12/2026; não foi obtido hash de commit ou cópia bruta desses dois arquivos. Não se presume que as cópias locais correspondam à branch vigente. Antes da execução, reconciliar versões e registrar o commit efetivamente testado.

| Arquivo | Uso no plano | SHA-256 da cópia local |
| --- | --- | --- |
| `docs/MATRIZ_BIBLIOGRAFICA.md` | Referencial e indicadores candidatos | `d932141c76da0eb7fb7c9f5dc25a5529f643b99473409266ca7319c1300da182` |
| `docs/FICHAMENTOS_CIENTIFICOS.md` | Síntese das fontes científicas | `08425896c90136f10029eb1a47cc83094ee69378582ddf44dbc21e82e625fb6b` |
| `docs/FUNDAMENTACAO_TEORICA.md` | Referencial narrativo e limites | `0a94030ee738e18df8757c66b36fc30c79dcbeddbe0aa0a2cf7e09ae32092af0` |
| `docs/REQUISITOS.md` | Critérios de aceitação, prioridades, RN e pendências P01–P10 | `53530848c7b55e6301d7cbe7993783d698870364fc3d5d1f89649e186272bace` |
| `docs/FONTES_INSTITUCIONAIS.md` | Inventário FI, classificação, restrições e canais | `51b8f915438e4eadd22809e525cbef93ef6cbd9e1ddbd7bf20457729ce838f96` |
| `data/FAQ.csv` | Massa original, estados, perguntas, fontes e revisão | `5188a11c50a71058b919d4c37b81746a993d3852c49d25084a6a742987d4552d` |
| `docs/CASOS_DE_USO.md` | UC e cenários S | `cad3abc8182c6f287261dc132f2b66bc54c50ffc32d148c54cf2fff09df4ea3c` |
| `docs/FLUXO_CONVERSACIONAL.md` | FC, FD e cenários CF | `373cafa10c9562322d092630de0aa8f7b04adcf2b35479de1f37a63b2a4739fc` |
| `docs/RASTREABILIDADE.md` | OBJ, CT, vínculos e lacunas | `89e32611c09ad4f15ab196a635898e0d7cb79127576ca72fef0d7e8080c7223c` |

| Documento remoto | Uso | Referência |
| --- | --- | --- |
| PLANEJAMENTO.md | Sprints, estratégia, métricas e definição de pronto | [main/docs/PLANEJAMENTO.md](https://github.com/walkermooore/chatbot-aginov/blob/main/docs/PLANEJAMENTO.md) |
| ARQUITETURA.md | Limites do MVP, camadas, ambiente e dependências | [main/docs/ARQUITETURA.md](https://github.com/walkermooore/chatbot-aginov/blob/main/docs/ARQUITETURA.md) |

Os seis PDFs bibliográficos constam nas referências e nos fichamentos; as citações indiretas deste plano seguem a fundamentação já elaborada. O plano de trabalho oficial individual e as versões executáveis de outras branches não foram disponibilizados para esta análise.

## 4. Responsabilidades

| Papel | Atividade | Limite |
| --- | --- | --- |
| Pesquisador da IC | Especificar casos, preparar massa, executar em ambiente isolado, analisar evidências e redigir relatório | Não aprovar conteúdo institucional por conta própria |
| Equipe técnica | Entregar versão instalável, apoiar fixtures e diagnóstico, corrigir defeitos e repetir testes | Não alterar corpus reservado para melhorar resultados |
| Orientadora | Revisar escopo, prioridades, protocolo, gabarito, metas e decisões de continuidade | Aprovação acadêmica não substitui autorizações aplicáveis |
| Representante da AGINOV, a designar | Validar conteúdo, fonte, vigência e canal oficial | Não presumir participação nem autorização |
| Avaliador adicional, se disponível | Julgar respostas de forma independente, revisar defeitos e divergências | Registrar conflitos e limitações de disponibilidade |

## 5. Estratégia e níveis de teste

| Nível | Técnica e ferramentas propostas | Evidência | CT principais |
| --- | --- | --- | --- |
| Documental/estático | Revisão de requisitos, modelos, links, FAQ e configuração; script Python para CSV/JSON/IDs | Checklist, versão e relatório do script | CT-RF10–12, CT-RNF07–09, CT-RNF13 |
| Unitário | unittest/Django SimpleTestCase quando adequado; matcher, normalização, decisão, sanitização, validação; clock e scores controlados | Saída da suíte e assertions | CT-RF01–05, CT-RF11, CT-RNF01, CT-RNF06–07, CT-RNF12 |
| Persistência e Admin | Django TestCase, ORM, migrations e PostgreSQL isolado; usuários fictícios e permissões | Resultado automatizado, consultas sintéticas e checklist | CT-RF04, CT-RF07–08, CT-RF11–13, CT-RNF02, CT-RNF09–10 |
| API/views | Cliente de testes Django, CSRF habilitado explicitamente, métodos, schema, erros, limites | Requisições/respostas sanitizadas e assertions | CT-RF01–06, CT-RF08, CT-RF10–11, CT-RF14, CT-RNF02 |
| Integração e sistema | Navegador local e API real; interface → serviço → ORM → PostgreSQL → resultado; falhas injetadas | Suíte integrada, capturas sem dados pessoais | CT-RF01–14, CT-RNF01–04, CT-RNF09–10, CT-RNF12 |
| Conteúdo e qualidade | Julgamento com gabarito e rubrica; inspeção de fonte/revisão; corpus reservado | Registros por pergunta, contagens e métricas | CT-RF02, CT-RF05–06, CT-RF10–11, CT-RNF06, CT-RNF09 |
| Acessibilidade e usabilidade | Teclado, foco, semântica, contraste, leitor de tela; tarefas e inspeção; SUS condicionado | Checklist e relatório, sem dados identificáveis | CT-RNF03–04, CT-RNF11 |
| Desempenho | Medição local com relógio monotônico de alta resolução e carga pequena | Dados brutos sintéticos, p95 e contexto | CT-RNF05 |
| Segurança e privacidade | Testes negativos locais, controle de acesso, escape, inspeção de logs/segredos e retenção | Assertions e checklist sem segredos | CT-RNF01–02, CT-RNF10, CT-RNF13 |
| Reprodução e regressão | Instalação limpa, migrations, carga, suíte repetida após mudança | Comandos, versões e logs sanitizados | CT-RNF07–08, CT-RNF12–13 e CT impactados |

Ferramentas são propostas, não dependências já instaladas. Priorizar o runner nativo do Django e Python; ferramentas adicionais de automação de navegador ou análise de acessibilidade são opcionais, aprovadas conforme custo. Não confundir revisão de código com execução dinâmica nem ferramenta automática de acessibilidade com auditoria completa.

### 5.1 Sequência de execução

```mermaid
flowchart TD
    A[Congelar versoes e criterios] --> B[Validar documentos e massa]
    B --> C{MVP instalavel?}
    C -->|Nao| D[Registrar bloqueio e evidencias documentais]
    C -->|Sim| E[Unitarios e persistencia]
    E --> F[API Admin e integracao]
    F --> G[Seguranca privacidade e interface]
    G --> H{Fluxos criticos passam?}
    H -->|Nao| I[Corrigir e repetir regressao]
    I --> E
    H -->|Sim| J[Avaliar corpus reservado]
    J --> K[Inspecao de usabilidade]
    K --> L{Protocolo com pessoas autorizado?}
    L -->|Sim| M[Sessoes autorizadas]
    L -->|Nao| N[Somente inspecao documentada]
    M --> O[Relatar resultados e limites]
    N --> O
    D --> O
```

Executar primeiro os testes rápidos de instalação e segurança. Não iniciar avaliação com pessoas se persistirem defeitos críticos/graves ou se faltarem autorizações. Correções depois da abertura do corpus final exigem nova versão e novo conjunto reservado para alegar avaliação independente.

## 6. Ambiente e reprodutibilidade

| Elemento | Configuração prevista / informação a registrar |
| --- | --- |
| Código | Branch, hash do commit, tag se houver, estado de alterações locais |
| Sistema | SO, CPU, RAM, arquitetura, modo de energia e recursos concorrentes relevantes |
| Aplicação | Python, Django, driver PostgreSQL, bibliotecas de correspondência e versões efetivas |
| Banco | PostgreSQL exclusivo para testes; schema, migrations, fixtures, timezone e relógio controlado |
| Navegador | Pelo menos um navegador desktop e um cenário móvel; versões, viewport, leitor de tela |
| Rede | Loopback por padrão; sem acesso a serviço pago ou dados de produção; HTTPS se exposição autorizada |
| Configuração | T, M, escala, versão do matcher, tamanho máximo, timeout, categorias, canal e política de elegibilidade |
| Privacidade | Coleta desabilitada por padrão; habilitação apenas para massa sintética isolada e protocolo definido |
| Evidências | Diretório fora de produção, acesso restrito, exportação sanitizada, retenção aprovada |

Proposta de larguras de referência: 360, 768 e 1280 pixels CSS; confirmar em P09. Registrar dados reais do ambiente, sem preencher antecipadamente versões, duração, limites ou capacidade da máquina.

Comandos ilustrativos (ajustar ao README, ao diretório do `manage.py` e às configurações de teste implementadas; não executar contra banco institucional):

```bash
git status --short
git rev-parse HEAD
python --version
python -m django --version
python -m pip freeze
python manage.py check
python manage.py showmigrations
python manage.py test --verbosity 2
```

Preparar banco de teste descartável e confirmar configurações antes do runner. Executar migrations no banco isolado conforme README e registrar a carga inicial. O comando de importação de FAQ ainda não está confirmado. Verificar que a conexão aponta para o banco correto; jamais usar credenciais reais nos registros ou incluir arquivos `.env` no Git.

## 7. Massas e desenho da avaliação

### 7.1 Base original e fixtures

A FAQ local v0.1 tem 24 itens, 13 informativos e 11 de encaminhamento, todos `draft`; nenhum possui aprovação registrada. Preservar o CSV original. Testar negativamente as 24 perguntas canônicas no banco isolado carregado apenas com rascunhos: para entrada válida e em escopo e serviço operacional, o esperado é FD05 (fallback sem emissão de conteúdo). Registrar cada ID e verificar que nenhum texto de rascunho é servido. Usar também fixtures separadas de item expirado, arquivado, categoria inativa, revisão ausente, origem inválida e retirada durante consulta.

Para testes positivos, criar registros artificiais com IDs de teste, aprovação e revisão simuladas **somente no banco isolado**, fontes/destinos controlados e indicação explícita de fixture. Não mudar estados da FAQ original; não apresentar URLs fictícias como oficiais na interface pública. O desempenho e a qualidade sobre fixtures medem comportamento técnico sob condições controladas, não qualidade factual da base real nem atendimento institucional validado. Avaliação factual da AGINOV depende de revisão institucional e lote elegível aprovado.

### 7.2 Proposta de conjuntos

| Conjunto | Composição sugerida | Finalidade |
| --- | --- | --- |
| D — Diagnóstico conhecido | 24 canônicas + 72 variações cadastradas, quando aplicável | Smoke/regressão; não mede generalização |
| A — Ajuste | 48 paráfrases adicionais (2 por intenção) + 24 negativas (ambiguidade, fora de escopo, decisão oficial) | Escolher técnica, pesos, T e M |
| R — Reservado | 72 perguntas novas em escopo (3 por intenção: paráfrases e erros/variações curtas) + 48 perguntas que exigem fallback (16 ambíguas, 16 fora de escopo, 16 de decisão individual/informação temporal não verificável) | Avaliação final, sem ajuste |
| N — Negativos técnicos | Casos parametrizados de formato, limites, dados sintéticos, segurança, expiração e indisponibilidade | Verificação de segurança e robustez; fora do corpus semântico principal |

As quantidades são propostas para um MVP e dependem de P08. Reduzir com justificativa se não houver tempo, mantendo estratificação e separação. Os 120 exemplos R são uma meta, ainda não coletados, não constituem amostra representativa das demandas reais. Para uma avaliação factual com lote aprovado inferior a 24 itens, redimensionar antes do congelamento, explicitar quais intenções estão cobertas e não substituir lacunas por aprovação fictícia. Se não houver conteúdo aprovado, limitar conclusões à avaliação técnica com fixtures e ao teste de bloqueio do CSV real. Não misturar resultados de ambas as massas.

Gerar perguntas de ajuste e reserva em arquivos separados; preferir autoria/revisão independente da reserva, quando possível. Proibir duplicatas exatas/normalizadas entre D, A e R e revisar similaridade semântica para evitar vazamento de paráfrases. O corpus R não integra a FAQ, não é usado para calibração e permanece inacessível ao desenvolvimento até congelamento; preferir controle pelo avaliador. Registrar hash, versão, método de seleção, estratos e critérios de exclusão. Após avaliar R, correções podem usar os erros como diagnóstico, mas uma nova avaliação independente exige R2 não utilizado. Não selecionar apenas casos fáceis ou excluir erros após observar resultados.

### 7.3 Gabarito e julgamento

Cada registro deverá conter: `eval_id`, conjunto, categoria, tipo de entrada, pergunta sintética, intenção/FAQ esperada (ou fixture), `expected_outcome`, motivo esperado, fonte esperada, referência da rubrica e notas. A classificação esperada é feita antes de executar, com revisão da orientadora/avaliador; um item informativo ou de encaminhamento aprovado e adequado recebe `response`, enquanto pergunta ambígua, fora do escopo ou que exige decisão oficial recebe `fallback`. Registrar separadamente `invalid_input`, `privacy_reformulation` e `technical_error`; não rotular essas condições como fallback semântico.

Rubrica binária proposta para uma resposta adequada: (1) atende à intenção sem contradição ou omissão material; (2) recupera o conteúdo elegível cadastrado, sem invenção; (3) está clara e respeita limites administrativos; (4) fonte/revisão são válidas e o encaminhamento é seguro quando pertinente. Todos os critérios aplicáveis devem ser satisfeitos. Um encaminhamento previsto por item elegível (FD10) é resposta, não fallback. Um fallback esperado deve explicar a limitação e cumprir a política de canal, quando validado; classificar o acionamento semântico para precisão/cobertura e registrar a qualidade do texto/canal separadamente nos testes críticos. Sem resposta elegível, não forçar emissão.

Idealmente dois julgadores avaliam independentemente, com divergências resolvidas e documentadas por consenso ou terceiro revisor. Se houver apenas um, relatar possível viés e solicitar revisão de amostra; não inventar concordância entre avaliadores. Manter gabarito e resultados observados separados.

## 8. Métricas, metas e análise

As nove metas são as de REQUISITOS.md §8 e PLANEJAMENTO.md §9. São hipóteses de engenharia, não valores medidos ou normativos. Aprovar antes de executar. Os vínculos e convenções adicionais abaixo são propostas operacionais.

No corpus semântico R, registrar desfechos mutuamente exclusivos `response`, `fallback`, `technical_error`, `invalid_input` e `privacy_reformulation`; todos permanecem no registro. Denote A = respostas julgadas adequadas; Rsp = respostas emitidas (inclusive indevidas); E = perguntas cujo gabarito exige resposta em escopo; F = fallbacks acionados; Ef = perguntas cujo gabarito exige fallback; VF = fallbacks esperados efetivamente acionados. Erro técnico em uma pergunta de R não é sucesso e não deve desaparecer: permanece no denominador de cobertura aplicável. Entradas inválidas inesperadas também permanecem e são investigadas. Testes técnicos N são relatados separadamente.

| Indicador | Fórmula/procedimento | Meta preliminar | CT |
| --- | --- | --- | --- |
| Adequação | 100 × A / Rsp | ≥ 80% | CT-RNF06, CT-RF02 |
| Cobertura segura | 100 × respostas adequadas em E / E | ≥ 70% | CT-RNF06, CT-RF02 |
| Precisão do fallback | 100 × VF / F | ≥ 90% | CT-RNF06, CT-RF05 |
| Cobertura do fallback | 100 × VF / Ef | ≥ 90% | CT-RNF06, CT-RF05 |
| Fluxos críticos | 100 × cenários críticos aprovados / total crítico previsto | 100% | CT marcados críticos no catálogo |
| Rastreabilidade | 100 × itens ativos com origem e revisão válidas / itens ativos | 100% | CT-RNF09, CT-RF10, CT-RF11 |
| Desempenho | p95 do processamento local, excluindo rede | ≤ 1 s | CT-RNF05 |
| Usabilidade | Média das pontuações SUS válidas, se protocolo aprovado | ≥ 68 (escala 0–100, não porcentagem) | CT-RNF11 |
| Acessibilidade | Quantidade de defeitos críticos abertos nos fluxos essenciais | 0 | CT-RNF03 |

Denominador zero → N/A com contagens; N/A não é aprovação. Ex.: base sem itens ativos não demonstra 100% de rastreabilidade. Reportar contagens absolutas, percentual, versão, população de teste e estratos. Não arredondar para decidir aprovação: comparar valor não arredondado com a meta e exibir duas casas quando útil. Se houver itens elegíveis, verificar rastreabilidade de todos, não só uma amostra.

Métricas auxiliares sem meta predefinida: distribuição dos motivos de fallback, erros técnicos, entradas inválidas, respostas inseguras, tempo mediano, feedback útil/feedback válido (informar taxa de resposta), sucesso por tarefa de usabilidade e aprovação por requisito. Manter motivo original do fallback mesmo com `channel_unavailable` ou `recording_error`. Reportar matriz esperada × observada com contagens, incluindo respostas inadequadas e erros técnicos. Não extrapolar taxa de satisfação de fixtures para público real.

**Exemplo exclusivamente ilustrativo:** 72 perguntas em escopo, 48 que exigem fallback; 65 respostas emitidas, 60 adequadas (todas em escopo), 52 fallbacks acionados dos quais 45 esperados, e 3 erros técnicos. Adequação 60/65 = 92,31%; cobertura segura 60/72 = 83,33%; precisão do fallback 45/52 = 86,54%; cobertura do fallback 45/48 = 93,75%. Nesse exemplo a precisão não atende à meta de 90%, mesmo com adequação elevada. Nenhum desses números é resultado da IC.

### 8.1 Protocolo de desempenho

Proposta: medir a função de consulta do serviço (validação/normalização, recuperação local no PostgreSQL, matcher, decisão e checagem final) com relógio monotônico, excluindo transporte HTTP, renderização, feedback e chamadas externas. Documentar fronteira exata de medição. Em base estável, realizar 10 aquecimentos descartados e 3 rodadas sequenciais de 100 consultas sintéticas de composição fixa, registrando cada duração, resultado e erros. Medir separadamente eventual teste ponta a ponta e não compará-lo diretamente à meta local. Para cada rodada e conjunto agregado, ordenar n tempos válidos, calcular p95 por posição ceil(0,95 × n) na ordenação de base 1 e registrar mediana, n e erros/timeout; não descartar falhas silenciosamente. Se houver erro técnico/timeout, reportar duração observada e bloqueio da conclusão de desempenho até investigação. Se massa ou método mudar, identificar a versão. Carga concorrente e ensaios de volume são opcionais, limitados à máquina local; não há promessa de capacidade de produção.

## 9. Acessibilidade e usabilidade

Na inspeção técnica, executar navegação por teclado (Tab, Shift+Tab, Enter e acionamento apropriado), foco visível e ordem, leitura por tecnologia assistiva, nome dos controles, contraste e estados de carregamento, resposta e erro, incluindo viewports de referência. Ferramentas automáticas são apoio; registrar inspeção manual. CT-RNF03 e CT-RNF04 são obrigatórios; não dependem de recrutamento de usuários.

Para RNF11, se não houver autorização para pessoas, realizar inspeção por pesquisador com roteiro de tarefas e checklist de clareza, consistência, prevenção/recuperação de erros e compreensão de limites. Isso não constitui estudo com usuários nem SUS. Se houver autorização, proposta de piloto exploratório com 5–8 voluntários adultos, sem representatividade estatística, amostra e recrutamento aprovados pela orientadora e instâncias aplicáveis. Não iniciar coleta antes da autorização e de instruções/termos pertinentes.

| Tarefa proposta | Evidência |
| --- | --- |
| T1 — Reconhecer finalidade e limites do chatbot | Compreensão da orientação informacional e não substituição do atendimento oficial |
| T2 — Encontrar categoria e enviar pergunta em fixture | Conclusão, erros e necessidade de ajuda |
| T3 — Identificar fonte e revisão | Localização correta da referência |
| T4 — Obter orientação quando não há resposta segura | Reconhecimento do fallback e do próximo passo |
| T5 — Enviar feedback ou prosseguir sem avaliar | Autonomia e facilidade |
| T6 — Recuperar-se de erro ou reformular pergunta | Compreensão da mensagem e recuperação |

Definir sucesso (independente, com ajuda, não concluída), tempo de tarefa quando aprovado, dificuldades e observações sem identificadores. Não coletar dados de perfil desnecessários nem gravar sessões por padrão. Usar códigos não diretamente identificadores, proteger registros e divulgar somente agregados. Se aprovado o SUS, usar versão validada em português com instruções e pontuação padronizadas (10 itens em escala de 1–5, contribuições alternadas item ímpar menos 1 e 5 menos item par; soma × 2,5). Registrar n, média e dispersão, sem tratar ausência de respostas como pontuação zero; a referência do instrumento e política de dados faltantes devem ser aprovadas antes. Meta 68 vem do planejamento, não é prova universal de aceitabilidade.

## 10. Segurança, privacidade e exceções

Executar somente em ambiente próprio e isolado, com dados fictícios. Priorizar validação de método/formato/tamanho (limites P05), rejeição de conteúdo inválido antes da busca, escape de HTML/JS, requisições sem CSRF quando aplicável (cliente Django com enforcement habilitado), permissões no Admin e indisponibilidade do serviço. Usar textos marcadores fictícios para testar dados pessoais e scripts inofensivos de teste; não usar informações reais nem atacar serviços externos. Inspecionar banco, logs de aplicação, logs de servidor e erros; verificar ausência de texto bruto/normalizado, IP e identificadores pessoais nos registros de interação. Não presumir detecção perfeita de dados pessoais; minimização permanece obrigatória mesmo se detector falhar.

Testar retenção com relógio controlado e prazo sintético aprovado para o ambiente, exclusão de registros vencidos e acesso negado a não autorizados; não fixar prazo institucional inexistente. Testar registro desativado e habilitado com eventos mínimos sintéticos, falha isolada de gravação e preservação da orientação segura. Verificar ausência de segredos no repositório e configuração local, sem reproduzir eventuais segredos em evidências. Retirar item durante consulta em cenário controlado e verificar proteção contra emissão indevida. Falha de infraestrutura é erro técnico, não fallback semântico.

## 11. Critérios de entrada, suspensão, saída e liberação

### Entrada

Para verificação documental: cópias identificadas e critérios disponíveis. Para testes de software: commit instalado, banco isolado, migrations/fixtures, critérios esperados e execução reproduzível. Para avaliação reservada: gabarito, ambiente, metas, técnica, limiares, corpus e versão congelados; critérios aprovados e fluxos críticos verificados. Para avaliação com pessoas: autorizações institucionais e éticas aplicáveis, protocolo, instrumentos, tratamento de dados e versão estável.

### Suspensão

Interromper execução afetada por vazamento de dado, segredo, resposta institucional não autorizada, alteração do corpus reservado, ambiente incorreto, falha que invalide a observação ou risco a participante. Registrar incidente com evidência mínima, bloquear acesso quando pertinente, comunicar equipe/orientadora e retomar somente após correção, revisão e novo registro de versão. Teste bloqueado não é aprovado.

### Saída técnica e científica (proposta)

- Definir antes da execução os cenários críticos: todos os cenários que verificam os 22 requisitos Must, inclusive segurança, elegibilidade, fallback, fontes, acessibilidade e reprodução. Não equiparar 22 âncoras a 22 cenários; cada âncora pode ter várias parametrizações. Se um cenário Should também afetar segurança, classificá-lo crítico e registrar justificativa.
- 100% dos cenários críticos previstos aprovados; nenhum defeito crítico ou grave aberto que comprometa segurança, privacidade, fonte, resultado ou uso essencial; todos os Must demonstrados. Itens Should não executados ou abaixo da meta são limitações, não aprovações tácitas.
- Para cada indicador: reportar valor, contagens, meta, decisão e limitação. Se meta não atingida, concluir avaliação científica com resultado desfavorável ou inconclusivo; não declarar MVP aprovado como se tivesse passado.
- Documentação, registros, regressão e pendências revisados pela orientadora. O relatório parcial pode ser entregue sem MVP integrado, desde que descreva a situação real.
- Liberação institucional é uma decisão separada: exige conteúdo e canal validados, autorizações, privacidade/segurança e responsabilidades aprovadas. Nenhum teste sintético substitui isso. Sem canal aprovado (FD11), não liberar atendimento institucional.

## 12. Rastreabilidade e priorização dos testes

A tabela abaixo é derivada da matriz principal de RASTREABILIDADE.md e preserva as 27 âncoras CT, OBJ, UC e FC/dependências. Os cenários de origem S e CF são aliases a preservar, não somas de casos independentes; quatro cenários complementares S01 já foram propostos na matriz (§7.3). Criticidade por âncora é proposta deste plano. O catálogo CASOS_TESTE.md detalhará entradas, pré-condições, passos, resultados, evidências e decomposição dos cenários.

| CT | Requisito | Prioridade / criticidade proposta | OBJ | UC | FC/dependência | Cenários de origem S e CF |
| --- | --- | --- | --- | --- | --- | --- |
| CT-RF01 | RF01 — Enviar pergunta | Must / crítica | OBJ01, OBJ03, OBJ04, OBJ06 | UC03 | FC03 | CT-RF01/S01; CF03 |
| CT-RF02 | RF02 — Recuperar resposta revisada | Must / crítica | OBJ01, OBJ02, OBJ03, OBJ04, OBJ06 | UC03, UC04 | FC04, FC05 | CT-RF02/S01; CF06, CF08, CF10, CF11 |
| CT-RF03 | RF03 — Consultar categorias | Must / crítica | OBJ01, OBJ02, OBJ03, OBJ04, OBJ06 | UC02 | FC02 | CT-RF03/S01; CF02, CF22 |
| CT-RF04 | RF04 — Registrar demanda não atendida | Must / crítica | OBJ01, OBJ03, OBJ04, OBJ05, OBJ06 | UC05 | FC06, FC08 | CT-RF04/S01; CF16, CF17 |
| CT-RF05 | RF05 — Aplicar fallback | Must / crítica | OBJ01, OBJ03, OBJ04, OBJ05, OBJ06 | UC04, UC05 | FC04, FC06 | CT-RF05/S01, CT-RF05/S02; CF05, CF07, CF09, CF13, CF22 |
| CT-RF06 | RF06 — Encaminhar ao canal oficial | Must / crítica | OBJ01, OBJ03, OBJ04, OBJ05, OBJ06 | UC05, UC06, UC11 | FC07, FC10 | CT-RF06/S01, CT-RF06/S02, CT-RF06/S03; CF13, CF14, CF15 |
| CT-RF07 | RF07 — Administrar conhecimento | Must / crítica | OBJ01, OBJ02, OBJ04, OBJ06 | UC08, UC09 | Dependência de manutenção e revisão da base | CT-RF07/S01; — |
| CT-RF08 | RF08 — Avaliar utilidade | Should / complementar | OBJ01, OBJ03, OBJ04, OBJ05, OBJ06 | UC07 | FC09 | CT-RF08/S01; CF19 |
| CT-RF09 | RF09 — Apresentar saudação e limites | Must / crítica | OBJ01, OBJ03, OBJ04, OBJ06 | UC01 | FC01 | CT-RF09/S01; CF01 |
| CT-RF10 | RF10 — Exibir origem da resposta | Must / crítica | OBJ01, OBJ02, OBJ03, OBJ04, OBJ06 | UC03, UC04, UC06, UC09 | FC04, FC05, FC07; revisão da base | CT-RF10/S01; CF06, CF14 |
| CT-RF11 | RF11 — Controlar elegibilidade de conteúdo | Must / crítica | OBJ01, OBJ02, OBJ04, OBJ06 | UC03, UC04, UC09 | FC04, FC05; revisão da base | CT-RF11/S01, CT-RF11/S02; CF05, CF12, CF23 |
| CT-RF12 | RF12 — Validar qualidade cadastral | Should / complementar | OBJ01, OBJ02, OBJ04, OBJ06 | UC08, UC09 | Dependência de qualidade cadastral | CT-RF12/S01; — |
| CT-RF13 | RF13 — Disponibilizar métricas agregadas | Should / complementar | OBJ01, OBJ04, OBJ05, OBJ06 | UC10 | Avaliação agregada de resultados e eventos | CT-RF13/S01; — |
| CT-RF14 | RF14 — Comunicar falhas técnicas | Must / crítica | OBJ01, OBJ03, OBJ04, OBJ06 | UC11 | FC10 | CT-RF14/S01; CF17, CF18 |
| CT-RNF01 | RNF01 — Privacidade e minimização | Must / crítica | OBJ01, OBJ05, OBJ06 | UC01, UC03, UC05, UC06, UC07, UC10, UC11 | FC01, FC03, FC07–FC10; agregação protegida | CT-RNF01/S01; CF04, CF16, CF19 |
| CT-RNF02 | RNF02 — Segurança da interface e API | Must / crítica | OBJ01, OBJ04, OBJ05, OBJ06 | UC02, UC03, UC07, UC08, UC09, UC11 | FC02, FC03, FC09, FC10; permissões administrativas | —; CF03 |
| CT-RNF03 | RNF03 — Acessibilidade | Must / crítica | OBJ01, OBJ03, OBJ05, OBJ06 | UC01, UC02, UC03, UC05, UC06, UC07, UC11 | FC01–FC03, FC05–FC07, FC09, FC10 | —; CF01, CF21 |
| CT-RNF04 | RNF04 — Responsividade e clareza | Must / crítica | OBJ01, OBJ03, OBJ05, OBJ06 | UC01, UC02, UC03, UC07, UC11 | Interface: abertura, consulta, carregamento, erro e feedback | —; CF21 |
| CT-RNF05 | RNF05 — Desempenho local | Should / complementar | OBJ01, OBJ05, OBJ06 | UC03, UC10 | FC04; medição no protocolo | —; CF24 |
| CT-RNF06 | RNF06 — Qualidade e segurança das respostas | Must / crítica | OBJ01, OBJ05, OBJ06 | UC03, UC04, UC05, UC06, UC09, UC10 | FC04–FC07; avaliação reservada e revisão | —; CF24 |
| CT-RNF07 | RNF07 — Manutenibilidade | Must / crítica | OBJ01, OBJ04, OBJ06 | UC04, UC08, UC11 | FC04, FC10; separação de serviços e persistência | CT-RNF07/S01 (proposta); — |
| CT-RNF08 | RNF08 — Reprodutibilidade | Must / crítica | OBJ01, OBJ04, OBJ06 | Transversal — UC01–UC11 | Transversal: instalação e reprodução local | CT-RNF08/S01 (proposta); — |
| CT-RNF09 | RNF09 — Integridade e rastreabilidade | Must / crítica | OBJ01, OBJ02, OBJ05, OBJ06 | UC02, UC03, UC04, UC05, UC06, UC08, UC09, UC10 | FC02–FC08; integridade e versão da base | —; CF12, CF23 |
| CT-RNF10 | RNF10 — Retenção e controle de acesso | Must / crítica | OBJ01, OBJ05, OBJ06 | UC05, UC07, UC10 | FC08, FC09; retenção e acesso | CT-RNF10/S01; CF16 |
| CT-RNF11 | RNF11 — Usabilidade | Should / complementar | OBJ01, OBJ05, OBJ06 | UC10 | Avaliação de tarefas e compreensão do fluxo | CT-RNF11/S01 (proposta); — |
| CT-RNF12 | RNF12 — Determinismo e explicabilidade | Must / crítica | OBJ01, OBJ04, OBJ05, OBJ06 | UC03, UC04, UC05, UC10 | FC04, FC06, FC08; decisão reproduzível | CT-RNF12/S01; CF08, CF09, CF10, CF11, CF20 |
| CT-RNF13 | RNF13 — Configuração segura | Must / crítica | OBJ01, OBJ04, OBJ06 | UC08, UC11 | Transversal: configuração segura e ambiente local | CT-RNF13/S01 (proposta); — |

### 12.1 Critérios de aceitação por âncora

Critérios da especificação local (REQUISITOS.md, §§4–5), preservados como oráculos mínimos; detalhar as condições em testes separados no catálogo. Todos estão planejados/não executados.

| CT | Critério de aceitação de origem |
| --- | --- |
| CT-RF01 | Com pergunta válida, acionar o serviço e apresentar resposta ou fallback; entrada vazia ou acima do limite não inicia busca. |
| CT-RF02 | Com item aprovado, vigente e correspondência suficiente e inequívoca, retornar o conteúdo cadastrado; não gerar texto livre. |
| CT-RF03 | Categorias ativas aparecem; inativas não aparecem; é possível perguntar sem selecionar categoria. |
| CT-RF04 | Em fallback controlado, registrar motivo, categoria quando disponível e faixa de pontuação quando aplicável; não persistir texto bruto nem identificadores pessoais. |
| CT-RF05 | Com cada condição de incerteza simulada, não apresentar resposta afirmativa; indicar limitação e encaminhamento. |
| CT-RF06 | Em fallback, mostrar referência ao canal configurado e validado; nenhum endereço fictício pode ser apresentado como oficial. |
| CT-RF07 | Conta com permissão consegue cadastrar e alterar um item; conta sem permissão não consegue; mudança aprovada é refletida na consulta sem editar código. |
| CT-RF08 | Registrar escolha válida associada ao resultado ou item quando aplicável; não exigir avaliação para continuar. |
| CT-RF09 | Na abertura, exibir saudação, finalidade, limites e aviso para não enviar dados pessoais. |
| CT-RF10 | Ao responder, apresentar título e referência consultável da fonte, com data de revisão; itens sem origem válida não são elegíveis. |
| CT-RF11 | Ao consultar itens equivalentes em estados distintos, excluir rascunho, expirado e arquivado; bloquear aprovação sem campos essenciais. |
| CT-RF12 | Com cadastro incompleto ou duplicado em cenário controlado, apresentar erro ou aviso conforme regra definida, sem promover item inválido. |
| CT-RF13 | Com eventos sintéticos conhecidos, obter totais coerentes e sem dados de identificação; exportação pode ser por comando ou relatório simples. |
| CT-RF14 | Simular indisponibilidade da base ou falha do endpoint; mostrar erro controlado e orientação segura, sem rastreamento interno. |
| CT-RNF01 | Inspecionar banco e logs após entradas sintéticas com dados pessoais; verificar ausência de texto bruto, IP e identificadores de perfil nos registros de interação. |
| CT-RNF02 | Requisição inválida/sem CSRF é rejeitada quando aplicável; script de teste não executa; acesso não autorizado é negado. |
| CT-RNF03 | Inspecionar navegação, contraste e leitura de estados com leitor de tela; nenhum defeito crítico permanece aberto na versão avaliada. |
| CT-RNF04 | Inspecionar larguras de referência a definir; não haver sobreposição ou perda de controles essenciais. |
| CT-RNF05 | Calcular p95 em conjunto controlado; meta preliminar do planejamento: até 1 s, sujeita a aprovação. |
| CT-RNF06 | Executar conjunto reservado, computar indicadores da seção 8 e comparar com metas preliminares aprovadas; relatar desvios. |
| CT-RNF07 | Inspecionar dependências e executar testes isolados da política de decisão; conferir migrations no controle de versão. |
| CT-RNF08 | Em ambiente limpo, seguir README, executar migrations e iniciar aplicação com PostgreSQL de teste, sem serviço pago. |
| CT-RNF09 | Testar constraints e conferir que cada item elegível possui fonte e revisão válidas; identificar versão avaliada. |
| CT-RNF10 | Em banco sintético, comprovar exclusão de eventos vencidos e ausência de acesso público; conferir configuração de retenção. |
| CT-RNF11 | Registrar resultados e limitações; se SUS e amostra forem aprovados, comparar com meta preliminar 68, sem tratar inspeção como SUS. |
| CT-RNF12 | Repetir cenário com fixtures fixas e verificar mesmo item ou motivo de fallback; alterar limiar de modo controlado e verificar efeito. |
| CT-RNF13 | Inspecionar repositório e configurações; verificar ausência de credenciais; se houver ambiente autorizado em rede, verificar HTTPS e checklist de implantação. |

### 12.2 Regras de negócio

Vínculos CT derivados de RASTREABILIDADE.md §4. A aprovação de uma âncora não demonstra automaticamente todos os aspectos de uma RN; o catálogo deve verificar as condições separadamente.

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

### 12.3 Decisões, FAQ e objetivos

Os 12 FD e os 24 CF possuem vínculo CT na matriz de origem (§§5.1 e 7.2); reutilizar seus IDs sem renumeração. Priorizar: FD01–02 (entrada/privacidade), FD03–08 (escopo, falha, ausência, confiança, ambiguidade e retirada), FD09–10 (respostas condicionadas), FD11–12 (canal e registro). Para P04, testar fronteiras de T e M (abaixo, igual, acima), empate com M=0, um candidato, múltiplas variações de um FAQ, pontuação inválida e filtro estrito sem relaxamento silencioso. As comparações inclusivas são propostas anteriores do fluxo, sujeitas à ratificação; valores numéricos de T/M não definidos.

A parametrização abaixo usa os IDs da FAQ local. Todos os itens têm CT-RF11 e CT-RF05 para bloqueio de rascunhos; CT-RF02, CT-RF10 e CT-RNF09 para comportamento positivo com fixture isolada; acrescentar CT-RF06 quando `answer_type=encaminhamento`. As fontes FI vinculadas permanecem no inventário e em RASTREABILIDADE.md §6. Não utilizar fonte classe X; classe E somente como encaminhamento. Os resultados de cada item devem registrar versão, fixture, estado e referência, não forjar revisão da AGINOV.

| FAQ | Intenção | Categoria | Tipo | Fonte primária | Bloqueio | Positivo condicionado |
| --- | --- | --- | --- | --- | --- | --- |
| FAQ-01 | Q01 | institucional | informacao | FI02 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-02 | Q02 | institucional | informacao | FI01 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-03 | Q03 | institucional | informacao | FI01 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-04 | Q04 | institucional | informacao | FI02 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-05 | Q05 | atendimento | encaminhamento | FI03 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |
| FAQ-06 | Q06 | propriedade_intelectual | informacao | FI05 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-07 | Q07 | propriedade_intelectual | informacao | FI05 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-08 | Q08 | propriedade_intelectual | informacao | FI06 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-09 | Q09 | propriedade_intelectual | informacao | FI06 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-10 | Q10 | propriedade_intelectual | informacao | FI07 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-11 | Q11 | propriedade_intelectual | informacao | FI08 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-12 | Q12 | documentos | encaminhamento | FI09 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |
| FAQ-13 | Q13 | documentos | encaminhamento | FI09 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |
| FAQ-14 | Q14 | documentos | encaminhamento | FI09 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |
| FAQ-15 | Q15 | documentos | encaminhamento | FI09 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |
| FAQ-16 | Q16 | tecnologia | encaminhamento | FI10 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |
| FAQ-17 | Q17 | tecnologia | encaminhamento | FI11 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |
| FAQ-18 | Q18 | tecnologia | encaminhamento | FI10 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |
| FAQ-19 | Q19 | servicos | informacao | FI13 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-20 | Q20 | servicos | encaminhamento | FI13 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |
| FAQ-21 | Q21 | parcerias | encaminhamento | FI14 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |
| FAQ-22 | Q22 | empreendedorismo | informacao | FI04 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-23 | Q23 | empreendedorismo | informacao | FI16 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09 |
| FAQ-24 | Q24 | editais | encaminhamento | FI17 | CT-RF11, CT-RF05 | CT-RF02, CT-RF10, CT-RNF09, CT-RF06 |

| Objetivo operacional da matriz | Evidência prevista de avaliação |
| --- | --- |
| OBJ01 — Levantar requisitos | Revisão de critérios e validação documentada dos requisitos |
| OBJ02 — Organizar conhecimento | Integridade do CSV, validação de fontes e estados, CT-RF02/10/11 e CT-RNF09 |
| OBJ03 — Modelar conversação | Verificação de UC/FC/FD, testes de jornadas e exceções |
| OBJ04 — Apoiar implementação | Suítes unitárias/integradas, reprodução da instalação, revisão de código |
| OBJ05 — Avaliar comportamento | Corpus reservado, indicadores, segurança, acessibilidade e usabilidade |
| OBJ06 — Documentar limites | Registro de execução, defeitos, ameaças à validade e relatório |

OBJ01–06 são operacionalizações propostas na matriz, não transcrição confirmada do plano oficial.

## 13. Evidências, defeitos e controle de mudanças

Organização proposta (adaptar ao repositório e manter massas reservadas e qualquer evidência restrita fora de área pública):

```text
docs/
  PLANO_TESTES.md
  CASOS_TESTE.md
  RELATORIO_TESTES.md              # futuro
backend/
  .../tests/                       # conforme arquitetura implementada
data/
  FAQ.csv
tests/fixtures/                    # apenas sintéticas, localização a validar
```

Manter o corpus R sob controle do avaliador até a execução e evidências restritas em armazenamento institucional autorizado. Publicar no Git somente scripts, casos sintéticos permitidos e agregados revisados. Nunca versionar banco, dados reais, tokens, segredos ou capturas identificáveis.

### 13.1 Registro de execução

| Campo | Preenchimento futuro |
| --- | --- |
| ID da execução / CT / cenário | Identificador único; aliases S/CF quando aplicável |
| Versão e ambiente | Commit, hash FAQ/fixture, configuração, dependências |
| Data e executor | Data real e responsável autorizado |
| Pré-condições e entrada | Identificadores de dados sintéticos; referência ao caso |
| Resultado esperado / observado | Comparação objetiva; sem texto pessoal |
| Estado | Planejado, aprovado, reprovado, bloqueado, não executado ou N/A justificado |
| Evidência / defeito | Caminho controlado, log sanitizado, captura ou ID do defeito |
| Reexecução | Nova execução vinculada; preservar a anterior |

Planejado = sem execução iniciada; aprovado = resultado observado satisfaz todos os critérios; reprovado = divergência confirmada; bloqueado = impedimento registrado; não executado = planejado mas não realizado no ciclo; N/A = inaplicabilidade justificada e aprovada. Estados sem execução não contam como aprovação. Para aprovação de requisito, todos os cenários aplicáveis definidos para ele devem passar; ausência de evidência não basta.

### 13.2 Registro de defeito e severidade proposta

Campos: `DEF-xxx`, CT/cenário, versão, descrição, passos de reprodução sintéticos, esperado/observado, severidade, prioridade, responsável, situação, correção e referência de reteste.

| Severidade | Exemplo | Tratamento |
| --- | --- | --- |
| S1 — Crítica | Vazamento de dado/segredo; resposta de rascunho; bypass de autorização; decisão oficial inventada; fluxo essencial inacessível | Suspender execução afetada e bloquear liberação |
| S2 — Grave | Fallback incorreto de alto impacto, fonte inválida apresentada, falha persistente da consulta ou impossibilidade de reproduzir fluxo essencial | Corrigir antes de aprovar versão |
| S3 — Moderada | Problema localizado de interface ou funcionalidade não essencial, com alternativa segura | Priorizar por impacto e registrar |
| S4 — Baixa | Ajuste cosmético sem impedir compreensão ou operação | Registrar para refinamento |

A severidade depende do efeito real, não apenas do CT. A prioridade de correção considera risco e prazo. Fluxo de defeitos: aberto → triado → corrigido → retestado → fechado ou reaberto. Não apagar falhas antigas. Após mudança de requisito, conteúdo, matcher, política ou dependência, revisar rastreabilidade, selecionar regressão afetada e congelar nova versão; se mudar decisão após examinar R, usar novo conjunto reservado para avaliação independente.

## 14. Cronograma proporcional à IC

| Período proposto | Entrega | Dependência |
| --- | --- | --- |
| 02–06/12 | Revisar plano, critérios e CASOS_TESTE.md; completar quatro lacunas | Revisão acadêmica e artefatos atuais |
| 07–13/12 | Preparar massas, gabarito, checklist e registro de execução; revisar fontes/canais | P01–P09; sem declarar aprovação fictícia |
| 14–20/12 | Executar verificações documentais e, se houver incremento instalável, unitários/integração prioritários | Código, banco e ambiente isolado |
| 21–23/12 | Consolidar relatório parcial com evidências reais e impedimentos | Registros disponíveis |
| 24–31/12 | Reserva para revisão/correções e preparação de continuidade | Disponibilidade da equipe/orientadora |
| Janeiro de 2027 | Se MVP disponível, regressão, corpus reservado, inspeção de interface e avaliação autorizada; relatório final | MVP integrado e protocolo aprovado |

Datas são propostas para organizar entregas antes do recesso, não calendário institucional confirmado. Se o protótipo não estiver disponível, priorizar plano, catálogo, gabarito, scripts/checklists e relatório documental; registrar testes bloqueados, sem fabricar resultados.

## 15. Pendências e ameaças à validade

| Pendência | Impacto na avaliação |
| --- | --- |
| P01–P03: demandas, canal, política de conteúdo | Bloqueiam avaliação factual e liberação institucional |
| P04–P05: técnica, T/M, limites/timeout | Bloqueiam testes de fronteira definitivos e avaliação reservada |
| P06–P07: retenção, registros, feedback/token | Bloqueiam coleta real e critérios finais desses fluxos |
| P08: protocolo, gabarito, metas, participantes | Bloqueia avaliação final e qualquer sessão com pessoas sem autorização |
| P09: versões, ambiente, acessibilidade | Necessário para execução reproduzível e critérios de interface |
| P10: calendário, prioridades, escopo | Necessário para alinhar entregas com plano oficial da IC |

Ameaças: viés de construção (perguntas próximas da FAQ) → separar ajuste/reserva e estratificar; viés de julgamento → rubrica prévia e revisão independente quando possível; validade externa limitada (dados sintéticos e amostra pequena) → não extrapolar para uso real; instabilidade de conteúdo → congelar versão e registrar vigência; ambiente local → não inferir capacidade de produção; detecção de dados pessoais imperfeita → minimizar persistência independentemente da detecção; indisponibilidade do MVP → separar evidência documental de execução. Não alegar conformidade integral com LGPD ou acessibilidade a partir de checklist limitado.

## 16. Síntese para o relatório parcial

Foi elaborado um plano preliminar de testes para o protótipo do chatbot AGINOV/UNEMAT, fundamentado em engenharia de software e Design Science Research. O documento organiza a estratégia de verificação e avaliação, define condições de execução, propõe massas de teste independentes, operacionaliza nove indicadores previstos no planejamento e estabelece critérios de aceitação, suspensão, registro de evidências e tratamento de defeitos. Foram preservadas as 27 âncoras de teste associadas aos requisitos, com complementação dos cenários de manutenibilidade, reprodutibilidade, usabilidade e configuração segura. A avaliação com dados reais ou pessoas permanece condicionada às autorizações aplicáveis. O resultado desta atividade é documental; não há evidência de execução dos testes do software nesta entrega.

## 17. Referências

ADAMOPOULOU, Eleni; MOUSSIADES, Lefteris. An overview of chatbot technology. In: MAGLOGIANNIS, I. et al. (ed.). *Artificial intelligence applications and innovations*. Cham: Springer, 2020. p. 373–383. DOI: https://doi.org/10.1007/978-3-030-49186-4_31.

BRASIL. *Lei nº 13.709, de 14 de agosto de 2018*. Lei Geral de Proteção de Dados Pessoais (LGPD). Brasília, DF: Presidência da República, 2018. Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm. Cópia do texto compilado disponibilizada com data de 24 jun. 2026.

CALDARINI, Guendalina; JAF, Sardar; MCGARRY, Kenneth. A literature survey of recent advances in chatbots. *Information*, [s. l.], v. 13, n. 1, art. 41, 2022. DOI: https://doi.org/10.3390/info13010041.

HEVNER, Alan R.; MARCH, Salvatore T.; PARK, Jinsoo; RAM, Sudha. Design science in information systems research. *MIS Quarterly*, [s. l.], v. 28, n. 1, p. 75–105, 2004.

PEFFERS, Ken; TUUNANEN, Tuure; ROTHENBERGER, Marcus A.; CHATTERJEE, Samir. A design science research methodology for information systems research. *Journal of Management Information Systems*, [s. l.], v. 24, n. 3, p. 45–77, 2008. DOI: https://doi.org/10.2753/MIS0742-1222240302.

SOMMERVILLE, Ian. *Software engineering*. 10. ed. global. Harlow: Pearson Education, 2016.

## 18. Histórico e próximos passos

| Versão | Data | Alteração | Estado |
| --- | --- | --- | --- |
| 0.1 | 02/12/2026 | Plano preliminar com estratégia, métricas, protocolo, rastreabilidade e critérios de liberação | Em revisão |

Próxima entrega: `CASOS_TESTE.md`, decompondo as 27 âncoras em cenários executáveis, incluindo os aliases S/CF e os quatro complementos. Ratificar prioridades, quantidade de perguntas, amostra, parâmetros, política de dados e ambiente. Os diagramas, exemplos, comandos e protocolos não foram executados nesta atividade; o arquivo não foi publicado diretamente no GitHub.
