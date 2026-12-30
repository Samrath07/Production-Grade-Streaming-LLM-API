export interface RegisterPayload {
  email: string;
  password: string;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export interface RegisterResponse {
  message: string;
  user_id: number;
  email: string;
}

export interface LoginResponse {
  access_token: string;
  email: string;
}
