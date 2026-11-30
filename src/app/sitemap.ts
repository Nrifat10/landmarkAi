import type { MetadataRoute } from "next";
import { services } from "@/lib/data";

export default function sitemap(): MetadataRoute.Sitemap {
  const base = "https://www.landmarkgulf.com";
  const lastModified = new Date();
  const monthly = { lastModified, changeFrequency: "monthly" as const };
  const daily = { lastModified, changeFrequency: "daily" as const };

  const routes: MetadataRoute.Sitemap = [
    { url: base, ...daily, priority: 1.0 },
    { url: `${base}/about`, ...monthly, priority: 0.9 },
    { url: `${base}/aramco-vendor`, ...monthly, priority: 0.8 },
    { url: `${base}/projects`, ...monthly, priority: 0.9 },
    { url: `${base}/contact`, ...monthly, priority: 0.8 },
    { url: `${base}/privacy-policy`, ...monthly, priority: 0.3 },
    { url: `${base}/terms-of-service`, ...monthly, priority: 0.3 },
  ];

  // Add all service pages
  services.forEach((s) => {
    routes.push({
      url: `${base}/services/${s.slug}`,
      ...monthly,
      priority: 0.8,
    });
  });

  // NOTE: /jobs and /jobs/[slug] pages were removed from the public site.
  // Old URLs 301-redirect to / so Google drops them from the index naturally.
  // They are intentionally NOT listed here so the sitemap only carries live URLs.

  return routes;
}
