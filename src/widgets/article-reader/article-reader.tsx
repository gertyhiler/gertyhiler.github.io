import "server-only";
import { SiteLink as Link } from "@/shared/ui/site-link";
import ReactMarkdown from "react-markdown";
import { dictionaries, type Locale } from "@/shared/lib/i18n";
import { readArticle } from "@/entity/article/index.server";
import { articleCatalog, type ArticleSlug } from "@/entity/article";
import { Lifecycle } from "./ui/lifecycle";
import { Principles } from "./ui/principles";
import styles from "./article-reader.module.css";
// Documented widget/entity exception: this widget owns static content prefetch.
export async function ArticleReader({
  locale,
  slug,
}: {
  locale: Locale;
  slug: ArticleSlug;
}) {
  const t = dictionaries[locale];
  const article = await readArticle(locale, slug);
  const work = article.kind === "work";
  const nextSlug =
    slug === "agent-context"
      ? "project-harness-principles"
      : work || slug === "project-harness-principles"
        ? "agent-context"
        : "nextjs-performance";
  const next = articleCatalog[locale][nextSlug];
  return (
    <article className={styles["article"]}>
      <Link className={styles["back"]} href={`/${locale}/`}>
        ← {t.back}
      </Link>
      <header className={styles["article-header"]}>
        <p className="eyebrow">
          {work
            ? `${article.company ? article.company + " · " : ""}${t.caseType}`
            : t.articleType}
        </p>
        <h1>{article.title}</h1>
        <p className={styles["summary"]}>{article.summary}</p>
        {article.draft && <p className={styles["draft"]}>{t.draft}</p>}
      </header>
      <div className={styles["prose"]}>
        {slug === "agent-context" ? (
          <Lifecycle body={article.body} />
        ) : slug === "project-harness-principles" ? (
          <Principles body={article.body} contents={t.contents} />
        ) : (
          <ReactMarkdown>{article.body}</ReactMarkdown>
        )}
      </div>
      <aside className={styles["read-next"]}>
        <p className="meta">{t.next}</p>
        <Link href={`/${locale}/${next.kind}/${nextSlug}/`}>
          {next.title} →
        </Link>
      </aside>
    </article>
  );
}
