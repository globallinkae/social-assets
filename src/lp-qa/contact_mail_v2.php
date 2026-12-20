<?php
/*
 * Global Link - enquiry email layout v2 for /contact.php (landing pages v2.1, 20 Dec 2026).
 * BUILD ONLY - NOT uploaded. Installing it is a server change: needs Abrar's OK.
 *
 * How to use inside the existing contact.php (after its own checks, instead of its current mail() call):
 *     require __DIR__ . '/contact_mail_v2.php';
 *     $ok = gl_send_enquiry($_POST);            // true when mail() accepted the message
 *     echo json_encode(['ok' => $ok]);
 * Test without sending:  php contact_mail_v2.php --preview   (prints subject + text + writes preview.html)
 *
 * One email per enquiry to info@global-link.ae. Subject tells the support team what to do at a glance:
 *   "Demo request · Nursery · Sunrise Kids (Online demo) · LP nurseries"
 * Body: the answers in a fixed order (the same order as the enquiry log columns in the P8 SOP), then the
 * tracking lines (page, source, channel, campaign, gclid), then the next step for the support team.
 * No password or SMTP secret is kept in this file. Reply-To = the client's email when it is valid.
 */

const GL_TO   = 'info@global-link.ae';
const GL_FROM = 'Global Link website <no-reply@global-link.ae>';

function gl_clean($v, $max = 500) {
    $v = is_string($v) ? $v : '';
    $v = str_replace(["\r", "\0"], '', $v);
    $v = preg_replace('/[\x00-\x09\x0B-\x1F\x7F]/u', '', $v);
    return trim(mb_substr($v, 0, $max));
}

function gl_one_line($v, $max = 200) { return preg_replace('/\s+/u', ' ', gl_clean($v, $max)); }

/* Fields in the order the support team reads them. Key => label. */
function gl_fields() {
    return [
        'name'     => 'Name',
        'company'  => 'Company',
        'industry' => 'Industry',
        'size'     => 'Number of staff / children',
        'need'     => 'What they need',
        'meeting'  => 'Meeting type',
        'day'      => 'Preferred day',
        'time'     => 'Preferred time (UAE)',
        'phone'    => 'Mobile / WhatsApp',
        'email'    => 'Email',
        'message'  => 'Message',
    ];
}

function gl_build_enquiry(array $p) {
    $f = [];
    foreach (gl_fields() as $k => $label) $f[$k] = $k === 'message' ? gl_clean($p[$k] ?? '', 2000) : gl_one_line($p[$k] ?? '');
    $t = [];
    foreach (['type', 'page', 'source', 'channel', 'campaign', 'gclid'] as $k) $t[$k] = gl_one_line($p[$k] ?? '', 120);

    $visit   = (bool) preg_match('/visit|زيارة/u', $f['meeting']);
    $arabic  = (bool) preg_match('/\p{Arabic}/u', implode(' ', $f));
    $kind    = ($t['type'] === 'website' && !$f['meeting']) ? 'Website quote request' : ($visit ? 'VISIT request' : 'Demo request');
    $meetTxt = $visit ? 'Office visit' : 'Online demo';
    $who     = $f['company'] !== '' ? $f['company'] : $f['name'];
    $subject = gl_one_line("$kind · " . ($f['industry'] !== '' ? $f['industry'] : ($t['type'] ?: 'website')) . " · $who ($meetTxt) · LP " . ($t['type'] ?: '-'), 180);

    $next = $visit
        ? 'Office visit asked: do NOT confirm it yourself. Send T7 and ask Abrar (U1) - SOP step 5.'
        : 'Reply within 2 working hours: T1 (private Bookings link) or T1b (2 slots near the preferred day/time), Monday-Thursday 10:00-15:00. Log it as New -> Replied.';
    if ($arabic) $next .= ' The client wrote in Arabic: reply in Arabic.';

    $text = "NEW ENQUIRY FROM THE WEBSITE - " . strtoupper($kind) . "\n\n";
    foreach (gl_fields() as $k => $label) $text .= str_pad($label . ':', 30) . ($f[$k] !== '' ? $f[$k] : '-') . "\n";
    $text .= "\nLanding page:   " . ($t['page'] ?: '-') . "  (type " . ($t['type'] ?: '-') . ")\n";
    $text .= "Source:         " . ($t['source'] ?: '-') . " / " . ($t['channel'] ?: '-') . " / " . ($t['campaign'] ?: '-') . ($t['gclid'] ? "  (Google Ads click)" : '') . "\n";
    $text .= "Received:       " . gmdate('D j M Y, H:i', time() + 4 * 3600) . " (UAE time)\n\n";
    $text .= "NEXT STEP: $next\n";

    $h = fn($s) => htmlspecialchars($s, ENT_QUOTES, 'UTF-8');
    $rows = '';
    foreach (gl_fields() as $k => $label) {
        $v = $f[$k] !== '' ? nl2br($h($f[$k])) : '<span style="color:#98A2B3">-</span>';
        if ($k === 'phone' && $f[$k] !== '') { $d = preg_replace('/\D/', '', $f[$k]); $v .= " &nbsp;<a href=\"https://wa.me/$d\">WhatsApp</a>"; }
        if ($k === 'email' && filter_var($f[$k], FILTER_VALIDATE_EMAIL)) $v = '<a href="mailto:' . $h($f[$k]) . '">' . $h($f[$k]) . '</a>';
        $bold = in_array($k, ['meeting', 'day', 'time'], true) ? 'font-weight:700;' : '';
        $rows .= "<tr><td style=\"padding:7px 12px;color:#5B6478;width:210px;vertical-align:top\">$label</td><td style=\"padding:7px 12px;{$bold}color:#141A33\">$v</td></tr>";
    }
    $badge = $visit ? '#B54708' : '#5B2EE0';
    $html = '<!doctype html><html><body style="margin:0;background:#F6F7FB;font-family:Segoe UI,Arial,sans-serif">'
          . '<div style="max-width:640px;margin:0 auto;padding:24px"><div style="background:#fff;border:1px solid #E5E8F0;border-radius:14px;overflow:hidden">'
          . '<div style="background:#0B1330;color:#fff;padding:18px 22px"><div style="font-size:13px;letter-spacing:1.5px;color:#22D3EE">GLOBAL LINK · NEW ENQUIRY</div>'
          . '<div style="font-size:20px;font-weight:700;margin-top:4px">' . $h($kind) . ' · ' . $h($who) . '</div>'
          . '<span style="display:inline-block;margin-top:8px;background:' . $badge . ';border-radius:20px;padding:3px 12px;font-size:13px">' . $h($meetTxt) . '</span></div>'
          . '<table style="width:100%;border-collapse:collapse;font-size:15px">' . $rows . '</table>'
          . '<div style="padding:12px 22px;font-size:13px;color:#5B6478;border-top:1px solid #E5E8F0">Landing page ' . $h($t['page'] ?: '-') . ' · source ' . $h(($t['source'] ?: '-') . ' / ' . ($t['channel'] ?: '-') . ' / ' . ($t['campaign'] ?: '-')) . ' · received ' . gmdate('j M Y, H:i', time() + 4 * 3600) . ' UAE</div>'
          . '<div style="padding:14px 22px;background:#EEF4FF;font-size:14px;color:#141A33"><b>Next step:</b> ' . $h($next) . '</div>'
          . '</div></div></body></html>';
    return ['subject' => $subject, 'text' => $text, 'html' => $html, 'reply_to' => filter_var($f['email'], FILTER_VALIDATE_EMAIL) ? $f['email'] : ''];
}

