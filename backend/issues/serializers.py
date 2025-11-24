from django.contrib.auth import get_user_model
from rest_framework import serializers

from boards.serializers import ColumnSerializer
from projects.serializers import SprintSerializer
from .models import Comment, Issue

User = get_user_model()


class IssueSerializer(serializers.ModelSerializer):
    reporter_detail = serializers.SerializerMethodField()
    assignee_detail = serializers.SerializerMethodField()
    sprint_detail = SprintSerializer(source="sprint", read_only=True)
    column_detail = ColumnSerializer(source="column", read_only=True)

    class Meta:
        model = Issue
        fields = [
            "id",
            "project",
            "reporter",
            "reporter_detail",
            "assignee",
            "assignee_detail",
            "title",
            "description",
            "issue_type",
            "status",
            "priority",
            "story_points",
            "due_date",
            "sprint",
            "sprint_detail",
            "column",
            "column_detail",
            "sort_order",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at", "reporter", "reporter_detail", "assignee_detail"]

    def get_reporter_detail(self, obj):
        if obj.reporter:
            return {"id": obj.reporter.id, "username": obj.reporter.username, "email": obj.reporter.email}
        return None

    def get_assignee_detail(self, obj):
        if obj.assignee:
            return {"id": obj.assignee.id, "username": obj.assignee.username, "email": obj.assignee.email}
        return None

    def create(self, validated_data):
        if "reporter" not in validated_data:
            validated_data["reporter"] = self.context["request"].user
        if not validated_data.get("column"):
            project = validated_data.get("project")
            if project and project.boards.exists():
                default_board = project.boards.first()
                default_column = default_board.columns.order_by("order").first()
                validated_data["column"] = default_column
        return super().create(validated_data)


class CommentSerializer(serializers.ModelSerializer):
    author_detail = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ["id", "issue", "author", "author_detail", "body", "created_at"]
        read_only_fields = ["id", "created_at", "author", "author_detail"]

    def get_author_detail(self, obj):
        return {"id": obj.author.id, "username": obj.author.username}

    def create(self, validated_data):
        validated_data["author"] = self.context["request"].user
        return super().create(validated_data)
