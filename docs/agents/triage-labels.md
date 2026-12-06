# Triage labels

The installed `triage` skill uses the default role-to-label mapping.

| Role              | GitHub label      | Meaning                                 |
| ----------------- | ----------------- | --------------------------------------- |
| Maintainer triage | `needs-triage`    | Maintainer needs to evaluate the issue  |
| Reporter input    | `needs-info`      | Waiting for reporter information        |
| Agent handoff     | `ready-for-agent` | Ready for an agent to implement         |
| Human handoff     | `ready-for-human` | Ready for a person to implement         |
| Declined          | `wontfix`         | Maintainer declined to pursue the issue |

Use `bug` and `enhancement` for the categories. The repository currently has
these categories and `wontfix`. Live triage with the remaining states needs
their corresponding labels to be created in an authorized tracker change.
Check the live labels and issue state before applying a transition.
