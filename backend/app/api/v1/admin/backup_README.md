## Backup & Recovery System

- Daily automated DB backup (gzip, /backups or S3).
- Manual trigger: `POST /admin/backup/trigger`
- List backups: `GET /admin/backup/list`
- One-click restore: `POST /admin/backup/restore/{backup_id}` (with safety checks)
- Notification sent on completion/failure.
- Backup logs recorded in `backup_logs` table.