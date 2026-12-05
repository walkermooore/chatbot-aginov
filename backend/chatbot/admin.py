
from django.contrib import admin

from .models import (
    Categoria,
    FonteInstitucional,
    ItemConhecimento,
    VariacaoPergunta,
    DemandaNaoAtendida,
    AvaliacaoResposta,
)


# Variações de perguntas dentro do cadastro da FAQ
class VariacaoPerguntaInline(admin.TabularInline):
    model = VariacaoPergunta
    extra = 0
    fields = ("texto", "ordem")
    ordering = ("ordem",)


# Categorias
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("codigo", "rotulo")
    search_fields = ("codigo", "rotulo")
    ordering = ("rotulo",)


# Fontes institucionais
@admin.register(FonteInstitucional)
class FonteInstitucionalAdmin(admin.ModelAdmin):
    list_display = ("codigo", "titulo", "classe", "url")
    search_fields = ("codigo", "titulo", "url")
    list_filter = ("classe",)
    ordering = ("titulo",)


# Base de conhecimento
@admin.register(ItemConhecimento)
class ItemConhecimentoAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "pergunta",
        "categoria",
        "fonte",
        "status",
        "reviewed_at",
        "valid_until",
    )

    list_filter = (
        "status",
        "categoria",
        "tipo_resposta",
    )

    search_fields = (
        "id",
        "intent_id",
        "pergunta",
        "resposta",
        "fonte__titulo",
    )

    autocomplete_fields = ("categoria", "fonte")

    inlines = [VariacaoPerguntaInline]

    ordering = ("id",)

    fieldsets = (
        ("Identificação", {
            "fields": (
                "id",
                "intent_id",
                "categoria",
                "pergunta",
                "tipo_resposta",
            )
        }),
        ("Conteúdo", {
            "fields": (
                "resposta",
                "palavras_chave",
            )
        }),
        ("Fontes institucionais", {
            "fields": (
                "fonte",
                "source_locator",
                "accessed_at",
                "fontes_adicionais",
            )
        }),
        ("Validação e publicação", {
            "fields": (
                "status",
                "reviewed_at",
                "reviewed_by",
                "valid_until",
            )
        }),
        ("Rastreabilidade", {
            "fields": (
                "requirement_ids",
                "notes",
                "dataset_version",
            )
        }),
    )


# Monitoramento de demandas não atendidas
@admin.register(DemandaNaoAtendida)
class DemandaNaoAtendidaAdmin(admin.ModelAdmin):

    list_display = (
        "dia",
        "categoria_codigo",
        "motivo",
        "quantidade",
    )

    list_filter = (
        "dia",
        "motivo",
        "categoria_codigo",
    )

    search_fields = (
        "categoria_codigo",
        "motivo",
    )

    date_hierarchy = "dia"

    ordering = ("-dia",)

    readonly_fields = (
        "dia",
        "categoria_codigo",
        "motivo",
        "quantidade",
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


# Avaliações das respostas do chatbot
@admin.register(AvaliacaoResposta)
class AvaliacaoRespostaAdmin(admin.ModelAdmin):

    list_display = (
        "dia",
        "tipo",
        "util",
        "resposta_id",
    )

    list_filter = (
        "dia",
        "tipo",
        "util",
    )

    search_fields = (
        "resposta_id",
    )

    date_hierarchy = "dia"

    ordering = ("-dia", "-id")

    readonly_fields = (
        "resposta_id",
        "dia",
        "tipo",
        "util",
    )

    list_per_page = 25

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
