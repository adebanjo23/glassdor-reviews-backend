from django.db import models
from django.utils.translation import gettext_lazy as _
from django.db.models import JSONField


from core.utils.mixins import BaseModelMixin
from core.company.models import Company
from core.utils.enums import SentimentLabel


class Review(BaseModelMixin):
    company = models.ForeignKey(
        Company, 
        on_delete=models.CASCADE, 
        related_name='reviews',
        verbose_name=_('Company')
    )
    reviewer_name = models.CharField(
        _('Reviewer Name'),
        max_length=255, 
        null=True, 
        blank=True,
        help_text=_('Name of the reviewer, if available')
    )
    rating = models.IntegerField(
        _('Rating'), null=False, blank=False
    )
    review_title = models.CharField(
        _('Review Title'), max_length=500, null=True, blank=True,
    )
    review_content = models.TextField(
        _('Review Content'), null=False
    )
    review_date = models.DateField(null=True, blank=True)
    sentiment_score = models.DecimalField(
        _('Sentiment Score'), 
        max_digits=3, 
        decimal_places=2,
        blank=True,
        null=True,
        help_text=_("Sentiment score of the review after analysis"),
    )
    sentiment_label = models.CharField(
        _('Sentiment Label'),
        max_length=50,
        choices=SentimentLabel.choices(),
        blank=True,
        null=True,
        help_text=_('The label of the sentiment'),
    )
    keywords = JSONField(
        verbose_name=_('Keywords'),
        blank=True,
        null=True,
        default=list,
        help_text=_('Keywords extracted from the review content'),
    )
    


    class Meta:
        verbose_name = _('Review')
        verbose_name_plural = _('Reviews')
    

    def __str__(self):
        return f"< {self.company} review ({self.id}) >"



