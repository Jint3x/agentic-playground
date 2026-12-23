# What was removed before publishing

The files here are copies of the saved originals. No measured value, slide, answer or text by the models was changed, other than the replacements below.

| Removed | Replaced with |
| --- | --- |
| Text by Claude Code itself: its built-in system prompt, tool descriptions, and notes it adds to requests | A short note with what it was and how long |
| Ids of sessions, messages, requests, tool calls, events, tasks and runs | Counted names such as `tool-004`. The same id has the same name within one presentation, so calls and results still match |
| Device ids, connection ports and links to private pages | A short note, or nothing |
| Names, chat labels and local times in the notes | Neutral wording, and times in UTC |
| Folder paths, addresses and names of the machines | General ones, such as `/work/` |
| How much of the account's usage limits was used | A short note |
| `signature` fields: unreadable code that the API adds to thinking | `[left out]` |
| Origin tags that a file service had added to pictures, also inside the PowerPoint files | Nothing. The pictures themselves are unchanged |

## Also left out of the skill series

- The builders' own session logs and copies of their work folders. The full requests and replies are here instead.
- The Office file schemas that come with the skill. They are part of the [original](https://github.com/anthropics/skills/tree/main/skills/pptx).
- The general tools for running sealed containers, as in the first series.

## Changed form

- Compressed files are unpacked, so everything can be read here.
- Pictures inside requests are saved once as files, and the requests name the file. `(repository)` in front of a path means it starts at this folder.
- The builders' work folders held only the photos and the finished presentation, so they aren't repeated.
- The fingerprints of the photos in `settings.json` belong to the photos as published here.

No login token or key was in any of the files. After cleaning, a second search with separate code went through all files again, including the parts of PowerPoint and PDF files and the details stored in pictures.
