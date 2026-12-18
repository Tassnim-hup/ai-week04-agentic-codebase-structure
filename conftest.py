import os
import tempfile

# Point the app at a throwaway database before main.py is imported, so test runs
# never read or write the developer's links.db. Must run before `from main import app`.
os.environ.setdefault(
    "LINKS_DB_PATH", os.path.join(tempfile.mkdtemp(prefix="links-test-"), "test-links.db")
)
