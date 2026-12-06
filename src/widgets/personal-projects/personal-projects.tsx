import styles from "./personal-projects.module.css";

const repositories = [
  { name: "Project Harness", slug: "project-harness", key: "harness" },
  { name: "SkillsX", slug: "skillsx", key: "skillsx" },
  { name: "Link Router", slug: "link-router", key: "linkRouter" },
  { name: "lan-share", slug: "lan-share", key: "lan" },
  { name: "dotfiles", slug: "dotfiles", key: "dotfiles" },
] as const;

export function PersonalProjects({
  source,
}: {
  source: { projects: string } & Record<
    (typeof repositories)[number]["key"],
    string
  >;
}) {
  return (
    <section
      className={styles["section"] + " " + styles["content"]}
      id="projects"
    >
      <h2>{source.projects}</h2>
      {repositories.map(({ name, slug, key }) => (
        <div className={styles["project"]} key={slug}>
          <a href={`https://github.com/gertyhiler/${slug}`}>
            {name} <span aria-hidden="true">↗</span>
          </a>
          <p>{source[key]}</p>
        </div>
      ))}
    </section>
  );
}
