from rest_framework import permissions, viewsets

from .models import Board, Column
from .serializers import BoardSerializer, ColumnSerializer


class BoardViewSet(viewsets.ModelViewSet):
    serializer_class = BoardSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return (
            Board.objects.select_related("project")
            .prefetch_related("columns")
            .filter(project__memberships__user=user)
            .distinct()
        )


class ColumnViewSet(viewsets.ModelViewSet):
    serializer_class = ColumnSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return Column.objects.select_related("board", "board__project").filter(
            board__project__memberships__user=self.request.user
        )
