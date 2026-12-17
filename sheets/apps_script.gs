// Paste into the tracker: Extensions > Apps Script. Deploy > New deployment > Web app,
// Execute as: Me, Who has access: Anyone. Put the web app URL in the GitHub secret SHEETS_WEBHOOK_URL.
function doPost(e) {
  var rows = JSON.parse(e.postData.contents).rows || [];
  var sheet = SpreadsheetApp.getActive().getSheetByName('Claude Fund trades');
  rows.forEach(function (r) { sheet.appendRow(r); });
  return ContentService.createTextOutput('ok');
}
