from django.urls import path
from .views import ApplicationListCreateView, ApplicationDetailView, DocumentUploadView

urlpatterns = [
    path("", ApplicationListCreateView.as_view(), name="application-list-create"),
    path("<int:pk>/", ApplicationDetailView.as_view(), name="application-detail"),
    path("upload/", DocumentUploadView.as_view(), name="document-upload"),
]
