<?php
declare(strict_types=1);

function db(): PDO
{
    static $pdo = null;
    if ($pdo instanceof PDO) {
        return $pdo;
    }

    $host = getenv('BLOG_DB_HOST') ?: 'localhost';
    $name = getenv('BLOG_DB_NAME') ?: 'u867490224_sparsh';
    $user = getenv('BLOG_DB_USER') ?: 'u867490224_sparsh';
    $pass = getenv('BLOG_DB_PASS') ?: 'Gulzar@1228@';
    $charset = 'utf8mb4';

    $dsn = "mysql:host={$host};port={$port};dbname={$name};charset={$charset}";
    $pdo = new PDO($dsn, $user, $pass, [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        PDO::ATTR_EMULATE_PREPARES => false,
        PDO::ATTR_TIMEOUT => 5,
    ]);

    return $pdo;
}
