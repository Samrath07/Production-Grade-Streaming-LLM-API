import { env } from "../config/env";

type ApiErrorBody = { detail?: unknown; message?: unknown };

function getErrorMessage(body: ApiErrorBody, fallback: string): string {
  if (typeof body.detail === "string") return body.detail;
  if (typeof body.message === "string") return body.message;
  if (Array.isArray(body.detail)) {
    return body.detail
      .map((item) => typeof item?.msg === "string" ? item.msg : "Invalid input")
      .join(". ");
  }
  return fallback;
}

export async function apiRequest<T>(path: string, payload: unknown): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`${env.apiBaseUrl}${path}`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(payload),
    });
  } catch {
    throw new Error("Unable to reach the server. Check your connection and try again.");
  }

  const raw = await response.text();
  let body: ApiErrorBody = {};
  if (raw) {
    try { body = JSON.parse(raw) as ApiErrorBody; }
    catch { body = { message: raw }; }
  }

  if (!response.ok) {
    const fallback = response.status === 409
      ? "An account with this email already exists."
      : response.status === 401
        ? "Your email or password is incorrect."
        : `Request failed (${response.status}). Please try again.`;
    throw new Error(getErrorMessage(body, fallback));
  }

  return body as T;
}
