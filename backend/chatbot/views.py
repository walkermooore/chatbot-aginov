
import json

from django.core import signing
from django.db import DatabaseError
from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import ensure_csrf_cookie

from chatbot.models import Categoria
from chatbot.knowledge_service import process_database
from chatbot.demand_service import registrar_fallback
from chatbot.feedback_service import (
    gerar_token_avaliacao,
    registrar_avaliacao,
)


@require_GET
@ensure_csrf_cookie
def home(request):
    return render(request, "chatbot/index.html")


@require_GET
def categories(request):
    data = Categoria.objects.order_by("rotulo").values(
        "codigo",
        "rotulo",
    )

    return JsonResponse(
        {"categories": list(data)},
        json_dumps_params={"ensure_ascii": False},
    )


@require_POST
def messages(request):
    try:
        payload = json.loads(request.body.decode("utf-8"))

    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse(
            {
                "kind": "validation",
                "message": "Envie um JSON válido.",
            },
            status=400,
        )

    if not isinstance(payload, dict):
        return JsonResponse(
            {
                "kind": "validation",
                "message": "O corpo deve ser um objeto JSON.",
            },
            status=400,
        )

    question = payload.get("question")
    category = payload.get("category")

    today = timezone.localdate()

    result = process_database(
        question,
        today=today,
        category=category,
    )

    registrar_fallback(
        result,
        dia=today,
        category=category,
    )

    status_code = {
        "validation": 400,
        "error": 503,
    }.get(result.kind, 200)

    # Preparação da resposta e do token de avaliação
    data = result.public()

    token = gerar_token_avaliacao(result)

    if token is not None:
        data["feedback_token"] = token

    return JsonResponse(
        data,
        status=status_code,
        content_type="application/json; charset=utf-8",
        json_dumps_params={"ensure_ascii": False},
    )


@require_GET
@ensure_csrf_cookie
def csrf_token(request):
    return JsonResponse(
        {"message": "Cookie CSRF disponibilizado."}
    )


@require_POST
def feedback(request):
    try:
        payload = json.loads(
            request.body.decode("utf-8")
        )

        if not isinstance(payload, dict):
            raise ValueError("JSON inválido.")

        criada = registrar_avaliacao(
            payload.get("token"),
            payload.get("util"),
        )

    except signing.SignatureExpired:
        return JsonResponse(
            {"message": "O prazo para avaliação expirou."},
            status=400,
        )

    except (
        signing.BadSignature,
        ValueError,
        TypeError,
        KeyError,
    ):
        return JsonResponse(
            {"message": "Avaliação inválida."},
            status=400,
        )

    except DatabaseError:
        return JsonResponse(
            {"message": "Serviço temporariamente indisponível."},
            status=503,
        )

    if not criada:
        return JsonResponse(
            {"message": "Esta resposta já foi avaliada."},
            status=409,
        )

    return JsonResponse(
        {"message": "Obrigado pela sua avaliação!"},
        status=201,
        json_dumps_params={"ensure_ascii": False},
    )
