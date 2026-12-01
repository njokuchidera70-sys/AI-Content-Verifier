from django.conf import settings
from django.db import models


class Scan(models.Model):
    class Verdict(models.TextChoices):
        AI_GENERATED = "ai_generated", "AI-generated (per credentials)"
        VALID = "valid", "Valid credentials"
        NO_CREDENTIALS = "no_credentials", "No credentials found"
        INVALID = "invalid", "Credentials invalid or tampered"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="scans",
    )
    image = models.ImageField(upload_to="uploads/%Y/%m/")
    verdict = models.CharField(max_length=20, choices=Verdict.choices)
    signer = models.CharField(max_length=255, blank=True)
    generator_tool = models.CharField(max_length=255, blank=True)
    details = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Scan {self.pk} - {self.get_verdict_display()}"