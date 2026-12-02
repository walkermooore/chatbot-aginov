# Núcleo experimental do chatbot AGINOV — v0.1

**Escopo:** contribuição incremental candidata ao subprojeto Gestão de Configuração, Backend e Implementação. Não é implantação oficial nem backend Django completo.

## Objetivo

Implementar uma fatia funcional do núcleo Python independente de framework, previsto na arquitetura de referência: leitura do CSV, normalização, consulta exata, elegibilidade, tratamento de empate, fallback e erro controlado. O código não altera a FAQ nem registra as perguntas em disco. A interface de demonstração é por terminal. Não contém dependências de terceiros; Python 3.10+ (execução verificada com Python 3.13.5).

## Instalação e execução

Copie `backend/nucleo_ic/` para o diretório `backend/` do repositório, sem sobrescrever outros módulos. Mantenha o `data/FAQ.csv` original. Abra o terminal na raiz do repositório:

```bash
cd backend
python -m nucleo_ic --faq ../data/FAQ.csv
```

No Windows, substitua `python` por `py` se necessário. Envie apenas entradas sintéticas. Para sair, pressione Enter sem texto. A base original contém 24 rascunhos e deve retornar fallback ou validação, jamais resposta cadastrada. Não altere `status` para testar: os testes positivos usam objetos sintéticos isolados em memória.

## Testes automatizados

No diretório `backend`, em Linux/macOS:

```bash
AGINOV_FAQ_PATH=../data/FAQ.csv python -m unittest discover -s nucleo_ic/tests -v
```

No PowerShell:

```powershell
$env:AGINOV_FAQ_PATH = "../data/FAQ.csv"
python -m unittest discover -s nucleo_ic/tests -v
```

Sem a variável, o teste com a base real é pulado; os demais executam com fixtures. O teste da base original é específico da versão 0.1: se a base mudar, documente a nova versão e atualize esse teste de regressão, sem adulterar o estado dos itens. `EVIDENCIAS_TESTES.md` registra a execução feita neste ambiente, não uma execução no computador do aluno.

## Decisões e limites

- Comparação exata após normalização de caixa, acentos, espaços e interrogação final; palavras-chave e similaridade aproximada ficam para uma iteração posterior. Nenhuma pontuação foi calibrada. Empates entre itens elegíveis geram fallback. O filtro de categoria é estrito.
- Política conservadora experimental: apenas itens informativos `approved`, classe C, URL HTTPS em domínio institucional permitido, campos obrigatórios preenchidos e datas explícitas de revisão e validade coerentes. A URL passa por validação sintática, não por verificação de conteúdo ou disponibilidade. O estado editorial é lido da base confiável; o módulo não autentica quem aprovou, não valida a autoria e não constitui mecanismo de aprovação.
- Encaminhamentos e contatos permanecem bloqueados até que haja canal validado; não há registro persistente de demandas nesta entrega.
- Detecção de alguns padrões pessoais é heurística, incompleta e não é garantia de anonimização ou conformidade LGPD. Não são mantidos históricos nem logs de perguntas pelo módulo; o terminal pode exibir o texto digitado, portanto não use dados reais.
- Limite de 300 caracteres é proposta local, não requisito institucional aprovado.
- Não há integração Django/PostgreSQL, endpoints HTTP, Django Admin, CSRF, interface web, métricas, testes com pessoas, avaliação reservada de qualidade ou implantação. Não expor à rede. A base CSV é uma fotografia local; a integração ORM deverá tratar concorrência, revisão e retirada de conteúdo.

## Rastreabilidade parcial

| Referência | O que foi implementado nesta fatia | O que falta |
|---|---|---|
| RF01 / CT-RF01 | Validação de entrada no núcleo | View e interface |
| RF02 / CT-RF02 | Consulta exata a item elegível | Matcher calibrado e integração |
| RF03 / CT-RF03 | Filtro estrito opcional | Listagem de categorias ativas |
| RF05 / CT-RF05 | Fallback por ausência, não correspondência ou empate | Detecção abrangente de escopo |
| RF10 / CT-RF10 | Retorno de título, URL e data | Verificação institucional e exibição web |
| RF11 / CT-RF11 | Filtro de status, revisão, validade e fonte | Administração, permissões e atualização concorrente |
| RF14 / CT-RF14 | Erro controlado de leitura | Tratamento de falhas HTTP e banco |
| RNF01 / CT-RNF01 | Não persistência e heurísticas limitadas | Auditoria de logs e persistência futura |
| RNF07, RNF08, RNF12 | Núcleo isolado, instruções e testes repetíveis | Integração, ambiente limpo e avaliação completa |

Os testes unitários não equivalem aos 74 grupos do catálogo. Esta é uma evidência parcial, com itens sintéticos e regressão da base original.

## Próximos incrementos

1. Revisar código e contrato com a equipe; criar branch individual e pull request.
2. Adaptar a camada de leitura para Django ORM e migrations PostgreSQL.
3. Ligar o núcleo ao endpoint `POST /api/v1/messages` com validação, CSRF e mensagens públicas.
4. Implementar canal validado, registro mínimo autorizado, administração e testes de integração.
5. Executar o plano científico aprovado, documentar instalação e demonstração local.

Não inclua os formulários pessoais dos acadêmicos no repositório. Não publique segredos nem registros reais.
