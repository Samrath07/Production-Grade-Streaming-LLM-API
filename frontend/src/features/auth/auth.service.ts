import { env } from "../../config/env";
import { apiRequest } from "../../lib/api";
import type { LoginPayload, LoginResponse, RegisterPayload, RegisterResponse } from "../../types/auth";

export const authService = {
  register: (payload: RegisterPayload) =>
    apiRequest<RegisterResponse>(env.registerPath, payload),
  login: (payload: LoginPayload) =>
    apiRequest<LoginResponse>(env.loginPath, payload),
};
