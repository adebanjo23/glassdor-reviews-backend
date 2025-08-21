from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from unfold.admin import ModelAdmin
from .models import Company
 



@admin.register(Company)
class CompanyAdmin(ModelAdmin):

    fieldsets = (
        (
            _("Personal info"),
            {
                "classes": ["tab"],
                "fields": (
                    "name",
                    "search_query",
                    "domain",
                ),
            },
        ),
        (
            _("Rating Information"),
            {
                "classes": ["tab"],
                "fields": (
                    "trustpilot_rating",
                    "total_reviews",
                ),
            },
        ),
        (
            _("Important dates"),
            {
                "classes": ["tab"],
                "fields": ("last_synced", "created_at", "updated_at"),
            },
        ),
    )

    list_display = [
        "id",
        "name",
        "trustpilot_rating",
    ]
    search_fields = ["name", "search_query", "domain"]
    readonly_fields = ["created_at", "updated_at"]
