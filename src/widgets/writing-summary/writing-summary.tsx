import { dictionaries, type Locale } from "@/shared/lib/i18n";
import { SiteLink as Link } from "@/shared/ui/site-link";
import { articleCatalog } from "@/entity/article";
import styles from "./writing-summary.module.css";

const writingSlugs = [
  "project-harness-principles",
  "agent-context",
  "skillsx",
  "link-router",
] as const;

export function WritingSummary({ locale }: { locale: Locale }) {
  const articles = articleCatalog[locale];
  return (
    <section
      className={styles["section"] + " " + styles["content"]}
      id="writing"
    >
      <h2>{dictionaries[locale].writing}</h2>
      {writingSlugs.map((slug) => (
        <div className={styles["note"]} key={slug}>
          <Link
            className={styles["note-link"]}
            href={`/${locale}/writing/${slug}/`}
          >
            {articles[slug].title}
            <span aria-hidden="true"> ↗</span>
          </Link>
          <p>{articles[slug].summary}</p>
        </div>
      ))}
    </section>
  );
}
