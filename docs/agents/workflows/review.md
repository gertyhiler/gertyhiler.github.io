# Review

The standard delivery path requires the author to review the final diff. Use optional Codex roles for extra coverage when useful.

## Spec

Compare the changes with the request or linked issue and its acceptance criteria. Confirm where behavior is expected to differ.

## Implementation

Read the diff and its callers. Check static export compatibility, module boundaries and the correctness of both locales. Run the applicable [verification](verification.md).

## Documentation

Check current commands, file paths, anchors and consistency with repository behavior. Update related guidance when a change affects it.

## Accessibility

For changed interactions, check keyboard navigation, visible focus, landmark or label semantics and readable content at the affected viewport.

## Design

Use [DESIGN.md](../../../DESIGN.md) and the accepted pages as the reference. Follow the portfolio browser skill for mobile and desktop widths.

## SEO

When changing public routes or indexable content, verify language, title, description, canonical or alternate URLs when applicable, and visible internal links in the export.
