import json

from django.conf import settings
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import ensure_csrf_cookie

from nucleo_ic.service import process_file


FAQ_PATH = settings.BASE_DIR.parent / "data" / "FAQ.csv"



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

    result = process_file(
        question,
        FAQ_PATH,
        today=timezone.localdate(),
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