/**
 * API client for the Dish Management Dashboard backend.
 */

import type { DishListResponse, DishToggleResponse } from "@/types";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

/**
 * Fetch all dishes from the backend.
 */
export async function fetchDishes(): Promise<DishListResponse> {
  const res = await fetch(`${API_BASE}/api/dishes`, {
    cache: "no-store",
  });
  if (!res.ok) {
    throw new Error(`Failed to fetch dishes: ${res.statusText}`);
  }
  return res.json();
}

/**
 * Toggle the isPublished status of a dish.
 */
export async function toggleDishPublished(
  dishId: number
): Promise<DishToggleResponse> {
  const res = await fetch(`${API_BASE}/api/dishes/${dishId}/toggle`, {
    method: "PATCH",
  });
  if (!res.ok) {
    throw new Error(`Failed to toggle dish: ${res.statusText}`);
  }
  return res.json();
}

/**
 * Get the WebSocket URL for real-time updates.
 */
export function getWsUrl(): string {
  const wsBase = API_BASE.replace(/^http/, "ws");
  return `${wsBase}/api/ws`;
}
