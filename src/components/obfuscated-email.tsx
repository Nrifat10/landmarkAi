"use client";

import { company } from "@/lib/data";
import { cn } from "@/lib/utils";

interface ObfuscatedEmailProps {
  className?: string;
  subject?: string;
  /** Optional custom display content; defaults to the HTML-entity-encoded email. */
  children?: React.ReactNode;
}

/**
 * Email link that never exposes the address in the HTML source.
 *
 * Anti-scrape design:
 *  - Visible text is rendered through HTML entities (company.emailEncoded),
 *    so the raw "contacts@landmarkintergulf.com" string never appears in the DOM text.
 *  - The href is "#" (not a mailto:), and the real mailto URL is assembled
 *    at click time in JS — so harvesters that scrape href attributes find
 *    nothing. Matches the pattern already used in the site footer.
 *
 * Use this everywhere a clickable company email is needed.
 */
export function ObfuscatedEmail({
  className,
  subject,
  children,
}: ObfuscatedEmailProps) {
  const mailto = `mailto:${company.emailUser}@${company.emailDomain}${
    subject ? `?subject=${encodeURIComponent(subject)}` : ""
  }`;
  return (
    <a
      href="#"
      onClick={(e) => {
        e.preventDefault();
        window.location.href = mailto;
      }}
      className={cn("cursor-pointer", className)}
      aria-label="Email Landmark Inter Gulf"
    >
      {children ?? (
        <span dangerouslySetInnerHTML={{ __html: company.emailEncoded }} />
      )}
    </a>
  );
}
