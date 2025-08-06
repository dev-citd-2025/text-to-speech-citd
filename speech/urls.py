from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from .views import synthesize

urlpatterns = [
    path("admin/", admin.site.urls),
    path("synthesize", synthesize, name="synthesize"),
    path("", TemplateView.as_view(template_name="index.html")),
]
