-- Geographic demographic reference, never automatically written to simulated indicators.
CREATE TABLE geographic_indicators(epoch INTEGER NOT NULL,entity_id TEXT NOT NULL,metric TEXT NOT NULL,value REAL NOT NULL,unit TEXT NOT NULL,source TEXT NOT NULL,notes TEXT NOT NULL,PRIMARY KEY(epoch,entity_id,metric),FOREIGN KEY(epoch,entity_id) REFERENCES historical_entities(epoch,id));
