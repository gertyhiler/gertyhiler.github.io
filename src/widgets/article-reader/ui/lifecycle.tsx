import ReactMarkdown from "react-markdown";
import styles from "./lifecycle.module.css";

// Keep the article readable as plain Markdown. Inside the marked region,
// level two headings group steps and each numbered level three heading
// supplies the stable fragment used by links in both translations.
export function Lifecycle({ body }: { body: string }) {
  const [intro, map, outro] = body.split("<!-- lifecycle -->");
  if (!map || !outro) throw new Error("Expected a lifecycle section");
  const phases = map
    .trim()
    .split(/^## /m)
    .slice(1)
    .map((section) => {
      const [label, ...steps] = section.split(/^### /m);
      return {
        label: label.trim(),
        steps: steps.map((step) => {
          const [title, ...lines] = step.split("\n");
          const [number, name] = title.split(" · ");
          return { number, name, description: lines.join("\n") };
        }),
      };
    });
  return (
    <>
      <ReactMarkdown>{intro}</ReactMarkdown>
      <div className={styles["map"]}>
        <ol className={styles["route"]}>
          {phases.map(({ label, steps }) => (
            <li key={label}>
              <a href={`#step-${steps[0].number}`}>
                <span>
                  {steps[0].number}–{steps[steps.length - 1].number}
                </span>
                {label}
              </a>
            </li>
          ))}
        </ol>
        {phases.map(({ label, steps }) => (
          <section key={label}>
            <h3>{label}</h3>
            {steps.map(({ number, name, description }) => (
              <details key={number} open={number === "01"}>
                <summary>
                  <span>{number}</span>
                  {name}
                </summary>
                <div id={`step-${number}`} className={styles["body"]}>
                  <ReactMarkdown>{description}</ReactMarkdown>
                </div>
              </details>
            ))}
          </section>
        ))}
      </div>
      <ReactMarkdown>{outro}</ReactMarkdown>
    </>
  );
}
