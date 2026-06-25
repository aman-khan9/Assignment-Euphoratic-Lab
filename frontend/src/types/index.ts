/**
 * TypeScript type definitions for the Dish Management Dashboard.
 */

export interface Dish {
  dishId: number;
  dishName: string;
  imageUrl: string;
  isPublished: boolean;
}

export interface DishListResponse {
  dishes: Dish[];
  total: number;
}

export interface DishToggleResponse extends Dish {
  message: string;
}

/** WebSocket message types received from the backend. */
export interface WsDishUpdated {
  type: "DISH_UPDATED";
  dish: Dish;
}

export type WsMessage = WsDishUpdated;
