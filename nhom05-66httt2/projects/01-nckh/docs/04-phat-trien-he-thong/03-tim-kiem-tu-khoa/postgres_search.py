"""PostgreSQL FTS adapter for the schema in WBS 3.2. Requires an existing DB.
DB administrator must enable unaccent in that database. No writes occur here.
"""
from contextlib import closing

SEARCH_SQL = """
WITH request AS (
  SELECT plainto_tsquery('simple', unaccent(%(query)s)) AS tsq
), source AS (
  SELECT d.id, d.title, d.description, d.file_type, c.course_name AS course,
         COALESCE(t.names, ARRAY[]::text[]) AS topics,
         COALESCE(ch.content, '') AS content,
         setweight(to_tsvector('simple', unaccent(coalesce(d.title,''))), 'A') ||
         setweight(to_tsvector('simple', unaccent(coalesce(d.description,'') || ' ' ||
             coalesce(c.course_name,'') || ' ' || coalesce(c.course_code,''))), 'B') ||
         setweight(to_tsvector('simple', unaccent(coalesce(array_to_string(t.names,' '),''))), 'C') ||
         setweight(to_tsvector('simple', unaccent(coalesce(ch.content,''))), 'D') AS vec
  FROM documents d JOIN courses c ON c.id=d.course_id
  LEFT JOIN LATERAL (
    SELECT array_agg(tp.topic_name::text ORDER BY tp.topic_name, tp.id) AS names
    FROM document_topics dt JOIN topics tp ON tp.id=dt.topic_id WHERE dt.document_id=d.id
  ) t ON TRUE
  LEFT JOIN LATERAL (
    SELECT string_agg(dc.chunk_text, ' ' ORDER BY dc.chunk_index) AS content
    FROM document_chunks dc WHERE dc.document_id=d.id
  ) ch ON TRUE
  WHERE d.approval_status='approved'
    AND (%(course)s::bigint IS NULL OR d.course_id=%(course)s::bigint)
    AND (%(topic)s::bigint IS NULL OR EXISTS (
      SELECT 1 FROM document_topics dt WHERE dt.document_id=d.id AND dt.topic_id=%(topic)s::bigint
    ))
)
SELECT id, title, course, topics, file_type, ts_rank(vec, request.tsq, 32) AS score,
       ts_headline('simple', unaccent(concat_ws(' ', title, description, course,
           array_to_string(topics,' '), content)), request.tsq,
           'StartSel=[, StopSel=], MaxWords=36, MinWords=10, MaxFragments=1') AS snippet
FROM source CROSS JOIN request WHERE vec @@ request.tsq
ORDER BY score DESC, id ASC
"""
COURSES_SQL = """SELECT DISTINCT c.id,c.course_name AS name FROM courses c
JOIN documents d ON d.course_id=c.id WHERE d.approval_status='approved'
ORDER BY name,c.id"""
TOPICS_SQL = """SELECT DISTINCT t.id,t.topic_name AS name FROM topics t
JOIN document_topics dt ON dt.topic_id=t.id JOIN documents d ON d.id=dt.document_id
WHERE d.approval_status='approved' ORDER BY name,t.id"""

class PostgresSearch:
    def __init__(self, dsn):
        # Optional and imported only when the PostgreSQL backend is selected.
        import psycopg2
        from psycopg2.extras import RealDictCursor
        self.driver, self.cursor, self.dsn = psycopg2, RealDictCursor, dsn

    def _query(self, statement, params=None):
        with closing(self.driver.connect(self.dsn, connect_timeout=5)) as connection:
            connection.set_session(readonly=True)
            with connection.cursor(cursor_factory=self.cursor) as cur:
                cur.execute(statement, params)
                return [dict(row) for row in cur.fetchall()]

    def search(self, terms, course_id, topic_id):
        # Real bound parameters, not string interpolation of user input.
        return self._query(SEARCH_SQL, {"query":" ".join(terms), "course":course_id, "topic":topic_id})

    def facets(self):
        return {"courses":self._query(COURSES_SQL), "topics":self._query(TOPICS_SQL)}
