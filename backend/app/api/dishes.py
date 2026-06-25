"""
Dishes API router.

Provides REST endpoints for fetching and toggling dishes,
plus a WebSocket endpoint for real-time updates.
"""

from fastapi import APIRouter, Depends, HTTPException, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.dish import Dish
from app.schemas.dish import DishResponse, DishToggleResponse, DishListResponse

router = APIRouter(prefix="/api", tags=["dishes"])


# ─── WebSocket Connection Manager ───────────────────────────────────────────


class ConnectionManager:
    """Manages active WebSocket connections for real-time broadcasting."""

    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        """Send a JSON message to all connected clients."""
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception:
                disconnected.append(connection)
        # Clean up dead connections
        for conn in disconnected:
            self.active_connections.remove(conn)


manager = ConnectionManager()


# ─── REST Endpoints ─────────────────────────────────────────────────────────


@router.get("/dishes", response_model=DishListResponse)
def get_dishes(db: Session = Depends(get_db)):
    """Fetch the list of all dishes from the database."""
    dishes = db.query(Dish).order_by(Dish.dishId).all()
    return DishListResponse(
        dishes=[DishResponse.model_validate(d) for d in dishes],
        total=len(dishes),
    )


@router.patch("/dishes/{dish_id}/toggle", response_model=DishToggleResponse)
async def toggle_dish_published(dish_id: int, db: Session = Depends(get_db)):
    """Toggle the isPublished status of a dish.

    Broadcasts the updated dish to all connected WebSocket clients
    so the dashboard reflects changes in real-time.
    """
    dish = db.query(Dish).filter(Dish.dishId == dish_id).first()
    if not dish:
        raise HTTPException(status_code=404, detail=f"Dish with id {dish_id} not found")

    # Toggle the status
    dish.isPublished = not dish.isPublished
    db.commit()
    db.refresh(dish)

    # Broadcast the update to all WebSocket clients
    await manager.broadcast({
        "type": "DISH_UPDATED",
        "dish": dish.to_dict(),
    })

    return DishToggleResponse(
        dishId=dish.dishId,
        dishName=dish.dishName,
        imageUrl=dish.imageUrl,
        isPublished=dish.isPublished,
        message=f"Dish '{dish.dishName}' is now {'published' if dish.isPublished else 'unpublished'}",
    )


# ─── WebSocket Endpoint ─────────────────────────────────────────────────────


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time dish updates.

    Clients connect here to receive live notifications whenever
    a dish's isPublished status is toggled — even if toggled via
    the API directly (e.g., Swagger UI, curl).
    """
    await manager.connect(websocket)
    try:
        while True:
            # Keep the connection alive; we only broadcast from the toggle endpoint
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)
