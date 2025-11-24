from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Comment, Issue
from .serializers import CommentSerializer, IssueSerializer


class IssueViewSet(viewsets.ModelViewSet):
    serializer_class = IssueSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        queryset = Issue.objects.select_related(
            "project", "reporter", "assignee", "sprint", "column", "column__board"
        ).filter(project__memberships__user=user)
        project_id = self.request.query_params.get("project")
        if project_id:
            queryset = queryset.filter(project_id=project_id)
        return queryset.distinct()

    def perform_create(self, serializer):
        serializer.save(reporter=self.request.user)

    @action(detail=True, methods=["post"])
    def transition(self, request, pk=None):
        issue = self.get_object()
        status_value = request.data.get("status")
        column_id = request.data.get("column")
        if status_value:
            issue.status = status_value
        if column_id:
            issue.column_id = column_id
        issue.save()
        return Response(self.get_serializer(issue).data)


class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        queryset = Comment.objects.select_related("issue", "issue__project", "author").filter(
            issue__project__memberships__user=user
        )
        issue_id = self.request.query_params.get("issue")
        if issue_id:
            queryset = queryset.filter(issue_id=issue_id)
        return queryset

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
