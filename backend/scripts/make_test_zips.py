import os
import zipfile

base = os.path.join(os.getcwd(), 'test_zips')
os.makedirs(base, exist_ok=True)

cases = {
    'overprivileged.zip': {
        'appsscript.json': '{"oauthScopes": ["https://www.googleapis.com/auth/drive", "https://www.googleapis.com/auth/spreadsheets"]}',
        'Code.gs': '// Overprivileged sample\nfunction readFile(id) {\n  var file = DriveApp.getFileById(id);\n  Logger.log(file.getName());\n}'
    },
    'underprivileged.zip': {
        'appsscript.json': '{"oauthScopes": ["https://www.googleapis.com/auth/drive"]}',
        'Code.gs': '// Underprivileged sample\nfunction useSheet() {\n  var ss = SpreadsheetApp.getActiveSpreadsheet();\n  Logger.log(ss.getName());\n}'
    },
    'perfect.zip': {
        'appsscript.json': '{"oauthScopes": ["https://www.googleapis.com/auth/drive"]}',
        'Code.gs': '// Perfect sample\nfunction readFile(id) {\n  var file = DriveApp.getFileById(id);\n  Logger.log(file.getName());\n}'
    },
    'misconfigured.zip': {
        'appsscript.json': '{"oauthScopes": ["https://www.googleapis.com/auth/drive", "https://www.googleapis.com/auth/spreadsheets"]}',
        'Code.gs': '// Misconfigured sample\nfunction createEvent() {\n  var cal = CalendarApp.createEvent("Meeting", new Date(), new Date(Date.now()+3600000));\n  Logger.log(cal.getTitle());\n}'
    }
}

for name, files in cases.items():
    path = os.path.join(base, name)
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as zf:
        for fname, content in files.items():
            zf.writestr(fname, content)
    print('Created', path)
