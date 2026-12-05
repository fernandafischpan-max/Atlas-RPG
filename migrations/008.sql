-- Bounded cache of reference PNGs; no account or game data changed.
CREATE TABLE IF NOT EXISTS flag_cache(code TEXT PRIMARY KEY CHECK(length(code)=2),png BLOB NOT NULL CHECK(length(png)<=65536));
