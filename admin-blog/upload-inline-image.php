<?php
declare(strict_types=1);

require_once __DIR__ . '/../includes/auth-check.php';

header('Content-Type: application/json; charset=utf-8');

try {
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
        throw new RuntimeException('Invalid request method.');
    }
    verify_csrf();
    $alt = trim(mb_substr((string) ($_POST['alt'] ?? ''), 0, 180));
    $path = upload_featured_image($_FILES['inline_image'] ?? []);
    if (!$path) {
        throw new RuntimeException('Please choose an image.');
    }
    echo json_encode([
        'success' => true,
        'path' => $path,
        'url' => image_url($path),
        'token' => '{{image:' . $path . '|' . str_replace(['{', '}', '|'], '', $alt) . '}}',
    ], JSON_UNESCAPED_SLASHES);
} catch (Throwable $exception) {
    http_response_code(422);
    echo json_encode(['success' => false, 'message' => $exception->getMessage()]);
}
