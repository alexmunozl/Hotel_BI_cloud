export type TokenResponse = { access_token: string; token_type: string };

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export function getToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("hotel_bi_token");
}

export function setToken(token: string) {
  localStorage.setItem("hotel_bi_token", token);
}

export function clearToken() {
  localStorage.removeItem("hotel_bi_token");
}

async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  const token = getToken();
  const headers = new Headers(init.headers);

  if (!headers.has("Content-Type") && !(init.body instanceof FormData)) {
    headers.set("Content-Type", "application/json");
  }
  if (token) headers.set("Authorization", `Bearer ${token}`);

  const res = await fetch(`${API_BASE}${path}`, { ...init, headers });
  if (!res.ok) throw new Error(await res.text());
  return (await res.json()) as T;
}

export const api = {
  login: (email: string, password: string) =>
    request<TokenResponse>("/api/auth/login", { method: "POST", body: JSON.stringify({ email, password }) }),
  me: () => request<any>("/api/auth/me"),
  uploads: () => request<any[]>("/api/uploads"),
  datasets: () => request<any[]>("/api/datasets"),
  datasetFields: (datasetKey: string) => request<any[]>(`/api/datasets/${datasetKey}/fields`),
  reportPreview: (payload: any) =>
    request<any>("/api/reports/preview", { method: "POST", body: JSON.stringify(payload) })
};