function gl_send_enquiry(array $post) {
    $m = gl_build_enquiry($post);
    $b = 'gl' . bin2hex(random_bytes(8));
    $headers = "From: " . GL_FROM . "\r\nMIME-Version: 1.0\r\nContent-Type: multipart/alternative; boundary=\"$b\"\r\n";
    if ($m['reply_to']) $headers .= "Reply-To: " . $m['reply_to'] . "\r\n";
    $body = "--$b\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($m['text']))
          . "--$b\r\nContent-Type: text/html; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($m['html'])) . "--$b--\r\n";
    return mail(GL_TO, '=?UTF-8?B?' . base64_encode($m['subject']) . '?=', $body, $headers);
}

if (PHP_SAPI === 'cli' && realpath($argv[0] ?? '') === __FILE__ && in_array('--preview', $argv, true)) {
    $sample = ['name' => 'Sara Test', 'company' => 'Sunrise Kids Nursery (sample)', 'industry' => 'Nursery', 'need' => '50 – 150 children',
               'meeting' => 'Online demo on Microsoft Teams', 'day' => 'Tuesday', 'time' => 'Morning, 10:00 – 12:00', 'phone' => '+971 50 000 0000',
               'email' => 'sara@example.com', 'message' => "We use paper sign-in sheets.\nParents ask for daily photos.",
               'type' => 'nurseries', 'page' => 'lp/nurseries', 'source' => 'google', 'channel' => 'cpc', 'campaign' => 'nursery-dec', 'gclid' => ''];
    $m = gl_build_enquiry($sample);
    echo "To: " . GL_TO . "\nSubject: {$m['subject']}\nReply-To: {$m['reply_to']}\n\n{$m['text']}";
    file_put_contents(($argv[2] ?? __DIR__) . '/preview.html', $m['html']);
    $v = gl_build_enquiry(array_merge($sample, ['meeting' => 'زيارة إلى مكتبكم (حسب التوفر)', 'name' => "Evil\r\nBcc: x@y.z", 'email' => "a@b.c\r\nBcc: x@y.z"]));
    echo "\n--- self-test: visit + header injection ---\n" . $v['subject'] . "\nreply_to='" . $v['reply_to'] . "'\n";
    if (strpos($v['subject'], "\n") !== false || $v['reply_to'] !== '' || strpos($v['subject'], 'VISIT') !== 0) { echo "SELF-TEST FAILED\n"; exit(1); }
    echo "self-test OK\n";
}
