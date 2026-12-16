<?php
// MOCK contact.php for the upload dry run (never uploaded). Logs every POST as one JSON line.
// MODE (file mock/mode.txt): ok | strict (type whitelist from README-UPLOAD.txt) | json-error (HTTP 200 + {"ok":false})
//                            | redirect (303 to /thanks.html) | 500
$dir = __DIR__;
$mode = trim(@file_get_contents("$dir/mode.txt") ?: 'ok');
$row = ['mode' => $mode, 'method' => $_SERVER['REQUEST_METHOD'], 'post' => $_POST,
        'referer' => $_SERVER['HTTP_REFERER'] ?? '', 'ctype' => $_SERVER['CONTENT_TYPE'] ?? ''];
file_put_contents("$dir/log.jsonl", json_encode($row, JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND);
header('Content-Type: application/json');
if ($mode === '500') { http_response_code(500); echo '{"ok":false}'; exit; }
if ($mode === 'redirect') { header('Location: /thanks.html', true, 303); exit; }
if ($mode === 'json-error') { echo '{"ok":false,"error":"type not accepted"}'; exit; }
if ($mode === 'strict') {
  $allowed = array_map('trim', explode(',', file_get_contents("$dir/types.txt")));
  if (!in_array($_POST['type'] ?? '', $allowed, true)) { http_response_code(422); echo '{"ok":false}'; exit; }
}
echo '{"ok":true}';
