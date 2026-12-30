from django.urls import path
from .views import ValidateSpreadsheetView

urlpatterns = [
    path("imports/validate/", ValidateSpreadsheetView.as_view(), name="validate-spreadsheet"),
]
