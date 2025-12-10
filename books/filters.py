import django_filters
from .models import Book

class BookFilter(django_filters.FilterSet):
    author = django_filters.CharFilter(field_name='author', lookup_expr='icontains')
    published = django_filters.DateFilter(field_name='published', lookup_expr='exact')

    class Meta:
        model = Book
        fields = ['author', 'published']