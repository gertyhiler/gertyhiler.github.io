## Route the link before Chrome opens it

I keep separate Chrome profiles for work and personal browsing. A work link from Mail or Slack can open in a profile where I have no work session. I built [Link Router](https://github.com/gertyhiler/link-router) to make that choice at the point where macOS opens the link.

Link Router runs in the menu bar. Once I select it as the default browser, it receives the URL, compares the hostname against the rules, and opens Chrome with the chosen profile. The first matching rule wins. Unmatched links use the default profile.

## Start with one work domain

This TOML rule routes `work.example` and its subdomains to a work profile.

```toml
[browser]
bundle_id = "com.google.Chrome"
default_profile_directory = "Default"

[[rules]]
profile_directory = "Profile 2"
domains = ["work.example"]
```

Chrome shows the profile directory at `chrome://version`. Use the last part of **Profile Path**, which can differ from the display name. If only one hostname belongs in the work profile, use an exact-host rule. Put specific rules before broader rules when their matches overlap.

## Check the result before saving

In Settings, paste a URL into **Check URL** to preview how the current draft rules handle it. Save once the expected profile appears. The [repository README](https://github.com/gertyhiler/link-router) shows the app opening a work link and includes the local build instructions.
