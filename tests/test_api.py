from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from openpyxl import Workbook
from rest_framework.test import APIClient


def test_validate_endpoint_returns_row_level_csv_report():
    client = APIClient()
    upload = SimpleUploadedFile(
        "records.csv",
        b"name,email,amount\nAsha,asha@example.com,120\n,invalid-email,-5\n",
        content_type="text/csv",
    )

    response = client.post(reverse("validate-spreadsheet"), {"file": upload}, format="multipart")

    assert response.status_code == 200
    assert response.data["total_rows"] == 2
    assert response.data["valid_rows"] == 1
    assert response.data["invalid_rows"] == 1
    assert response.data["errors"][0]["row"] == 3


def test_validate_endpoint_requires_file():
    response = APIClient().post(reverse("validate-spreadsheet"), {}, format="multipart")

    assert response.status_code == 400
    assert response.data["detail"] == "A file field is required."


def test_validate_endpoint_rejects_unsupported_extension():
    upload = SimpleUploadedFile("records.txt", b"not a spreadsheet", content_type="text/plain")

    response = APIClient().post(reverse("validate-spreadsheet"), {"file": upload}, format="multipart")

    assert response.status_code == 400
    assert "Only .xlsx and .csv" in response.data["detail"]


def test_validate_endpoint_accepts_xlsx_upload():
    workbook = Workbook()
    sheet = workbook.active
    sheet.append(["name", "email", "amount"])
    sheet.append(["Asha", "asha@example.com", 120])
    buffer = BytesIO()
    workbook.save(buffer)
    buffer.seek(0)
    upload = SimpleUploadedFile(
        "records.xlsx",
        buffer.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )

    response = APIClient().post(reverse("validate-spreadsheet"), {"file": upload}, format="multipart")

    assert response.status_code == 200
    assert response.data["total_rows"] == 1
    assert response.data["valid_rows"] == 1
    assert response.data["invalid_rows"] == 0
