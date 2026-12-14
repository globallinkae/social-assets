<?php
$in = json_decode(file_get_contents('php://input'), true);
file_put_contents(__DIR__.'/last.json', json_encode(['model'=>$in['model'], 'tool_choice'=>$in['tool_choice'], 'media'=>$in['messages'][0]['content'][0]['type'], 'b64len'=>strlen($in['messages'][0]['content'][0]['source']['data'])]));
header('Content-Type: application/json');
echo json_encode(['content'=>[['type'=>'tool_use','name'=>'record_timesheet','input'=>[
 'header'=>['document_type'=>'Daily timesheet','site_or_project'=>'Test site','period'=>'8/12','break_hours'=>1],
 'rows'=>[
  ['date'=>'8/12','name'=>'=HYPERLINK("http://x","y")','time_in'=>'07:00','time_out'=>'17:00','hours_written'=>9,'confidence'=>'high'],
  ['date'=>'8/12','name'=>'Ravi K.','time_in'=>'07:00','time_out'=>'07:30','hours_written'=>null,'confidence'=>'high'],
  ['date'=>'8/12','name'=>'Sam T.','time_in'=>'06:00','time_out'=>'18:30','hours_written'=>11.5,'confidence'=>'low'],
 ]]]]]);
