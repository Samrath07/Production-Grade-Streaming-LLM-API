import { LogOut, Orbit, ShieldCheck } from "lucide-react";
import { useNavigate } from "react-router-dom";
import { authStorage } from "../auth/auth.storage";

export function WorkspacePage() {
  const navigate = useNavigate();
  const email = authStorage.getEmail() ?? "Your account";

  function signOut() {
    authStorage.clear();
    navigate("/login", { replace: true });
  }

  return (
    <main className="workspace">
      <header className="workspace-header">
        <div className="brand"><span className="brand-symbol"><Orbit size={20} /></span><span>orbit<span className="brand-period">.</span></span></div>
        <button className="signout-button" onClick={signOut}><LogOut size={16} /> Sign out</button>
      </header>
      <section className="workspace-card">
        <div className="workspace-icon"><ShieldCheck size={25} /></div>
        <span className="form-kicker">AUTHENTICATION COMPLETE</span>
        <h1>You're in.</h1>
        <p>Signed in as <strong>{email}</strong>. Your workspace is ready for the next feature.</p>
        <span className="workspace-caption">This is a starter landing page. Replace it with your application dashboard.</span>
      </section>
    </main>
  );
}
