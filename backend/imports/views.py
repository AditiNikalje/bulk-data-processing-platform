from io import BytesIO

import pandas as pd
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .validators import validate_records

MAX_UPLOAD_BYTES = 10 * 1024 * 1024


class ValidateSpreadsheetView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        uploaded_file = request.FILES.get("file")
        if uploaded_file is None:
            return Response({"detail": "A file field is required."}, status=status.HTTP_400_BAD_REQUEST)

        if uploaded_file.size > MAX_UPLOAD_BYTES:
            return Response({"detail": "File exceeds the 10 MB upload limit."}, status=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE)

        suffix = uploaded_file.name.lower().rsplit(".", 1)[-1] if "." in uploaded_file.name else ""
        if suffix not in {"xlsx", "csv"}:
            return Response({"detail": "Only .xlsx and .csv files are supported."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            content = uploaded_file.read()
            if suffix == "csv":
                frame = pd.read_csv(BytesIO(content))
            else:
                frame = pd.read_excel(BytesIO(content), engine="openpyxl")
            result = validate_records(frame)
        except (ValueError, pd.errors.ParserError, pd.errors.EmptyDataError) as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception:
            return Response({"detail": "The file could not be read. Check that it is a valid spreadsheet."}, status=status.HTTP_400_BAD_REQUEST)

        return Response({
            "total_rows": result.total_rows,
            "valid_rows": result.valid_rows,
            "invalid_rows": result.invalid_rows,
            "errors": result.errors,
        })
