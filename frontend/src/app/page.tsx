"use client";

import { useEffect, useState, useCallback, useRef } from "react";
import type { Dish, WsMessage } from "@/types";
import { fetchDishes, toggleDishPublished, getWsUrl } from "@/lib/api";

type FilterMode = "all" | "published" | "unpublished";

export default function DashboardPage() {
  const [dishes, setDishes] = useState<Dish[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [search, setSearch] = useState("");
  const [filter, setFilter] = useState<FilterMode>("all");
  const [togglingIds, setTogglingIds] = useState<Set<number>>(new Set());
  const [flashIds, setFlashIds] = useState<Set<number>>(new Set());
  const [wsStatus, setWsStatus] = useState<
    "connecting" | "connected" | "disconnected"
  >("disconnected");
  const [toast, setToast] = useState<string | null>(null);
  const wsRef = useRef<WebSocket | null>(null);
  const toastTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);

  // ─── Load dishes ──────────────────────────────────────────────────────
  const loadDishes = useCallback(async () => {
    try {
      setError(null);
      const data = await fetchDishes();
      setDishes(data.dishes);
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Failed to load dishes"
      );
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadDishes();
  }, [loadDishes]);

  // ─── WebSocket connection ─────────────────────────────────────────────
  useEffect(() => {
    let ws: WebSocket;
    let reconnectTimer: ReturnType<typeof setTimeout>;

    function connect() {
      setWsStatus("connecting");
      ws = new WebSocket(getWsUrl());
      wsRef.current = ws;

      ws.onopen = () => {
        setWsStatus("connected");
      };

      ws.onmessage = (event) => {
        try {
          const msg: WsMessage = JSON.parse(event.data);
          if (msg.type === "DISH_UPDATED") {
            setDishes((prev) =>
              prev.map((d) =>
                d.dishId === msg.dish.dishId ? msg.dish : d
              )
            );
            // Flash animation
            setFlashIds((prev) => new Set(prev).add(msg.dish.dishId));
            setTimeout(() => {
              setFlashIds((prev) => {
                const next = new Set(prev);
                next.delete(msg.dish.dishId);
                return next;
              });
            }, 800);
            // Show toast
            showToast(
              `"${msg.dish.dishName}" is now ${msg.dish.isPublished ? "published ✅" : "unpublished ❌"}`
            );
          }
        } catch {
          // Ignore malformed messages
        }
      };

      ws.onclose = () => {
        setWsStatus("disconnected");
        wsRef.current = null;
        // Auto-reconnect after 3 seconds
        reconnectTimer = setTimeout(connect, 3000);
      };

      ws.onerror = () => {
        ws.close();
      };
    }

    connect();

    return () => {
      clearTimeout(reconnectTimer);
      if (wsRef.current) {
        wsRef.current.close();
      }
    };
  }, []);

  // ─── Toast helper ─────────────────────────────────────────────────────
  function showToast(message: string) {
    setToast(message);
    if (toastTimerRef.current) clearTimeout(toastTimerRef.current);
    toastTimerRef.current = setTimeout(() => setToast(null), 3000);
  }

  // ─── Toggle handler ──────────────────────────────────────────────────
  async function handleToggle(dishId: number) {
    if (togglingIds.has(dishId)) return;

    setTogglingIds((prev) => new Set(prev).add(dishId));

    try {
      await toggleDishPublished(dishId);
      // Note: the actual UI update comes via WebSocket broadcast.
      // But we also do an optimistic update for responsiveness:
      setDishes((prev) =>
        prev.map((d) =>
          d.dishId === dishId ? { ...d, isPublished: !d.isPublished } : d
        )
      );
    } catch (err) {
      showToast(
        `Failed to toggle: ${err instanceof Error ? err.message : "Unknown error"}`
      );
    } finally {
      setTogglingIds((prev) => {
        const next = new Set(prev);
        next.delete(dishId);
        return next;
      });
    }
  }

  // ─── Filtering & searching ────────────────────────────────────────────
  const filteredDishes = dishes.filter((dish) => {
    const matchesSearch = dish.dishName
      .toLowerCase()
      .includes(search.toLowerCase());
    const matchesFilter =
      filter === "all" ||
      (filter === "published" && dish.isPublished) ||
      (filter === "unpublished" && !dish.isPublished);
    return matchesSearch && matchesFilter;
  });

  const publishedCount = dishes.filter((d) => d.isPublished).length;
  const unpublishedCount = dishes.length - publishedCount;

  // ─── Render ───────────────────────────────────────────────────────────
  return (
    <main className="container">
      {/* Header */}
      <header className="header">
        <div className="header__badge">
          <span className="header__badge-dot" />
          Live Dashboard
        </div>
        <h1 className="header__title">Dish Management</h1>
        <p className="header__subtitle">
          Manage your menu in real-time. Toggle publishing status and see
          changes reflected instantly.
        </p>
      </header>

      {/* Stats */}
      <div className="stats-bar">
        <div className="stat-chip stat-chip--total">
          <span>Total</span>
          <span className="stat-chip__value">{dishes.length}</span>
        </div>
        <div className="stat-chip stat-chip--published">
          <span>Published</span>
          <span className="stat-chip__value">{publishedCount}</span>
        </div>
        <div className="stat-chip stat-chip--unpublished">
          <span>Unpublished</span>
          <span className="stat-chip__value">{unpublishedCount}</span>
        </div>
      </div>

      {/* Search */}
      <div className="search-bar" id="search-bar">
        <svg
          className="search-bar__icon"
          width="18"
          height="18"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
          strokeLinecap="round"
          strokeLinejoin="round"
        >
          <circle cx="11" cy="11" r="8" />
          <path d="m21 21-4.3-4.3" />
        </svg>
        <input
          className="search-bar__input"
          type="text"
          placeholder="Search dishes..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          id="search-input"
        />
        {search && (
          <button
            className="search-bar__clear"
            onClick={() => setSearch("")}
            aria-label="Clear search"
            id="clear-search"
          >
            ✕
          </button>
        )}
      </div>

      {/* Filter Tabs */}
      <div className="filter-tabs" id="filter-tabs">
        {(["all", "published", "unpublished"] as FilterMode[]).map((mode) => (
          <button
            key={mode}
            className={`filter-tab ${filter === mode ? "filter-tab--active" : ""}`}
            onClick={() => setFilter(mode)}
            id={`filter-${mode}`}
          >
            {mode.charAt(0).toUpperCase() + mode.slice(1)}
          </button>
        ))}
      </div>

      {/* Error State */}
      {error && (
        <div className="empty-state">
          <div className="empty-state__icon">⚠️</div>
          <div className="empty-state__title">Something went wrong</div>
          <div className="empty-state__text">{error}</div>
          <button
            className="filter-tab"
            style={{ marginTop: 16 }}
            onClick={() => {
              setLoading(true);
              loadDishes();
            }}
          >
            Try Again
          </button>
        </div>
      )}

      {/* Loading State */}
      {loading && !error && (
        <div className="loading-grid">
          {Array.from({ length: 8 }).map((_, i) => (
            <div className="loading-card" key={i}>
              <div className="loading-card__image" />
              <div className="loading-card__body">
                <div className="loading-card__text" />
                <div className="loading-card__toggle" />
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Dishes Grid */}
      {!loading && !error && (
        <div className="dishes-grid" id="dishes-grid">
          {filteredDishes.length === 0 ? (
            <div className="empty-state">
              <div className="empty-state__icon">🍽️</div>
              <div className="empty-state__title">No dishes found</div>
              <div className="empty-state__text">
                {search
                  ? `No dishes match "${search}"`
                  : `No ${filter} dishes to display`}
              </div>
            </div>
          ) : (
            filteredDishes.map((dish, index) => (
              <article
                key={dish.dishId}
                className={`dish-card ${flashIds.has(dish.dishId) ? "dish-card--flash" : ""}`}
                style={{ animationDelay: `${index * 50}ms` }}
                id={`dish-card-${dish.dishId}`}
              >
                <div className="dish-card__image-wrapper">
                  <img
                    className="dish-card__image"
                    src={dish.imageUrl}
                    alt={dish.dishName}
                    loading="lazy"
                  />
                  <div className="dish-card__image-overlay" />
                  <span
                    className={`dish-card__badge ${
                      dish.isPublished
                        ? "dish-card__badge--published"
                        : "dish-card__badge--unpublished"
                    }`}
                  >
                    {dish.isPublished ? "Published" : "Unpublished"}
                  </span>
                </div>

                <div className="dish-card__body">
                  <div className="dish-card__info">
                    <h2 className="dish-card__name">{dish.dishName}</h2>
                    <span className="dish-card__id">ID: {dish.dishId}</span>
                  </div>

                  <label
                    className={`toggle ${togglingIds.has(dish.dishId) ? "toggle--loading" : ""}`}
                    id={`toggle-${dish.dishId}`}
                    title={
                      dish.isPublished
                        ? "Click to unpublish"
                        : "Click to publish"
                    }
                  >
                    <input
                      className="toggle__input"
                      type="checkbox"
                      checked={dish.isPublished}
                      onChange={() => handleToggle(dish.dishId)}
                      disabled={togglingIds.has(dish.dishId)}
                    />
                    <span className="toggle__track" />
                    <span className="toggle__thumb" />
                  </label>
                </div>
              </article>
            ))
          )}
        </div>
      )}

      {/* WebSocket Status */}
      <div
        className={`ws-status ws-status--${wsStatus}`}
        id="ws-status"
        title={`WebSocket: ${wsStatus}`}
      >
        <span className="ws-status__dot" />
        <span>
          {wsStatus === "connected"
            ? "Live"
            : wsStatus === "connecting"
              ? "Connecting..."
              : "Offline"}
        </span>
      </div>

      {/* Toast Notification */}
      {toast && (
        <div className="toast" id="toast-notification">
          {toast}
        </div>
      )}
    </main>
  );
}
