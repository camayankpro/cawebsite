"""Shared site constants (used by build_silo.py and update_sitemap.py)."""
SITE = "https://taxamc.com"

FIRM = {
  "@context": "https://schema.org", "@type": ["ProfessionalService", "AccountingService"], "@id": SITE + "/#business",
  "name": "Agarwal Mayank & Company", "alternateName": ["TaxAMC", "AMC Chartered Accountants"],
  "description": "Chartered Accountants firm in Hapur, Uttar Pradesh providing GST, Income Tax, Company Registration, Audit, ROC Compliance and Financial Advisory services across India.",
  "url": SITE + "/", "logo": SITE + "/og-image.png", "image": SITE + "/og-image.png",
  "telephone": "+91-9045222870", "email": "contact@taxamc.com", "foundingDate": "2013",
  "founder": {"@type": "Person", "name": "CA Mayank Agarwal", "jobTitle": "Chartered Accountant", "worksFor": {"@id": SITE + "/#business"}},
  "sameAs": ["https://share.google/pjvVhKcxdmWRRgKgv"],   # Google Business Profile (owner-supplied 2026-11-21); add LinkedIn / X when they exist
  "address": {"@type": "PostalAddress", "streetAddress": "1097, Surya Vihar, Delhi Road", "addressLocality": "Hapur",
              "addressRegion": "Uttar Pradesh", "postalCode": "245101", "addressCountry": "IN"},
  "geo": {"@type": "GeoCoordinates", "latitude": "28.7295", "longitude": "77.7792"},
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:30", "closes": "19:00"}],
  "areaServed": [{"@type": "City", "name": n} for n in ("Hapur", "Ghaziabad", "Meerut", "Noida", "Bulandshahr", "Amroha")]
                + [{"@type": "AdministrativeArea", "name": "Uttar Pradesh"}, {"@type": "Country", "name": "India"}],
  "knowsAbout": ["GST registration", "GST returns", "GST notices", "Income tax return filing", "Tax audit", "Company registration",
                 "LLP registration", "ROC compliance", "MSME schemes", "Business loans and project reports"],
}
