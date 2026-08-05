from django.db import models  # type: ignore[import]  # noqa: I001

class SearchHistory(models.Model):
    city = models.CharField(max_length=100, unique=True)
    search_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.city} - {self.search_time.strftime('%Y-%m-%d %H:%M:%S')}"