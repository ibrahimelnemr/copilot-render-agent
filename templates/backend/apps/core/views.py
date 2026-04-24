from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response


@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request):
    """Health check endpoint for Render."""
    return Response({"status": "ok"})


@api_view(["GET"])
@permission_classes([AllowAny])
def api_root(request):
    """API root — returns available endpoints."""
    return Response({
        "status": "ok",
        "message": "API is running",
        "endpoints": {
            "health": "/health/",
            "admin": "/admin/",
        },
    })
