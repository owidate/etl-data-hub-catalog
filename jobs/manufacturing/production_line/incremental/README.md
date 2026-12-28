# manufacturing_production_line_incremental

Append rows newer than the latest target date.

DataStage design (not a DataStage export): Sequential File > Filter (watermark parameter) > DB2 Connector (append)
