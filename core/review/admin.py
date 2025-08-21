from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from unfold.admin import ModelAdmin
from .models import Review
 



@admin.register(Review)
class ReviewAdmin(ModelAdmin):

    fieldsets = (
        (
            _("Owner"),
            {
                "classes": ["tab"],
                "fields": (
                    "company",
                ),
            },
        ),
        (
            _("Review info"),
            {
                "classes": ["tab"],
                "fields": (
                    "reviewer_name",
                    "rating",
                    "review_title",
                    "review_content",
                    "review_date",
                ),
            },
        ),
        (
            _("Sentiment Analysis Data"),
            {
                "classes": ["tab"],
                "fields": (
                    "sentiment_score",
                    "sentiment_label",
                    "keywords"
                ),
            },
        ),
        (
            _("Important dates"),
            {
                "classes": ["tab"],
                "fields": ("created_at", "updated_at"),
            },
        ),
    )

    list_display = [
        "id",
        "reviewer_name",
        "company__name",
        "rating",
        "review_date"
    ]
    search_fields = ["company__name", "reviewer_name"]
    readonly_fields = ["created_at", "updated_at"]