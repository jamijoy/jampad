from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.shortcuts import render
from rest_framework import generics, viewsets

from .models import Note
from .serializers import NoteSerializer, UserSerializer


def landing(request):
    return render(request, "notes/landing.html")


def health(request):
    return JsonResponse({"status": "ok"})

def about(request):
    return render(request, "notes/about.html")


class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer


class UserListView(generics.ListAPIView):
    queryset = get_user_model().objects.order_by("id")
    serializer_class = UserSerializer

# Create your views here.
