from django.conf import settings
from django.db import models

from boards.models import Column
from projects.models import Project, Sprint

User = settings.AUTH_USER_MODEL


class Issue(models.Model):
    class IssueType(models.TextChoices):
        STORY = "story", "Story"
        BUG = "bug", "Bug"
        TASK = "task", "Task"

    class Priority(models.TextChoices):
        LOW = "low", "Low"
        MEDIUM = "medium", "Medium"
        HIGH = "high", "High"
        CRITICAL = "critical", "Critical"

    class Status(models.TextChoices):
        TODO = "todo", "To Do"
        IN_PROGRESS = "in_progress", "In Progress"
        DONE = "done", "Done"

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="issues")
    reporter = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reported_issues")
    assignee = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True, related_name="assigned_issues"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    issue_type = models.CharField(max_length=20, choices=IssueType.choices, default=IssueType.STORY)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.TODO)
    priority = models.CharField(max_length=20, choices=Priority.choices, default=Priority.MEDIUM)
    story_points = models.PositiveIntegerField(default=0)
    due_date = models.DateField(null=True, blank=True)
    sprint = models.ForeignKey(Sprint, on_delete=models.SET_NULL, null=True, blank=True, related_name="issues")
    column = models.ForeignKey(Column, on_delete=models.SET_NULL, null=True, blank=True, related_name="issues")
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["project", "sort_order", "-created_at"]

    def __str__(self) -> str:
        return f"{self.project.key}-{self.id}: {self.title}"


class Comment(models.Model):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Comment by {self.author} on {self.issue}"
