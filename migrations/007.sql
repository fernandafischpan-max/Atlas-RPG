-- Additional historical context is reference-only, not a simulated indicator.
CREATE TABLE historical_context (
 epoch INTEGER NOT NULL, entity_id TEXT NOT NULL, metric TEXT NOT NULL,
 reference_year INTEGER NOT NULL, value REAL NOT NULL, unit TEXT NOT NULL,
 source TEXT NOT NULL, confidence TEXT NOT NULL CHECK(confidence IN ('estimate','verified')),
 notes TEXT NOT NULL, PRIMARY KEY(epoch,entity_id,metric,reference_year),
 FOREIGN KEY(epoch,entity_id) REFERENCES historical_entities(epoch,id)
);
