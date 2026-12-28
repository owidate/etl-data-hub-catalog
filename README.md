# Enterprise Data Hub ETL Catalog

1,000 job definitions: 10 domains (including mediation and Siebel CRM) x 10 entities x 10 load patterns.

Flow: sources > staging > EDH > data marts

The jobs share one Python engine with synthetic sample data. The DataStage notes are designs only, not exported or tested DataStage jobs.

## Run
```bash
python run.py
python run.py jobs/mediation/voice_cdr/scd2
```

## AI note
AI tools were used to help write the code in this project.
