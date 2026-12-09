<?php
// Global Link · AI document reading demo · PRIVATE config.
// Put this file OUTSIDE public_html:  /home/<cpanel-user>/private/ai-demo-config.php
// Fill in the API key in cPanel File Manager only. Never email it, never put it in chat or in a zip.
return [
    'api_key'         => '',                  // Claude API key from console.anthropic.com (starts with sk-ant-)
    'model'           => 'claude-sonnet-5-5', // Claude model used for reading
    'max_per_ip_hour' => 8,                   // reads per visitor per hour
    'max_per_day'     => 150,                 // reads per day for the whole demo (cost cap)
];
