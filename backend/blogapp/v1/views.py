from django.contrib.auth import authenticate

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework.permissions import (
    IsAuthenticated,
    AllowAny
)

from rest_framework_simplejwt.tokens import RefreshToken

from .models import Blog

from .serializers import (
    RegisterSerializer,
    BlogSerializer
)

from .pagination import BlogPagination


class RegisterUser(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        try:
            serializer = RegisterSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    {
                        "status": True,
                        "data": serializer.data,
                        "message": "Blog posted successfully!",
                        "status_code": status.HTTP_201_CREATED,
                    }
                )
            else:
                return Response(
                    {
                        "status": False,
                        "data": serializer.errors,
                        "message": "Blog Not Posted!!",
                        "status_code": status.HTTP_400_BAD_REQUEST,
                    }
                )

        except Exception as e:
            print(e)
            return Response(
                {
                    "status": False,
                    "data": {},
                    "message": f"Something went wrong. {e}",
                    "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR,
                }
            )


class LoginUser(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        try:
            username = request.data.get("username")
            password = request.data.get("password")
            user = authenticate(
                username=username,
                password=password
            )
            if user:
                refresh = RefreshToken.for_user(user)
                return Response(
                    {
                        "status": True,
                        "data": {"refresh":str(refresh),"access": str(refresh.access_token)},
                        "message": "Logged in successfully!",
                        "status_code": status.HTTP_201_CREATED,
                    }
                )
        except Exception as e:
            print(e)
            return Response(
                    {
                        "status": False,
                        "data": {},
                        "message": f"Something went wrong. {e}",
                        "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR,
                    }
            )


class BlogListCreate(APIView):
    pagination_class = BlogPagination

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated()]
        return [AllowAny()]

    def get(self, request):
        blogs = Blog.objects.all().order_by("-created_at")
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(
            blogs,
            request
        )

        serializer = BlogSerializer(
            page,
            many=True
        )

        return paginator.get_paginated_response(
            serializer.data
        )

    def post(self, request):

        serializer = BlogSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response(
                serializer.data,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )


class BlogDetail(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        try:
            blog = Blog.objects.get(
                id=pk
            )

        except Blog.DoesNotExist:
            return Response(
                {
                    "message": "Blog not found"
                },
                status=404
            )
        serializer = BlogSerializer(
            blog
        )
        return Response(
            serializer.data
        )


class BlogUpdate(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, pk):
        try:
            blog = Blog.objects.get(id=pk)

        except Blog.DoesNotExist:
            return Response(
                {
                    "message": "Blog not found"
                },
                status=404
            )

        if blog.author != request.user:
            return Response(
                {
                    "message": "Not allowed"
                },
                status=403
            )

        serializer = BlogSerializer(blog, data=request.data)

        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response(
                serializer.data
            )

        return Response(
            serializer.errors,
            status=400
        )


class BlogDelete(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        try:
            blog = Blog.objects.get(id=pk)

        except Blog.DoesNotExist:
            return Response(
                {
                    "message": "Blog not found"
                },
                status=404
            )

        if blog.author != request.user:
            return Response(
                {
                    "message": "Not allowed"
                },
                status=403
            )

        blog.delete()

        return Response(
            {
                "message": "Blog deleted"
            },
            status=204
        )
