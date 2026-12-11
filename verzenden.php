<?php
/* Formulierverwerking Zwemschool The Talents (contact + proefles).
   Verstuurt via PHP mail() naar info@the-talents.nl. Antwoordt met JSON. */
header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');

$TO = 'info@the-talents.nl';
$FROM = 'website@the-talents.nl';

function out($ok, $msg = '') { echo json_encode(['ok' => $ok, 'message' => $msg]); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); out(false, 'Methode niet toegestaan'); }

// honeypot: bots fill the hidden "website" field
if (!empty($_POST['website'])) out(true);

$clean = function ($k, $max = 200) {
  $v = isset($_POST[$k]) ? trim((string)$_POST[$k]) : '';
  $v = str_replace(["\r", "\n", "%0a", "%0d"], ' ', $v);
  return mb_substr(strip_tags($v), 0, $max);
};
$soort   = $clean('formulier', 20) === 'proefles' ? 'proefles' : 'contact';
$vn      = $clean('voornaam');
$an      = $clean('achternaam');
$email   = filter_var($clean('email'), FILTER_VALIDATE_EMAIL);
$tel     = $clean('telefoon', 40);
$bericht = isset($_POST['bericht']) ? mb_substr(strip_tags(trim((string)$_POST['bericht'])), 0, 5000) : '';

if ($vn === '' || $an === '' || !$email) { http_response_code(422); out(false, 'Vul alle verplichte velden in.'); }
if ($soort === 'proefles' && !preg_match('/^[+0-9 ()-]{8,}$/', $tel)) { http_response_code(422); out(false, 'Vul een geldig telefoonnummer in.'); }

// simple rate limit per IP (1 per 30 s)
$key = sys_get_temp_dir() . '/tt_form_' . md5($_SERVER['REMOTE_ADDR'] ?? '');
if (file_exists($key) && time() - filemtime($key) < 30) { http_response_code(429); out(false, 'Even geduld, probeer het zo opnieuw.'); }
@touch($key);

$onderwerp = $soort === 'proefles' ? 'Nieuwe aanmelding proefles' : 'Nieuw bericht via contactformulier';
$body  = "$onderwerp\n\n";
$body .= "Naam: $vn $an\nE-mail: $email\n";
if ($tel !== '') $body .= "Telefoon: $tel\n";
$body .= "\n" . ($soort === 'proefles' ? 'Specifieke wensen en/of opmerkingen' : 'Bericht') . ":\n$bericht\n";
$body .= "\n--\nVerzonden via the-talents.nl op " . date('d-m-Y H:i');

$headers = [
  'From: Zwemschool The Talents <' . $FROM . '>',
  'Reply-To: ' . $vn . ' ' . $an . ' <' . $email . '>',
  'Content-Type: text/plain; charset=UTF-8',
  'X-Mailer: PHP/' . phpversion(),
];
$ok = mail($TO, '=?UTF-8?B?' . base64_encode($onderwerp) . '?=', $body, implode("\r\n", $headers), '-f' . $FROM);
if (!$ok) { http_response_code(500); out(false, 'Verzenden mislukt.'); }
out(true, 'Verzonden');
