from django.db import models
from django.utils.translation import gettext_lazy as _


from core.utils.mixins import BaseModelMixin


class Company(BaseModelMixin):
    name = models.CharField(
        _('Company Name'),
        max_length=255, 
        null=False, 
        blank=False
    )
    search_query = models.CharField(
        _('Search Query'), max_length=255, null=False
    )
    domain = models.CharField(
        _('Domain'), 
        max_length=255, 
        null=True, 
        blank=True,
        help_text=_('Domain of the company, if available')
    )
    trustpilot_rating = models.DecimalField(
        _('Trustpilot Rating'), 
        max_digits=3, 
        decimal_places=2,
        blank=True,
        null=True,
        help_text=_('Trustpilot rating of the company'),
    )
    total_reviews = models.PositiveIntegerField(
        _('Total Reviews'),
        default=0,
        help_text=_('Total number of reviews for the company'),
    )
    last_synced = models.DateTimeField(null=True, blank=True)


    class Meta:
        verbose_name = _('Company')
        verbose_name_plural = _('Companies')
    

    def __str__(self):
        return f"< {self.name} ({self.id}) >"

