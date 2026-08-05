from django.contrib import admin  # type: ignore[import]  # noqa: I001
from .models import SearchHistory  # type: ignore[import]  # noqa: I001, RUF100

admin.site.register(SearchHistory)

