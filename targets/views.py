from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from .models import Target, InfoSource
from .serializers import TargetSerializer, InfoSourceSerializer
from rest_framework import permissions


class InfoSourceList(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        sources = InfoSource.objects.all()
        serializer = InfoSourceSerializer(sources, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = InfoSourceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class InfoSourceDetail(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, pk):
        try:
            return InfoSource.objects.get(pk=pk)
        except InfoSource.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        source = self.get_object(pk)
        serializer = InfoSourceSerializer(source)
        return Response(serializer.data)

    def put(self, request, pk):
        source = self.get_object(pk)
        serializer = InfoSourceSerializer(source, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        source = self.get_object(pk)
        if source.targets.exists():
            return Response(
                {"detail": "Неможливо видалити джерело, оскільки воно прив'язане до існуючих цілей."},
                status=status.HTTP_400_BAD_REQUEST
            )
        source.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class TargetList(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        targets = Target.objects.all()
        serializer = TargetSerializer(targets, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TargetSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TargetDetail(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, pk):
        try:
            return Target.objects.get(pk=pk)
        except Target.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        target = self.get_object(pk)
        serializer = TargetSerializer(target)
        return Response(serializer.data)

    def put(self, request, pk):
        target = self.get_object(pk)
        serializer = TargetSerializer(target, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        target = self.get_object(pk)
       
        if target.sources.exists():
            print("Warning: Deleting a target that has associated sources.")
        
        target.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)