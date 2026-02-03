from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible


@deconstructible
class FileSizeValidator:
    def __init__(self, max_mb=5, message=None):
        self.max_mb = int(max_mb)
        self.max_size = max_mb * 1024 * 1024  # convert MB → bytes
        self.message = message or f"File size must be under {self.max_mb} MB."

    def __call__(self, value):
        if value.size > self.max_size:
            raise ValidationError(self.message)
