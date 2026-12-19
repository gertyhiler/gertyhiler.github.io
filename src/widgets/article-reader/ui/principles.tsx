import ReactMarkdown from "react-markdown";
import styles from "./principles.module.css";

export function Principles({
  body,
  contents,
}: {
  body: string;
  contents: string;
}) {
  const [intro, ...chapters] = body.split(/^## /m);
  const sections = chapters.map((chapter, index) => {
    const [heading, ...lines] = chapter.split("\n");
    return { id: `chapter-${index + 1}`, heading, text: lines.join("\n") };
  });
  return (
    <>
      <ReactMarkdown>{intro}</ReactMarkdown>
      <nav className={styles["contents"]} aria-label={contents}>
        <p>{contents}</p>
        <ol>
          {sections.map(({ id, heading }) => (
            <li key={id}>
              <a href={`#${id}`}>{heading}</a>
            </li>
          ))}
        </ol>
      </nav>
      {sections.map(({ id, heading, text }) => (
        <section key={id} className={styles["chapter"]}>
          <h2 id={id}>{heading}</h2>
          <ReactMarkdown>{text}</ReactMarkdown>
        </section>
      ))}
    </>
  );
}
