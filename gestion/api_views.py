from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status

from .models import Cartegorie, Vendeur, Marche
from .serializers import (
    CartegorieSerializer,
    VendeurSerializer,
    MarcheSerializer,
)
from .permissions import IsAdminOrReadOnly


# ========== CATEGORIES ==========

@api_view(['GET', 'POST'])
@permission_classes([IsAdminOrReadOnly])
def categorie_list_create(request):
    # GET /api/cartegories/   -> liste
    if request.method == 'GET':
        qs = Cartegorie.objects.all()
        serializer = CartegorieSerializer(qs, many=True)
        return Response(serializer.data)

    # POST /api/cartegories/  -> créer
    serializer = CartegorieSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAdminOrReadOnly])
def categorie_detail(request, pk):
    # Récupération ou 404
    try:
        obj = Cartegorie.objects.get(pk=pk)
    except Cartegorie.DoesNotExist:
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

    # GET /api/cartegories/3/
    if request.method == 'GET':
        serializer = CartegorieSerializer(obj)
        return Response(serializer.data)

    # PUT/PATCH /api/cartegories/3/
    if request.method in ['PUT', 'PATCH']:
        serializer = CartegorieSerializer(
            obj,
            data=request.data,
            partial=(request.method == 'PATCH')
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE /api/cartegories/3/
    obj.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# ========== VENDEURS ==========

@api_view(['GET', 'POST'])
@permission_classes([IsAdminOrReadOnly])
def vendeur_list_create(request):
    # GET /api/vendeurs/
    if request.method == 'GET':
        qs = Vendeur.objects.all()
        serializer = VendeurSerializer(qs, many=True)
        return Response(serializer.data)

    # POST /api/vendeurs/
    serializer = VendeurSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAdminOrReadOnly])
def vendeur_detail(request, pk):
    # Récupération
    try:
        obj = Vendeur.objects.get(pk=pk)
    except Vendeur.DoesNotExist:
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

    # GET /api/vendeurs/5/
    if request.method == 'GET':
        serializer = VendeurSerializer(obj)
        return Response(serializer.data)

    # PUT/PATCH /api/vendeurs/5/
    if request.method in ['PUT', 'PATCH']:
        serializer = VendeurSerializer(
            obj,
            data=request.data,
            partial=(request.method == 'PATCH')
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE /api/vendeurs/5/
    obj.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# ========== MARCHES ==========

@api_view(['GET', 'POST'])
@permission_classes([IsAdminOrReadOnly])
def marche_list_create(request):
    # GET /api/marches/
    if request.method == 'GET':
        qs = Marche.objects.all()
        serializer = MarcheSerializer(qs, many=True)
        return Response(serializer.data)

    # POST /api/marches/
    serializer = MarcheSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAdminOrReadOnly])
def marche_detail(request, pk):
    # Récupération
    try:
        obj = Marche.objects.get(pk=pk)
    except Marche.DoesNotExist:
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

    # GET /api/marches/10/
    if request.method == 'GET':
        serializer = MarcheSerializer(obj)
        return Response(serializer.data)

    # PUT/PATCH /api/marches/10/
    if request.method in ['PUT', 'PATCH']:
        serializer = MarcheSerializer(
            obj,
            data=request.data,
            partial=(request.method == 'PATCH')
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE /api/marches/10/
    obj.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
