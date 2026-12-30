import { Navigate, Outlet } from "react-router-dom";
import { authStorage } from "../features/auth/auth.storage";

export function ProtectedRoute() {
  return authStorage.getToken() ? <Outlet /> : <Navigate to="/login" replace />;
}
