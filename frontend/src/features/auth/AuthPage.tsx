import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import {
  ArrowRight,
  Check,
  Eye,
  EyeOff,
  LockKeyhole,
  Mail,
  ShieldCheck,
  Sparkles,
  Zap,
} from "lucide-react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { BrandMark } from "../../components/BrandMark";
import { authService } from "./auth.service";
import { authStorage } from "./auth.storage";
import {
  loginSchema,
  registerSchema,
  type LoginFormValues,
  type RegisterFormValues,
} from "./auth.schemas";

type Mode = "login" | "register";

export function AuthPage({ mode }: { mode: Mode }) {
  const isRegister = mode === "register";
  const navigate = useNavigate();
  const [showPassword, setShowPassword] = useState(false);
  const [serverError, setServerError] = useState("");
  const [successMessage, setSuccessMessage] = useState("");

  const form = useForm<LoginFormValues | RegisterFormValues>({
    resolver: zodResolver(isRegister ? registerSchema : loginSchema),
    defaultValues: { email: "", password: "" },
  });

  const submit = form.handleSubmit(async (values) => {
    setServerError("");
    setSuccessMessage("");
    try {
      if (isRegister) {
        const result = await authService.register(values as RegisterFormValues);
        setSuccessMessage(
          result.message ||
            "Your account has been created. Sign in to continue.",
        );
        form.reset({ email: values.email, password: "" });
      } else {
        const result = await authService.login(values as LoginFormValues);
        authStorage.save(result.access_token, result.email);
        navigate("/app", { replace: true });
      }
    } catch (error) {
      setServerError(
        error instanceof Error
          ? error.message
          : "Something went wrong. Please try again.",
      );
    }
  });

  const emailError = form.formState.errors.email?.message;
  const passwordError = form.formState.errors.password?.message;

  return (
    <main className="auth-shell">
      <section className="visual-panel" aria-label="Orbit product introduction">
        <div className="visual-grid" />
        <div className="visual-glow visual-glow-one" />
        <div className="visual-glow visual-glow-two" />
        <div className="visual-content">
          <BrandMark />
          <div className="visual-copy">
            <div className="eyebrow">
              <span className="eyebrow-dot" /> YOUR WORKSPACE, IN FOCUS
            </div>
            <h1>
              Make room for
              <br />
              <span>what matters.</span>
            </h1>
            <p>
              A calmer space to bring your ideas, work, and momentum together.
            </p>
          </div>
          <div className="orbit-art" aria-hidden="true">
            <div className="orbit-ring ring-one" />
            <div className="orbit-ring ring-two" />
            <div className="orbit-ring ring-three" />
            <div className="orbit-core">
              <Sparkles size={31} />
            </div>
            <span className="orbit-node node-one">
              <Zap size={15} />
            </span>
            <span className="orbit-node node-two">
              <Check size={16} />
            </span>
            <span className="orbit-node node-three">
              <LockKeyhole size={14} />
            </span>
          </div>
          <div className="visual-foot">
            <div className="trust-icon">
              <ShieldCheck size={17} />
            </div>
            <span>Designed for focus. Built with care.</span>
            <span className="visual-foot-line" />
            <span className="visual-foot-index">01 / 02</span>
          </div>
        </div>
      </section>

      <section className="form-panel">
        <div className="mobile-brand">
          <BrandMark />
        </div>
        <div className="form-wrap">
          <div className="form-heading">
            <div className="form-kicker">
              {isRegister ? "GET STARTED" : "WELCOME BACK"}
            </div>
            <h2>{isRegister ? "Create your account" : "Sign in to Orbit"}</h2>
            <p>
              {isRegister
                ? "A more focused way to work starts here."
                : "Good to see you again. Let's pick up where you left off."}
            </p>
          </div>

          <div
            className="auth-switch"
            role="tablist"
            aria-label="Authentication"
          >
            <Link
              to="/login"
              role="tab"
              aria-selected={!isRegister}
              className={!isRegister ? "active" : ""}
            >
              Sign in
            </Link>
            <Link
              to="/register"
              role="tab"
              aria-selected={isRegister}
              className={isRegister ? "active" : ""}
            >
              Create account
            </Link>
          </div>

          {successMessage && (
            <div className="notice notice-success" role="status">
              <Check size={17} />
              {successMessage} <Link to="/login">Sign in</Link>
            </div>
          )}
          {serverError && (
            <div className="notice notice-error" role="alert">
              {serverError}
            </div>
          )}

          <form className="auth-form" onSubmit={submit} noValidate>
            <div className="field">
              <label htmlFor="email">Email address</label>
              <div className={`input-wrap ${emailError ? "has-error" : ""}`}>
                <Mail size={18} className="input-icon" />
                <input
                  id="email"
                  type="email"
                  autoComplete="email"
                  placeholder="you@example.com"
                  aria-invalid={Boolean(emailError)}
                  {...form.register("email")}
                />
              </div>
              {emailError && <span className="field-error">{emailError}</span>}
            </div>

            <div className="field">
              <div className="label-row">
                <label htmlFor="password">Password</label>
                {!isRegister && (
                  <span className="label-hint">Keep it secure</span>
                )}
              </div>
              <div className={`input-wrap ${passwordError ? "has-error" : ""}`}>
                <LockKeyhole size={18} className="input-icon" />
                <input
                  id="password"
                  type={showPassword ? "text" : "password"}
                  autoComplete={
                    isRegister ? "new-password" : "current-password"
                  }
                  placeholder={
                    isRegister ? "At least 8 characters" : "Enter your password"
                  }
                  aria-invalid={Boolean(passwordError)}
                  {...form.register("password")}
                />
                <button
                  className="password-toggle"
                  type="button"
                  onClick={() => setShowPassword((value) => !value)}
                  aria-label={showPassword ? "Hide password" : "Show password"}
                >
                  {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
                </button>
              </div>
              {passwordError && (
                <span className="field-error">{passwordError}</span>
              )}
            </div>

            <button
              className="submit-button"
              type="submit"
              disabled={form.formState.isSubmitting}
            >
              <span>
                {form.formState.isSubmitting
                  ? isRegister
                    ? "Creating account…"
                    : "Signing in…"
                  : isRegister
                    ? "Create account"
                    : "Sign in"}
              </span>
              {!form.formState.isSubmitting && <ArrowRight size={18} />}
              {form.formState.isSubmitting && (
                <span className="button-spinner" />
              )}
            </button>
          </form>

          <div className="form-divider">
            <span /> <small>SECURE ACCESS</small> <span />
          </div>
          <div className="security-note">
            <ShieldCheck size={16} />
            <span>Your credentials are transmitted securely.</span>
          </div>
          <p className="legal-copy">
            By continuing, you agree to use Orbit responsibly and keep your
            account credentials private.
          </p>
        </div>
        <footer className="form-footer">
          <span>© {new Date().getFullYear()} Orbit</span>
          <span>Thoughtfully built for better work.</span>
        </footer>
      </section>
    </main>
  );
}
