from typing import *
import re

def clean_ddl_for_pglite(ddl: str) -> str:
    cleaned_ddl = ddl.replace('vector', 'TEXT')
    cleaned_ddl = cleaned_ddl.replace('GIN', '')
    cleaned_ddl = cleaned_ddl.replace('CONSTRAINT', '')
    cleaned_ddl = cleaned_ddl.replace('::text', '')
    cleaned_ddl = cleaned_ddl.replace('TIMESTAMP WITH TIME ZONE', 'TIMESTAMP')
    cleaned_ddl = cleaned_ddl.replace('SERIAL', 'INTEGER')
    cleaned_ddl = cleaned_ddl.replace('BIGSERIAL', 'INTEGER')

    # Filter out unsupported PostgreSQL features
    cleaned_ddl = re.sub(r'\b(GIN|GIST|TSVECTOR|TO_TSVECTOR|PG_TRGM|BTREE_GIN|BTREE_GIST)\b', '', cleaned_ddl)

    return cleaned_ddl