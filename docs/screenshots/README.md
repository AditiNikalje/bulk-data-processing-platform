# Capturing real implementation screenshots

This repository is an API project; it does not currently include a browser-based frontend. Do not use mockups or generated images as evidence of a working API.

After the automated tests pass and the API is run locally, capture these genuine screenshots with Postman or another API client:

1. **Successful CSV validation** — request URL, multipart `file` field, HTTP 200 status and JSON summary.
2. **Row-level validation errors** — an upload containing one valid row and one invalid row, showing the source row number and field error codes.
3. **Unsupported file type** — a `.txt` upload showing the HTTP 400 response.

Use only synthetic data. Hide local file paths, personal information, tokens and machine-specific details before committing screenshots.

Save approved images in this directory and embed them in the root README using relative paths. Do not add screenshots until they have been captured from a real run.
