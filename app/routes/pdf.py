from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
from pypdf import PdfWriter, PdfReader
import io

router = APIRouter()


@router.post("/merge")
async def merge_pdfs(files: list[UploadFile] = File(...)):
    if len(files) < 2:
        raise HTTPException(status_code=400, detail="Upload at least 2 PDF files.")

    if len(files) > 10:
        raise HTTPException(status_code=400, detail="Maximum 10 files allowed.")

    writer = PdfWriter()

    for file in files:
        if not file.filename.endswith(".pdf"):
            raise HTTPException(status_code=400, detail=f"{file.filename} is not a PDF.")

        contents = await file.read()

        if len(contents) > 50 * 1024 * 1024:
            raise HTTPException(status_code=400, detail=f"{file.filename} exceeds 50MB.")

        try:
            reader = PdfReader(io.BytesIO(contents))
            for page in reader.pages:
                writer.add_page(page)
        except Exception:
            raise HTTPException(status_code=400, detail=f"Could not read {file.filename}.")

    output = io.BytesIO()
    writer.write(output)
    output.seek(0)

    return StreamingResponse(
        output,
        media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=merged.pdf"},
    )


@router.get("/health")
def health():
    return {"status": "ok"}