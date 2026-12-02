# Registro de execução — núcleo experimental v0.1

Data de referência: 02/12/2026. Ambiente de execução: sandbox Python; não é o ambiente institucional nem o computador do acadêmico.

Python: 3.13.5
Base de entrada: FAQ.csv, versão 0.1, 24 itens em draft.
SHA-256 da base: `5188a11c50a71058b919d4c37b81746a993d3852c49d25084a6a742987d4552d`
SHA-256 de service.py: `ad6e78ccbfc2b792e04e2f6a6576c2236c6b729e1b44330adaa92d0a7c434a0b`
SHA-256 de test_service.py: `26fda786ea3a736cfd6ae35cbd34178762c274077a6f784f8dc06dbfc77df36c`

## Comando

Executado no diretório backend, com AGINOV_FAQ_PATH apontando para a cópia local de FAQ.csv. `-S` desativa o carregamento de extensões de inicialização externas ao módulo.

```text
python -S -m unittest discover -s nucleo_ic/tests -v
```

Código de saída: 0.

```text
test_ambiguous (test_service.TestCore.test_ambiguous) ... ok
test_category_filter (test_service.TestCore.test_category_filter) ... ok
test_deterministic (test_service.TestCore.test_deterministic) ... ok
test_excluded_source (test_service.TestCore.test_excluded_source) ... ok
test_expiry_and_future_review (test_service.TestCore.test_expiry_and_future_review) ... ok
test_ineligible_statuses (test_service.TestCore.test_ineligible_statuses) ... ok
test_input_validation (test_service.TestCore.test_input_validation) ... ok
test_invalid_csv (test_service.TestCore.test_invalid_csv) ... ok
test_invalid_sources (test_service.TestCore.test_invalid_sources) ... ok
test_missing_file (test_service.TestCore.test_missing_file) ... ok
test_missing_review_fields (test_service.TestCore.test_missing_review_fields) ... ok
test_multiple_variants_same_item (test_service.TestCore.test_multiple_variants_same_item) ... ok
test_negation_no_match (test_service.TestCore.test_negation_no_match) ... ok
test_normalization (test_service.TestCore.test_normalization) ... ok
test_original_faq_all_drafts (test_service.TestCore.test_original_faq_all_drafts) ... ok
test_positive_canonical (test_service.TestCore.test_positive_canonical) ... ok
test_positive_variation (test_service.TestCore.test_positive_variation) ... ok
test_privacy (test_service.TestCore.test_privacy) ... ok
test_public_output_omits_diagnostic (test_service.TestCore.test_public_output_omits_diagnostic) ... ok
test_referral_pending (test_service.TestCore.test_referral_pending) ... ok
test_unknown (test_service.TestCore.test_unknown) ... ok

----------------------------------------------------------------------
Ran 21 tests in 0.006s

OK
```

O teste `test_original_faq_all_drafts` verifica as 24 perguntas canônicas e as 72 variações; nenhuma pode retornar resposta cadastrada. Os testes positivos usam exclusivamente fixtures sintéticas. Não há autorização institucional simulada na base real.

## Demonstração via terminal

Código de saída: 0.

```text
Protótipo local. Não envie dados pessoais. Não substitui atendimento oficial.
Pergunta (vazio para sair): {
  "kind": "fallback",
  "message": "Não encontrei uma orientação segura para essa pergunta. Reformule a dúvida. O canal de atendimento ainda não foi validado neste protótipo.",
  "item_id": null,
  "source_title": null,
  "source_url": null,
  "reviewed_at": null
}
Pergunta (vazio para sair): ```

## Interpretação

A execução comprova a operação da fatia local e a passagem dos testes listados. Não comprova os 27 requisitos em sua integralidade, os 74 grupos previstos, precisão científica, segurança completa, integração Django/PostgreSQL ou implantação. Não foram realizados testes com usuários. Os dados reais de identificação dos formulários não foram utilizados.
