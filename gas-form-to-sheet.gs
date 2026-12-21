/**
 * GASサンプル: フォーム回答を整形して集計シートへ転記し、担当者へ通知する。
 * トリガー: スプレッドシートの「フォーム送信時」に onFormSubmit を設定。
 * 前提シート: 「回答」=フォーム回答、「集計」=日次集計の出力先。
 */
function onFormSubmit(e) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const values = e.values; // [timestamp, name, category, amount]
  const date = Utilities.formatDate(new Date(values[0]), 'Asia/Tokyo', 'yyyy-MM-dd');
  const category = String(values[2]).trim();
  const amount = Number(String(values[3]).replace(/[^0-9.-]/g, '')) || 0;

  const sheet = ss.getSheetByName('集計');
  const rows = sheet.getDataRange().getValues();
  let found = -1;
  for (let i = 1; i < rows.length; i++) {
    const d = Utilities.formatDate(new Date(rows[i][0]), 'Asia/Tokyo', 'yyyy-MM-dd');
    if (d === date && rows[i][1] === category) { found = i + 1; break; }
  }
  if (found > 0) {
    sheet.getRange(found, 3).setValue(Number(sheet.getRange(found, 3).getValue()) + 1);
    sheet.getRange(found, 4).setValue(Number(sheet.getRange(found, 4).getValue()) + amount);
  } else {
    sheet.appendRow([date, category, 1, amount]);
  }
  Logger.log('集計更新: %s %s %s円', date, category, amount);
}
