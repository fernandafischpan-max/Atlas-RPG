ALTER TABLE historical_profile_fields RENAME TO historical_profile_fields_old;
CREATE TABLE historical_profile_fields(epoch INTEGER NOT NULL,entity_id TEXT NOT NULL,field TEXT NOT NULL CHECK(field IN ('leader','capital','annualRegime','annualGovernment')),pt TEXT NOT NULL,en TEXT NOT NULL,source TEXT NOT NULL,reference_date TEXT NOT NULL,notes TEXT NOT NULL,PRIMARY KEY(epoch,entity_id,field),FOREIGN KEY(epoch,entity_id) REFERENCES historical_entities(epoch,id));
INSERT INTO historical_profile_fields SELECT * FROM historical_profile_fields_old;
DROP TABLE historical_profile_fields_old;
