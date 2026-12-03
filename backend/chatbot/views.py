
import json

from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import ensure_csrf_cookie

from chatbot.models import Categoria
from chatbot.knowledge_service import process_database
from chatbot.demand_service import registrar_fallback


@require_GET
@ensure_csrf_cookie
def home(request):
    return render(request, "chatbot/index.html")


@require_GET
def categories(request):
    data = Categoria.objects.order_by("rotulo").values(
        "codigo",
        "rotulo"
    )

    return JsonResponse(
        {"categories": list(data)},
        json_dumps_params={"ensure_ascii": False}
    )


@require_POST
def messages(request):
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse(
            {
                "kind": "validation",
                "message": "Envie um JSON válido."
            },
            status=400
        )

    if not isinstance(payload, dict):
        return JsonResponse(
            {
                "kind": "validation",
                "message": "O corpo deve ser um objeto JSON."
            },
            status=400
        )

    question = payload.get("question")
    category = payload.get("category")

    today = timezone.localdate()

    result = process_database(
        question,
        today=today,
        category=category
    )

    registrar_fallback(
        result,
        dia=today,
        category=category
    )

    status_code = {
        "validation": 400,
        "error": 503,
    }.get(result.kind, 200)

    return JsonResponse(
        result.public(),
        status=status_code,
        content_type="application/json; charset=utf-8",
        json_dumps_params={"ensure_ascii": False}
    )


@require_GET
@ensure_csrf_cookie
def csrf_token(request):
    return JsonResponse(
        {"message": "Cookie CSRF disponibilizado."}
    )
