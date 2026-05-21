import os
import zipfile
import tempfile
import uuid
from services.reconciliation.scanner import scan_zip
from services.reconciliation.file_tree import extract_requested_scopes, analyze_file
from services.reconciliation.inspector import inspect_file

# Create a zip of sample_repo
base = os.path.dirname(__file__)
repo_dir = os.path.join(base, 'sample_repo')
zip_path = os.path.join(base, 'sample_repo.zip')
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk(repo_dir):
        for f in files:
            full = os.path.join(root, f)
            arc = os.path.relpath(full, repo_dir)
            zf.write(full, arc)

print('Created zip:', zip_path)

# Run scanner
with open(zip_path, 'rb') as f:
    result = scan_zip(f)

print('Scan temporary dir:', result.get('temp_dir'))
print('Valid files:')
for v in result.get('files', []):
    print(' -', v)

json_files = [f for f in result.get('files', []) if os.path.basename(f) == 'appsscript.json']
gs_files = [f for f in result.get('files', []) if f.endswith('.gs')]

scan_id = str(uuid.uuid4())
print('scan_id:', scan_id)

results = []
requested_scopes = set()
if json_files:
    requested_scopes = extract_requested_scopes(json_files[0])

for gs in gs_files:
    analysis = analyze_file(gs, requested_scopes)
    inspection = inspect_file(gs, analysis['used_scopes'])
    file_id = str(uuid.uuid4())
    results.append({'file_id': file_id, 'file_name': os.path.basename(gs), 'path': gs, **analysis, **inspection})
    print('file_id:', file_id, 'file_name:', os.path.basename(gs))

print('\nSummary: files scanned =', len(results))

# Cleanup zip
try:
    os.remove(zip_path)
except Exception:
    pass

# Note: temp_dir left for inspection
