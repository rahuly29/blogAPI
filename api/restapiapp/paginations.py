from rest_framework.pagination import PageNumberPagination,CursorPagination,LimitOffsetPagination

# class BlogPagination(PageNumberPagination):
#     page_size = 5
#     page_size_query_param = 'size'
#     max_page_size = 10

# class BlogPagination(CursorPagination):
#     page_size = 5
#     ordering = '-id'

# class BlogPagination(LimitOffsetPagination):
#     default_size = 5
#     max_size = 10