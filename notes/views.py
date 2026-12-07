from django.shortcuts import render
from rest_framework import viewsets

from .models import Note
from .serializers import NoteSerializer


def landing(request):
    return render(request, "notes/landing.html")


class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer

# Create your views here.
