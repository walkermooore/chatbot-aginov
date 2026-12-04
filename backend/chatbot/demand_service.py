
"""Registro agregado de demandas não atendidas."""

import logging

from django.db import DatabaseError, transaction
from django.db.models import F

from chatbot.models import DemandaNaoAtendida


logger = logging.getLogger(__name__)


def registrar_fallback(result, *, dia, category=None):

    if result.kind != "fallback":
        return

    motivos_validos = dict(
        DemandaNaoAtendida.MOTIVO_CHOICES
    )

    if result.reason not in motivos_validos:
        return

    try:
        with transaction.atomic():

            demanda, created = (
                DemandaNaoAtendida.objects.get_or_create(
                    dia=dia,
                    categoria_codigo=category or "",
                    motivo=result.reason,
                    defaults={"quantidade": 1}
                )
            )

            if not created:
                DemandaNaoAtendida.objects.filter(
                    pk=demanda.pk
                ).update(
                    quantidade=F("quantidade") + 1
                )

    except DatabaseError:
        logger.warning(
            "Não foi possível contabilizar o fallback."
        )
