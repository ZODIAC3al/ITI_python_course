from rest_framework import serializers
from .models import Category, Cast, Movie, Series


# ─────────────────────────────────────────────
# Category & Cast serializers
# ─────────────────────────────────────────────

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class CastSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cast
        fields = ["id", "name"]


# ─────────────────────────────────────────────
# Movie serializer
# ─────────────────────────────────────────────

class MovieSerializer(serializers.ModelSerializer):
    """
    On READ  → categories & casts are displayed as their __str__ representation
               (StringRelatedField) — BONUS requirement.
    On WRITE → categories & casts accept lists of PKs (PrimaryKeyRelatedField).
    """

    # ── read-only string representations ──────────────────────────────────
    categories = serializers.StringRelatedField(many=True, read_only=True)
    casts = serializers.StringRelatedField(many=True, read_only=True)

    # ── write-only PK fields (used on create / update) ────────────────────
    category_ids = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        many=True,
        write_only=True,
        source="categories",   # maps to the model field
        required=False,
    )
    cast_ids = serializers.PrimaryKeyRelatedField(
        queryset=Cast.objects.all(),
        many=True,
        write_only=True,
        source="casts",        # maps to the model field
        required=False,
    )

    class Meta:
        model = Movie
        fields = [
            "id",
            "title",
            "description",
            "release_date",
            "categories",   # read  → ["Action", "Drama"]
            "category_ids", # write → [1, 2]
            "casts",        # read  → ["Tom Hanks", "Meg Ryan"]
            "cast_ids",     # write → [3, 4]
            "poster_image",
        ]

    def create(self, validated_data):
        # M2M fields must be set after the instance is saved
        categories = validated_data.pop("categories", [])
        casts = validated_data.pop("casts", [])
        movie = Movie.objects.create(**validated_data)
        movie.categories.set(categories)
        movie.casts.set(casts)
        return movie

    def update(self, instance, validated_data):
        categories = validated_data.pop("categories", None)
        casts = validated_data.pop("casts", None)

        # Update scalar fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        # Update M2M only if they were provided (supports PARTIAL update)
        if categories is not None:
            instance.categories.set(categories)
        if casts is not None:
            instance.casts.set(casts)

        return instance


# ─────────────────────────────────────────────
# Series serializer (same pattern as Movie)
# ─────────────────────────────────────────────

class SeriesSerializer(serializers.ModelSerializer):
    """
    On READ  → categories & casts are displayed as their __str__ representation.
    On WRITE → categories & casts accept lists of PKs.
    """

    categories = serializers.StringRelatedField(many=True, read_only=True)
    casts = serializers.StringRelatedField(many=True, read_only=True)

    category_ids = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        many=True,
        write_only=True,
        source="categories",
        required=False,
    )
    cast_ids = serializers.PrimaryKeyRelatedField(
        queryset=Cast.objects.all(),
        many=True,
        write_only=True,
        source="casts",
        required=False,
    )

    class Meta:
        model = Series
        fields = [
            "id",
            "title",
            "description",
            "release_date",
            "seasons",
            "categories",
            "category_ids",
            "casts",
            "cast_ids",
            "poster_image",
        ]

    def create(self, validated_data):
        categories = validated_data.pop("categories", [])
        casts = validated_data.pop("casts", [])
        series = Series.objects.create(**validated_data)
        series.categories.set(categories)
        series.casts.set(casts)
        return series

    def update(self, instance, validated_data):
        categories = validated_data.pop("categories", None)
        casts = validated_data.pop("casts", None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if categories is not None:
            instance.categories.set(categories)
        if casts is not None:
            instance.casts.set(casts)

        return instance
