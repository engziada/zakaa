CREATE TABLE IF NOT EXISTS erp360_trial_requests (
  id TEXT PRIMARY KEY,
  email_key TEXT NOT NULL UNIQUE,
  details TEXT NOT NULL,
  created_at INTEGER NOT NULL,
  verify_hash TEXT NOT NULL,
  verify_expires INTEGER NOT NULL,
  verified_at INTEGER,
  verify_message_id TEXT,
  admin_message_id TEXT,
  whatsapp_status TEXT NOT NULL DEFAULT 'not_sent',
  whatsapp_message_id TEXT
);
