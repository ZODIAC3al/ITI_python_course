from django.db import models


# ─────────────────────────────────────────────
# Supporting models
# ─────────────────────────────────────────────

class Category(models.Model):
    """Genre / category for movies and series (e.g. Action, Drama)."""
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Cast(models.Model):
    """A person who appears in a movie or series."""
    name = models.CharField(max_length=200)

    class Meta:
        verbose_name_plural = "Casts"

    def __str__(self):
        return self.name


# ─────────────────────────────────────────────
# Abstract base — shared fields for all media
# ─────────────────────────────────────────────

class MediaBase(models.Model):
    """
    Abstract model that holds all common fields shared by Movie and Series.
    No database table is created for this model directly.
    """
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default="")
    release_date = models.DateField()
    categories = models.ManyToManyField(
        Category,
        blank=True,
        related_name="%(class)s_set",  # → category.movie_set / category.series_set
    )
    casts = models.ManyToManyField(
        Cast,
        blank=True,
        related_name="%(class)s_set",  # → cast.movie_set / cast.series_set
    )
    poster_image = models.ImageField(
        upload_to="posters/",
        null=True,
        blank=True,
    )

    class Meta:
        abstract = True  # ← no DB table; only subclasses get tables

    def __str__(self):
        return self.title


# ─────────────────────────────────────────────
# Concrete models
# ─────────────────────────────────────────────

class Movie(MediaBase):
    """A single movie."""

    class Meta:
        ordering = ["release_date"]


class Series(MediaBase):
    """A TV/streaming series."""
    seasons = models.PositiveIntegerField(default=1, help_text="Total number of seasons")

    class Meta:
        ordering = ["release_date"]
        verbose_name_plural = "Series"
