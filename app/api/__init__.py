"""API router — aggregates all route modules."""

from fastapi import APIRouter
from app.api import auth, users, studios, bookings, reviews, search

router = APIRouter()

router.include_router(auth.router, prefix="/auth", tags=["auth"])
router.include_router(users.router, prefix="/users", tags=["users"])
router.include_router(studios.router, prefix="/studios", tags=["studios"])
router.include_router(bookings.router, prefix="/bookings", tags=["bookings"])
router.include_router(reviews.router, prefix="/reviews", tags=["reviews"])
router.include_router(search.router, prefix="/search", tags=["search"])
