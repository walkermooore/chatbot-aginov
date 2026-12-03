
"""Integração entre Django ORM e núcleo de atendimento."""

from django.db import DatabaseError

from nucleo_ic.service import Item, answer, Result, ERROR

from chatbot.models import ItemConhecimento


def load_knowledge_items():
    """
    Converte os registros do Django ORM para o formato
    de dados utilizado pelo núcleo Python.

    Registros draft também são carregados, mas sua
    elegibilidade continua sendo decidida pelo núcleo.
    """

    records = (
        ItemConhecimento.objects
        .select_related("categoria", "fonte")
        .prefetch_related("variacoes")
        .order_by("id")
    )

    items = []

    for record in records:
        variations = tuple(
            variation.texto
            for variation in record.variacoes.all()
        )

        items.append(
            Item(
                id=record.id,
                category=record.categoria.codigo,
                question=record.pergunta,
                variations=variations,
                answer=record.resposta,
                answer_type=record.tipo_resposta,
                source_id=record.fonte_id,
                source_title=record.fonte.titulo,
                source_url=record.fonte.url,
                source_class=record.fonte.classe,
                status=record.status,
                reviewed_at=(
                    record.reviewed_at.isoformat()
                    if record.reviewed_at else ""
                ),
                reviewed_by=record.reviewed_by,
                valid_until=(
                    record.valid_until.isoformat()
                    if record.valid_until else ""
                ),
            )
        )

    return tuple(items)


def process_database(question, *, today, category=None):
    """
    Processa uma pergunta utilizando os registros persistidos.

    Mantém as regras originais do núcleo Python.
    """

    try:
        items = load_knowledge_items()

        return answer(
            question,
            items,
            today=today,
            category=category
        )

    except DatabaseError:
        return Result(
            "error",
            "database_error",
            ERROR
        )
