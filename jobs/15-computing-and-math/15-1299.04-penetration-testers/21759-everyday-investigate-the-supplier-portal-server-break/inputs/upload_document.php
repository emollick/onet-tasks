<?php
/**
 * upload_document.php - supplier document upload (W-9, ACH form, insurance certificate)
 * Wood Supplier Portal
 *
 * 2024-03-04  NV  first release
 * 2024-08-19  NV  SP-131  page count for AP review screen
 * 2025-11-06  NV  SP-212  foresters' phones send .jfif / .heic / .jpe and suppliers were
 *                         getting "file type not allowed". Swapped the pdf/jpg/png
 *                         extension list for a list of blocked extensions.
 */
require __DIR__ . '/includes/config.php';
require __DIR__ . '/includes/session.php';
require __DIR__ . '/includes/db.php';

require_login();                       // any portal login, Pending or Active

const MAX_BYTES = 12582912;            // 12 MB
$docTypes = ['w9' => 'W9', 'ach' => 'ACH', 'coi' => 'COI'];
$okMime   = ['application/pdf', 'image/jpeg', 'image/png', 'image/heic'];
$blocked  = ['php', 'php3', 'php4', 'php5', 'php7', 'cgi', 'pl', 'py', 'sh',
             'exe', 'bat', 'cmd', 'js', 'htm', 'html', 'svg', 'docx', 'xlsx'];

$errors = [];

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    csrf_check($_POST['csrf'] ?? '');

    $type = $_POST['doc_type'] ?? '';
    $file = $_FILES['document'] ?? null;

    if (!isset($docTypes[$type])) {
        $errors[] = 'Choose a document type.';
    }
    if (!$file || $file['error'] !== UPLOAD_ERR_OK) {
        $errors[] = 'The file did not upload. Please try again.';
    } else {
        $ext = strtolower(pathinfo($file['name'], PATHINFO_EXTENSION));

        if (in_array($ext, $blocked, true)) {
            $errors[] = 'That file type is not allowed.';
        }
        if (!in_array($file['type'], $okMime, true)) {
            $errors[] = 'Please upload a PDF or a photo.';
        }
        if ($file['size'] > MAX_BYTES) {
            $errors[] = 'The file is larger than 12 MB.';
        }
    }

    if (!$errors) {
        $dir = '/uploads/' . date('Y') . '/' . date('m');
        if (!is_dir(__DIR__ . $dir)) {
            mkdir(__DIR__ . $dir, 0755, true);
        }
        $stored = $dir . '/' . $_SESSION['vendor_no'] . '_' . $type . '_' . time() . '.' . $ext;
        move_uploaded_file($file['tmp_name'], __DIR__ . $stored);

        $pages = null;
        if ($ext === 'pdf') {
            $info = shell_exec('pdfinfo ' . escapeshellarg(__DIR__ . $stored));
            if (preg_match('/^Pages:\s+(\d+)/m', (string)$info, $m)) {
                $pages = (int)$m[1];
            }
        }

        $q = $db->prepare('INSERT INTO documents
              (vendor_no, doc_type, stored_path, original_filename, size_bytes, pages, uploaded_at)
              VALUES (?, ?, ?, ?, ?, ?, NOW())');
        $q->execute([$_SESSION['vendor_no'], $docTypes[$type], $stored,
                     $file['name'], $file['size'], $pages]);

        notify_ap($_SESSION['vendor_no'], $docTypes[$type]);
        header('Location: /documents.php?ok=1');
        exit;
    }
}

include __DIR__ . '/includes/header.php';
include __DIR__ . '/views/upload_form.php';
include __DIR__ . '/includes/footer.php';
