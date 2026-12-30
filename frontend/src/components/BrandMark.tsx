import { Orbit } from "lucide-react";

export function BrandMark() {
  return (
    <a className="brand" href="/login" aria-label="Orbit home">
      <span className="brand-symbol"><Orbit size={20} strokeWidth={2.2} /></span>
      <span>orbit<span className="brand-period">.</span></span>
    </a>
  );
}
