from django import forms
from django.conf import settings


class UploadForm(forms.Form):
    image = forms.ImageField()

    def clean_image(self):
        image = self.cleaned_data["image"]
        if image.size > settings.MAX_UPLOAD_SIZE:
            max_mb = settings.MAX_UPLOAD_SIZE // (1024 * 1024)
            raise forms.ValidationError(
                f"That file is too big. The limit is {max_mb} MB."
            )
        if getattr(image, "content_type", "") not in settings.ALLOWED_IMAGE_TYPES:
            raise forms.ValidationError(
                "That file type is not supported. Please upload a JPEG, PNG or WebP image."
            )
        return image