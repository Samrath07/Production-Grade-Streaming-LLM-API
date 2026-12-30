import { z } from "zod";

const email = z.string().trim().email("Enter a valid email address.");
const password = z.string().min(1, "Password is required.");

export const loginSchema = z.object({ email, password });
export const registerSchema = z.object({
  email,
  password: password.min(8, "Use at least 8 characters for your password."),
});

export type LoginFormValues = z.infer<typeof loginSchema>;
export type RegisterFormValues = z.infer<typeof registerSchema>;
