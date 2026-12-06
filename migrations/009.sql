-- Preserve all existing commercial terms, which use annual delivery.
ALTER TABLE trade_terms ADD COLUMN delivery_mode TEXT NOT NULL DEFAULT 'annual' CHECK(delivery_mode IN ('annual','gift','swap'));
ALTER TABLE political_changes ADD COLUMN religion_definition TEXT;
CREATE TABLE fictional_religions(world_id TEXT NOT NULL,entity_id TEXT NOT NULL,name TEXT NOT NULL,description TEXT NOT NULL,rules TEXT NOT NULL,decision_id TEXT NOT NULL REFERENCES decisions(id),PRIMARY KEY(world_id,entity_id,name),FOREIGN KEY(world_id,entity_id) REFERENCES world_countries(world_id,entity_id));
CREATE TABLE autonomy_requests(world_id TEXT NOT NULL,subject TEXT NOT NULL,fraction REAL NOT NULL CHECK(fraction>=0 AND fraction<=0.25),status TEXT NOT NULL CHECK(status IN ('proposed','accepted','rejected','cancelled')),PRIMARY KEY(world_id,subject),FOREIGN KEY(world_id,subject) REFERENCES dependencies(world_id,subject));
