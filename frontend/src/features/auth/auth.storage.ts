const TOKEN_KEY = "orbit.access_token";
const EMAIL_KEY = "orbit.email";

export const authStorage = {
  save(token: string, email: string) {
    // Session storage limits token persistence to the current browser tab/session.
    sessionStorage.setItem(TOKEN_KEY, token);
    sessionStorage.setItem(EMAIL_KEY, email);
  },
  getToken() {
    return sessionStorage.getItem(TOKEN_KEY);
  },
  getEmail() {
    return sessionStorage.getItem(EMAIL_KEY);
  },
  clear() {
    sessionStorage.removeItem(TOKEN_KEY);
    sessionStorage.removeItem(EMAIL_KEY);
  },
};
