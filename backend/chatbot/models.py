
from django.db import models


class Categoria(models.Model):
    codigo = models.SlugField(
        max_length=80,
        unique=True
    )
    rotulo = models.CharField(max_length=120)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ["rotulo"]

    def __str__(self):
        return self.rotulo


class FonteInstitucional(models.Model):
    codigo = models.CharField(
        primary_key=True,
        max_length=20
    )
    titulo = models.CharField(max_length=250)
    url = models.URLField(max_length=500)
    classe = models.CharField(max_length=10)

    class Meta:
        verbose_name = "Fonte institucional"
        verbose_name_plural = "Fontes institucionais"
        ordering = ["titulo"]

    def __str__(self):
        return f"{self.codigo} - {self.titulo}"


class ItemConhecimento(models.Model):
    STATUS_CHOICES = [
        ("draft", "Rascunho"),
        ("approved", "Aprovado"),
        ("rejected", "Rejeitado"),
        ("archived", "Arquivado"),
    ]

    id = models.CharField(
        primary_key=True,
        max_length=30
    )

    intent_id = models.CharField(max_length=30)

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="itens"
    )

    pergunta = models.TextField()
    palavras_chave = models.JSONField(default=list)
    resposta = models.TextField()

    tipo_resposta = models.CharField(max_length=30)

    fonte = models.ForeignKey(
        FonteInstitucional,
        on_delete=models.PROTECT,
        related_name="itens"
    )

    source_locator = models.CharField(
        max_length=250,
        blank=True
    )

    accessed_at = models.DateField(
        null=True,
        blank=True
    )

    fontes_adicionais = models.JSONField(default=list)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="draft"
    )

    reviewed_at = models.DateField(
        null=True,
        blank=True
    )

    reviewed_by = models.CharField(
        max_length=150,
        blank=True
    )

    valid_until = models.DateField(
        null=True,
        blank=True
    )

    requirement_ids = models.JSONField(default=list)

    notes = models.TextField(blank=True)

    dataset_version = models.CharField(
        max_length=20,
        blank=True
    )

    class Meta:
        verbose_name = "Item de conhecimento"
        verbose_name_plural = "Itens de conhecimento"
        ordering = ["id"]
        indexes = [
            models.Index(fields=["status", "categoria"]),
            models.Index(fields=["intent_id"]),
        ]

    def __str__(self):
        return f"{self.id} - {self.pergunta[:70]}"


class VariacaoPergunta(models.Model):
    item = models.ForeignKey(
        ItemConhecimento,
        on_delete=models.CASCADE,
        related_name="variacoes"
    )

    texto = models.CharField(max_length=500)

    ordem = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Variação de pergunta"
        verbose_name_plural = "Variações de perguntas"
        ordering = ["ordem", "id"]
        constraints = [
            models.UniqueConstraint(
                fields=["item", "texto"],
                name="unique_variacao_por_item"
            )
        ]

    def __str__(self):
        return f"{self.item_id} - {self.texto}"


class DemandaNaoAtendida(models.Model):

    MOTIVO_CHOICES = [
        (
            "no_eligible_candidate",
            "Nenhuma resposta elegível"
        ),
        (
            "low_confidence",
            "Pergunta não reconhecida"
        ),
        (
            "ambiguous",
            "Pergunta ambígua"
        ),
    ]

    dia = models.DateField()

    categoria_codigo = models.CharField(
        max_length=80,
        blank=True,
        default=""
    )

    motivo = models.CharField(
        max_length=40,
        choices=MOTIVO_CHOICES
    )

    quantidade = models.PositiveIntegerField(
        default=1
    )

    class Meta:
        verbose_name = "Demanda não atendida"
        verbose_name_plural = "Demandas não atendidas"

        ordering = ["-dia", "motivo"]

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "dia",
                    "categoria_codigo",
                    "motivo"
                ],
                name="unique_demanda_diaria"
            )
        ]

    def __str__(self):
        return (
            f"{self.dia} - {self.motivo} "
            f"({self.quantidade})"
        )


class AvaliacaoResposta(models.Model):

    TIPO_CHOICES = [
        ("answer", "Resposta"),
        ("fallback", "Orientação de fallback"),
    ]

    resposta_id = models.UUIDField(
        unique=True,
        editable=False,
    )

    dia = models.DateField()

    tipo = models.CharField(
        max_length=20,
        choices=TIPO_CHOICES,
    )

    util = models.BooleanField()

    class Meta:
        verbose_name = "Avaliação de resposta"
        verbose_name_plural = "Avaliações de respostas"
        ordering = ["-dia", "-id"]

    def __str__(self):
        avaliacao = "Positiva" if self.util else "Negativa"
        return f"{self.dia} - {avaliacao}"
