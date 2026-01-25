-- SQL Schema for ML Discord Bot Metrics
-- For use with PostgreSQL

CREATE TABLE IF NOT EXISTS training_metrics (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    step INTEGER,
    metrics JSONB
);

-- Index for faster querying
CREATE INDEX IF NOT EXISTS idx_metrics_timestamp ON training_metrics(timestamp);
CREATE INDEX IF NOT EXISTS idx_metrics_step ON training_metrics(step);
