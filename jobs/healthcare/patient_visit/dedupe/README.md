# healthcare_patient_visit_dedupe

Keep the latest row per key.

DataStage design (not a DataStage export): Sequential File > Sort > Remove Duplicates > DB2 Connector
