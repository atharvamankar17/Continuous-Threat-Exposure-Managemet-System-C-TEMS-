// This script retrieves a file and sends a notification email
// Intent: fetch file by id and notify owner

function notifyOwner(fileId, recipient) {
  var file = DriveApp.getFileById(fileId);
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var data = ss.getActiveSheet().getDataRange().getValues();
  var res = UrlFetchApp.fetch('https://example.com/notify', {method: 'post'});
  MailApp.sendEmail(recipient, 'File Retrieved', 'File ' + file.getName() + ' processed');
}

function calendarSample() {
  CalendarApp.createEvent('Meeting', new Date(), new Date(Date.now()+3600000));
}
