from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Flag
from .serializers import KeywordSerializer, FlagSerializer, FlagUpdateSerializer
from .services import run_scan, review_flag


MOCK_DATA = [
    {
        "title": "Learn Django Fast",
        "body": "Django is a powerful Python framework for building web apps.",
        "source": "Blog A",
        "last_updated": "2026-03-25T10:00:00Z"
    },
    {
        "title": "Cooking Tips",
        "body": "Best recipes for beginners who love automation in the kitchen.",
        "source": "Blog B",
        "last_updated": "2026-03-25T10:00:00Z"
    },
    {
        "title": "Data Pipeline Best Practices",
        "body": "How to build reliable data pipelines using Python and automation tools.",
        "source": "Blog C",
        "last_updated": "2026-03-25T10:00:00Z"
    },
]


class KeywordCreateView(APIView):

    def post(self, request):
        serializer = KeywordSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ScanView(APIView):

    def post(self, request):
        run_scan(MOCK_DATA)
        return Response({"message": "Scan completed."}, status=status.HTTP_200_OK)


class FlagListView(APIView):

    def get(self, request):
        flags = Flag.objects.all()
        serializer = FlagSerializer(flags, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class FlagUpdateView(APIView):

    def patch(self, request, pk):
        # Check flag exists
        try:
            flag = Flag.objects.get(pk=pk)
        except Flag.DoesNotExist:
            return Response({"error": "Flag not found."}, status=status.HTTP_404_NOT_FOUND)

        # Validate only the status field
        serializer = FlagUpdateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # Update via service
        updated_flag = review_flag(flag.id, serializer.validated_data['status'])

        return Response(FlagSerializer(updated_flag).data, status=status.HTTP_200_OK)
    
