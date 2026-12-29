<?php
declare(strict_types=1);

require_once __DIR__ . '/blog-functions.php';

if (session_status() !== PHP_SESSION_ACTIVE) {
    session_name('sparsh_blog_admin');
    session_start([
        'cookie_httponly' => true,
        'cookie_samesite' => 'Strict',
        'cookie_secure' => !empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off',
        'use_strict_mode' => true,
    ]);
}

if (empty($_SESSION['admin_id'])) {
    header('Location: /admin-blog/login.php');
    exit;
}
