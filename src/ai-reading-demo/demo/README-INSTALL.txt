Global Link - AI document reading demo v1.1 (14 Dec 2026; v1.0 9 Dec; NOT uploaded)

WHAT CHANGED IN v1.1 (QA pass 14 Dec)
- Arabic page now shows every error in Arabic (v1.0 showed the server's English messages on ar.html).
- Files over 8 MB or of the wrong type are refused in the browser before uploading.
- Very large photos (over 40 megapixels) are refused before decoding (would run out of server memory),
  and pictures still over the Claude API's 5 MB image limit after resizing get a clear message.
- PDFs over 5 pages are refused (keeps the cost of one demo read small).
- Download CSV: a cell starting with = + - @ gets a leading ' so Excel never runs it as a formula.
- A line whose out time is before its in time (after the break) is flagged and no longer counts as negative hours.
- WhatsApp links fully URL-encoded; old rate-limit files are cleaned up; asset URLs ?v=1.1.

WHAT IT IS
A public demo page: a prospect uploads a photo / scan / PDF of a handwritten timesheet (or taps one of
3 sample sheets) and watches the AI fill a table: date, name, ID, location, in, out, hours. read.php
checks every line and flags: hours that do not match in/out (after the break), shifts over 10 hours,
unclear handwriting, missing name or time. Buttons: Download CSV, WhatsApp "Get this for my company".
English: index.html   Arabic: ar.html   Sample names are invented.

UPLOAD (only after Abrar's Go Ahead)
1. cPanel > File Manager > public_html. Create a folder: ai-demo
2. Upload the contents of the zip's ai-demo folder into public_html/ai-demo/ (index.html, ar.html, app.css, app.js,
   read.php, img/, samples/). Do NOT upload the "private" folder there.
3. Open https://global-link.ae/ai-demo/  -> tap a sample. Before the key is set, the 3 samples show a
   "Sample result" (prepared answer) and uploads say "Live AI reading is being switched on".
   https://global-link.ae/ai-demo/read.php?status=1 shows {"ai":false} until the key is set.

SWITCH ON LIVE AI (the API key never goes into the code or a zip)
1. In cPanel File Manager, go to your home folder (ONE level ABOVE public_html) and create a folder: private
2. Upload private/ai-demo-config.php from this zip into /home/<cpanel-user>/private/
3. Edit it there and paste the Claude API key into 'api_key'. Save.
4. Check https://global-link.ae/ai-demo/read.php?status=1  -> {"ai":true}
   Then tap a sample and upload one real test sheet.
- Spending: set a monthly spend limit in console.anthropic.com > Billing (suggest USD 20-30 for the demo).
  The page also limits 8 reads per visitor per hour and 150 per day (change in the config file).
  The 3 samples are read by the AI once, then cached, so they cost nothing after the first time.
- Different location for the config? Set the environment variable GL_AI_DEMO_CONFIG to its full path.
- Rate-limit counters, the sample cache and error.log are kept in /home/<cpanel-user>/private/ai-demo-data/.

PRIVACY
- Uploaded files are read in memory, sent to the AI, then deleted. Nothing is stored except the cached
  results of the 3 sample sheets. Images are resized (max 1800 px) and re-saved, which also removes
  location data (EXIF) before sending.
- The page asks visitors to use a sample or test sheet.

TRACKING (GA4 G-LHDRMET5RN)
- demo_read_start / demo_read_done (mode, rows, flagged), demo_csv, and generate_lead on every
  WhatsApp click.

NEEDS (server): PHP 8.0+, curl, fileinfo, gd (normal on cPanel).
SUGGESTED LINKS once live: a "Try it live" button on lp/ai-payroll.html and in the website AI section.
