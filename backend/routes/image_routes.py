from fastapi import APIRouter
from fastapi.responses import Response
from schemas.image_schema import ImageGenerateRequest
from services.image_service import generate_image

router = APIRouter(prefix="/image", tags=["Image Generation"])


@router.post("/generate")
def create_image(data: ImageGenerateRequest):

    image_bytes = generate_image(data.prompt)

    return Response(content=image_bytes, media_type="image/png")
