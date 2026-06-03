from django.urls import path

from .views import (
    RegisterUser,
    LoginUser,
    BlogListCreate,
    BlogDetail,
    BlogUpdate,
    BlogDelete
)

urlpatterns = [
    path("register/",RegisterUser.as_view(),name='register'),
    path("login/",LoginUser.as_view(),name='login'),
    path("blogs/",BlogListCreate.as_view(),name='blogs'),
    path("blogs/<int:pk>/",BlogDetail.as_view(),name='blogs_id'),
    path("blogs/update/<int:pk>/",BlogUpdate.as_view(),name='blogs_update'),
    path("blogs/delete/<int:pk>/",BlogDelete.as_view(),name='blogs_delete'),
]