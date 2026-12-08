# DRAB One-way Document Backup

## Scope
This first release backs up exactly one allow-listed Markdown file:

`docs/DRAB/DRAB-Digital-Ecosystem-and-Skills-Roadmap.md`

Direction: GitHub → Box / Dropbox / OneDrive. It never downloads cloud changes,
deletes files, moves folders, recursively mirrors directories, or handles patient
records or clinical images. A same-name target is updated as a new version/overwrite
only for this one named roadmap file.

Notion remains managed through the connected Notion workspace in ChatGPT in this
release; the GitHub Actions runner does not inherit ChatGPT's OAuth connection.

## GitHub repository secrets

Configure only the destinations you intend to enable under:
Repository → Settings → Secrets and variables → Actions.

| Secret | Required value |
|---|---|
| `BOX_ACCESS_TOKEN` | Box developer access token with write access to the DRAB folder |
| `BOX_FOLDER_ID` | `445254028389` (already-created DRAB Box folder) |
| `DROPBOX_ACCESS_TOKEN` | Dropbox OAuth access token with files.content.write and files.metadata.read |
| `DROPBOX_FOLDER_PATH` | Exact existing Dropbox folder path, e.g. `/02 - المشاريع/DRAB - عيادة القدم السكري` |
| `ONEDRIVE_ACCESS_TOKEN` | Microsoft Graph access token with Files.ReadWrite |
| `ONEDRIVE_FOLDER_PATH` | Existing folder path relative to OneDrive root |

Do not commit tokens, passwords, patient data, or private keys to the repository.
Use short-lived credentials where possible and rotate them regularly.

## Run
- Pushes affecting the allow-listed Markdown file trigger a backup.
- Manual run: Actions → DRAB document backup → Run workflow; set
  `confirm_sync=true`.
- Targets without a configured token are skipped. Any configured target failure
  fails the workflow, while successful targets are reported in the run log.

## Notion
Use the Notion connector to update the existing roadmap page after changes to the
GitHub source. Do not create a new Notion page for every sync. The page to maintain:
https://www.notion.so/430dc8c1ad23815a897be5a1dfeb4af0

## Safety and limitations
- This is a document backup workflow, not a bidirectional synchronization engine.
- Only the roadmap file is in scope. Other repository files are not uploaded.
- Dropbox and OneDrive destination folders must exist before running.
- OneDrive's simple upload endpoint is intended for small files (up to 4 MB).
- The workflow does not publish social posts or send Telegram messages.
