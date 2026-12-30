const trimTrailingSlash = (value: string) => value.replace(/\/+$/, "");

export const env = {
  apiBaseUrl: trimTrailingSlash(import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000"),
  registerPath: import.meta.env.VITE_REGISTER_PATH ?? "/register",
  loginPath: import.meta.env.VITE_LOGIN_PATH ?? "/login",
};
