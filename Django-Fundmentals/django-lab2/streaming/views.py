from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Movie
from .serializers import MovieSerializer


# ─────────────────────────────────────────────
# Movie — List & Create
# ─────────────────────────────────────────────

@api_view(["GET", "POST"])
def movie_list_create(request):
    """
    GET  /api/v1/movies/  → list all movies
    POST /api/v1/movies/  → create a new movie
    """
    if request.method == "GET":
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many=True, context={"request": request})
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = MovieSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ─────────────────────────────────────────────
# Movie — Retrieve, Full Update, Partial Update, Delete
# ─────────────────────────────────────────────

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def movie_detail(request, pk):
    """
    GET    /api/v1/movies/<pk>/  → retrieve a single movie
    PUT    /api/v1/movies/<pk>/  → full update   (all required fields must be sent)
    PATCH  /api/v1/movies/<pk>/  → partial update (only send the fields to change)
    DELETE /api/v1/movies/<pk>/  → delete the movie
    """
    movie = get_object_or_404(Movie, pk=pk)

    if request.method == "GET":
        serializer = MovieSerializer(movie, context={"request": request})
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        # Full update — partial=False (default)
        serializer = MovieSerializer(
            movie,
            data=request.data,
            partial=False,
            context={"request": request},
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "PATCH":
        # Partial update — partial=True skips required-field validation
        serializer = MovieSerializer(
            movie,
            data=request.data,
            partial=True,
            context={"request": request},
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        movie.delete()
        return Response(
            {"detail": "Movie deleted successfully."},
            status=status.HTTP_204_NO_CONTENT,
        )
