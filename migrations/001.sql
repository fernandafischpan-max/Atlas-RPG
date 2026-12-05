CREATE TABLE users(id TEXT PRIMARY KEY, email TEXT NOT NULL UNIQUE COLLATE NOCASE, password_hash TEXT NOT NULL, created_at INTEGER NOT NULL);
CREATE TABLE sessions(token_hash TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE, expires_at INTEGER NOT NULL);
CREATE INDEX sessions_expiry ON sessions(expires_at);
CREATE TABLE worlds(id TEXT PRIMARY KEY, name TEXT NOT NULL, owner_id TEXT NOT NULL REFERENCES users(id), visibility TEXT NOT NULL CHECK(visibility IN ('public','private')), access_hash TEXT, epoch INTEGER NOT NULL CHECK(epoch IN (1914,1933,1962,2000)), current_year INTEGER NOT NULL, year_seconds INTEGER NOT NULL CHECK(year_seconds BETWEEN 60 AND 31536000), paused INTEGER NOT NULL DEFAULT 0 CHECK(paused IN (0,1)), created_at INTEGER NOT NULL, CHECK((visibility='private' AND access_hash IS NOT NULL) OR (visibility='public' AND access_hash IS NULL)));
CREATE UNIQUE INDEX world_access_hash ON worlds(access_hash) WHERE access_hash IS NOT NULL;
CREATE TABLE members(world_id TEXT NOT NULL REFERENCES worlds(id) ON DELETE CASCADE, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE, joined_at INTEGER NOT NULL, PRIMARY KEY(world_id,user_id));
CREATE TABLE audit(id INTEGER PRIMARY KEY, world_id TEXT NOT NULL REFERENCES worlds(id) ON DELETE CASCADE, actor_id TEXT REFERENCES users(id), action TEXT NOT NULL, created_at INTEGER NOT NULL);
