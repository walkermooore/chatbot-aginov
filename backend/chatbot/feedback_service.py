
from uuid import UUID, uuid4

from django.core import signing
from django.utils import timezone

from chatbot.models import AvaliacaoResposta


TOKEN_SALT = "chatbot-feedback-v1"
TOKEN_MAX_AGE = 1800


def gerar_token_avaliacao(result):
    if result.kind not in {"answer", "fallback"}:
        return None

    return signing.dumps(
        {
            "resposta_id": str(uuid4()),
            "tipo": result.kind,
        },
        salt=TOKEN_SALT,
    )


def registrar_avaliacao(token, util):
    if not isinstance(token, str) or not token or len(token) > 2048:
        raise ValueError("Token inválido.")

    if type(util) is not bool:
        raise ValueError("Avaliação inválida.")

    dados = signing.loads(
        token,
        salt=TOKEN_SALT,
        max_age=TOKEN_MAX_AGE,
    )

    if not isinstance(dados, dict):
        raise ValueError("Dados inválidos.")

    if dados.get("tipo") not in {"answer", "fallback"}:
        raise ValueError("Tipo de resposta inválido.")

    _, criada = AvaliacaoResposta.objects.get_or_create(
        resposta_id=UUID(dados["resposta_id"]),
        defaults={
            "dia": timezone.localdate(),
            "tipo": dados["tipo"],
            "util": util,
        },
    )

    return criada
