import re

def clean_ddl_for_pglite(ddl: str) -> str:
    # Replace vector column types with TEXT
    ddl = re.sub(r'VECTOR\([^)]+\)', 'TEXT', ddl)
    
    # Remove GIN indexes
    ddl = re.sub(r'\bGIN\s*\([^)]+\)\s*', '', ddl)
    
    # Simplify constraint names by removing the 'CONSTRAINT' keyword
    ddl = re.sub(r'\bCONSTRAINT\s+(\w+)\s*', r'\1', ddl)
    
    # Remove PostgreSQL-specific column constraints like '::text'
    ddl = re.sub(r':\:\:text', '', ddl)
    
    # Convert TIMESTAMP WITH TIME ZONE to TIMESTAMP
    ddl = re.sub(r'TIMESTAMP WITH TIME ZONE', 'TIMESTAMP', ddl)
    
    # Replace SERIAL and BIGSERIAL types with INTEGER
    ddl = re.sub(r'\b(SERIAL|BIGSERIAL)\b', 'INTEGER', ddl)
    
    # Filter out lines containing unsupported PostgreSQL features
    unsupported_features = ['GIN', 'GIST', 'TSVECTOR', 'TO_TSVECTOR', 'PG_TRGM', 'BTREE_GIN', 'BTREE_GIST']
    for feature in unsupported_features:
        ddl = re.sub(r'\b' + re.escape(feature) + r'\s*\([^)]+\)\s*', '', ddl)
    
    return ddl