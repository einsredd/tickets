from django.db import models

from projects.models import Project


class Board(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="boards")
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)

    class Meta:
        unique_together = ("project", "name")

    def __str__(self) -> str:
        return f"{self.project.key} - {self.name}"


class Column(models.Model):
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name="columns")
    name = models.CharField(max_length=60)
    order = models.PositiveIntegerField(default=0)
    wip_limit = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        unique_together = ("board", "name")

    def __str__(self) -> str:
        return f"{self.board}: {self.name}"
