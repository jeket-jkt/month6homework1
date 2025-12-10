from rest_framework.pagination import PageNumberPagination

class TwoOptionPageNumberPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 10

    def get_page_size(self, request):
        param = request.query_params.get(self.page_size_query_param)
        if param is None:
            return self.page_size
        try:
            n = int(param)
        except (TypeError, ValueError):
            return self.page_size
        if n in (5, 10):
            return n
        return self.page_size